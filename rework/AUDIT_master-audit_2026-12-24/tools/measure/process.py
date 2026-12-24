import csv, sys, re, statistics as st, collections, datetime as dt, json, os
base = r"G:/Programmierung/PlantLibrary/.tmp/orchestrator"
rows = list(csv.DictReader(open(base+"/costs.tsv", encoding="utf-8"), delimiter="\t"))
gates = list(csv.DictReader(open(base+"/gates.tsv", encoding="utf-8"), delimiter="\t"))
def f(x):
    try: return float(x)
    except: return 0.0
# per session: highest line (resumed sessions report cumulative)
sess = {}
for r in rows:
    k = r["session_id"] or r["run"]
    cur = sess.get(k)
    if cur is None or f(r["total_cost_usd"]) >= f(cur["total_cost_usd"]):
        r["_lines"] = (cur["_lines"]+1) if cur else 1
        r["_secs"] = (cur["_secs"] if cur else 0) + f(r["seconds"])
        sess[k] = r
    else:
        cur["_lines"] += 1; cur["_secs"] += f(r["seconds"])
print("cost lines", len(rows), "sessions", len(sess))
tot = sum(f(r["total_cost_usd"]) for r in sess.values())
print("total usd %.2f" % tot)
# per step id
step = collections.OrderedDict()
for r in sess.values():
    s = step.setdefault(r["id"], dict(suite=r["suite"], usd=0, secs=0, turns=0, sessions=0, lines=0, model=r["model"], tok_in=0,tok_out=0,cr=0,cc=0))
    s["usd"] += f(r["total_cost_usd"]); s["secs"] += r["_secs"]; s["turns"] += f(r["num_turns"]); s["sessions"] += 1; s["lines"] += r["_lines"]
    s["tok_in"] += f(r["input_tokens"]); s["tok_out"] += f(r["output_tokens"]); s["cr"] += f(r["cache_read_input_tokens"]); s["cc"] += f(r["cache_creation_input_tokens"])
print("steps", len(step))
bysuite = collections.defaultdict(lambda: dict(usd=0,secs=0,n=0,turns=0,tok=0))
for i,s in step.items():
    b = bysuite[s["suite"]]; b["usd"]+=s["usd"]; b["secs"]+=s["secs"]; b["n"]+=1; b["turns"]+=s["turns"]; b["tok"]+=s["tok_in"]+s["tok_out"]+s["cr"]+s["cc"]
print("\nsuite\tsteps\tusd\tsession_h\tusd/step\tmin/step\tMtok/step")
for k,b in bysuite.items():
    print(f"{k}\t{b['n']}\t{b['usd']:.1f}\t{b['secs']/3600:.1f}\t{b['usd']/b['n']:.2f}\t{b['secs']/60/b['n']:.1f}\t{b['tok']/1e6/b['n']:.1f}")
kinds = collections.defaultdict(lambda: dict(usd=0,secs=0,n=0))
for i,s in step.items():
    k = "plan" if re.search(r"-P\d", i) else ("operator" if re.search(r"-O\d", i) else "batch")
    kk = kinds[k]; kk["usd"]+=s["usd"]; kk["secs"]+=s["secs"]; kk["n"]+=1
print("\nkind\tn\tusd\thours")
for k,v in kinds.items(): print(f"{k}\t{v['n']}\t{v['usd']:.1f}\t{v['secs']/3600:.1f}")
models = collections.defaultdict(lambda: dict(usd=0,secs=0,n=0))
for r in sess.values():
    m=models[r["model"]]; m["usd"]+=f(r["total_cost_usd"]); m["secs"]+=r["_secs"]; m["n"]+=1
print("\nmodel\tsessions\tusd\thours"); 
for k,v in models.items(): print(f"{k}\t{v['n']}\t{v['usd']:.1f}\t{v['secs']/3600:.1f}")
usd = sorted(s["usd"] for s in step.values()); secs = sorted(s["secs"] for s in step.values())
toks = sorted((s["tok_in"]+s["tok_out"]+s["cr"]+s["cc"])/1e6 for s in step.values())
print("\nmedian usd/step %.2f, mean %.2f; median min %.1f, mean %.1f; median Mtok %.1f mean %.1f" % (st.median(usd), st.mean(usd), st.median(secs)/60, st.mean(secs)/60, st.median(toks), st.mean(toks)))
print("\nTop 15 steps by usd:\nid\tsuite\tusd\tmin\tturns\tsessions\tlines\tmodel")
for i,s in sorted(step.items(), key=lambda kv:-kv[1]["usd"])[:15]:
    print(f"{i}\t{s['suite']}\t{s['usd']:.2f}\t{s['secs']/60:.0f}\t{s['turns']:.0f}\t{s['sessions']}\t{s['lines']}\t{s['model']}")
top10 = sum(s["usd"] for i,s in sorted(step.items(), key=lambda kv:-kv[1]["usd"])[:10])
print("top10 share of usd: %.0f%%" % (100*top10/tot))
print("\nresumed/multi-line steps:", sum(1 for s in step.values() if s["lines"]>1), "of", len(step))
exits = collections.Counter((r["exit"], r["subtype"]) for r in rows); print("exit/subtype:", dict(exits))
# gates
print("\nGATES suite\tn\tred\tmedian_s\tmax_s\ttotal_h")
gs = collections.defaultdict(list)
for g in gates: gs[g["suite"]].append(g)
for k,v in gs.items():
    sec=[f(g["seconds"]) for g in v]; red=[g for g in v if g["exit"]!="0"]
    print(f"{k}\t{len(v)}\t{len(red)}\t{st.median(sec):.0f}\t{max(sec):.0f}\t{sum(sec)/3600:.2f}")
print("red gates:", [(g["at"],g["id"],g["exit"],g["seconds"]) for g in gates if g["exit"]!="0"])
print("driver gate total h: %.2f" % (sum(f(g["seconds"]) for g in gates)/3600))
print("session total h: %.1f" % (sum(s["secs"] for s in step.values())/3600))
# cache share
cr=sum(s["cr"] for s in step.values()); cc=sum(s["cc"] for s in step.values()); ti=sum(s["tok_in"] for s in step.values()); to=sum(s["tok_out"] for s in step.values())
print("tokens: in %.1fM out %.1fM cache_read %.0fM cache_create %.1fM" % (ti/1e6,to/1e6,cr/1e6,cc/1e6))
json.dump(step, open(r"G:/Programmierung/PlantLibrary/.tmp/audit-2026-12-24/lead/steps.json","w"), indent=1)
