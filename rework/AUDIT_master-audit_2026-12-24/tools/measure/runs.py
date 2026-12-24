import json,glob,os,re,collections,statistics as st
R = r"G:/Programmierung/PlantLibrary/.tmp/orchestrator/runs"
best = {}
for p in glob.glob(R+"/*.json"):
    try: d=json.load(open(p,encoding="utf-8"))
    except Exception as e: print("bad",p,e); continue
    name=os.path.basename(p); sid=name.split("_")[0]
    cur=best.get(d.get("session_id"))
    if cur is None or (d.get("total_cost_usd") or 0) >= (cur[1].get("total_cost_usd") or 0): best[d.get("session_id")]=(sid,d,name)
rows=[]
for sess,(sid,d,name) in best.items():
    res=d.get("result") or ""
    m=re.search(r"Gate:\s*(.*)",res); gate=m.group(1) if m else ""
    n=re.search(r"on the (\d+)(?:st|nd|rd|th) run",gate); nruns=int(n.group(1)) if n else (1 if gate.startswith("pass") else None)
    rev=re.search(r"Review:\s*(.*)",res); 
    rows.append(dict(id=sid,api=(d.get("duration_api_ms") or 0)/1000,wall=(d.get("duration_ms") or 0)/1000,turns=d.get("num_turns"),usd=d.get("total_cost_usd") or 0,gate=gate,nruns=nruns,review=rev.group(1) if rev else "",sub=(d.get("subagent_stats") or {}).get("spawned"),denials=len(d.get("permission_denials") or []),needs=(re.search(r"Needs you:\s*(.*)",res) or [None,""])[1], out=(d.get("usage") or {}).get("output_tokens"), think=((d.get("usage") or {}).get("output_tokens_details") or {}).get("thinking_tokens")))
api=sum(r["api"] for r in rows); wall=sum(r["wall"] for r in rows)
print("sessions",len(rows),"api h %.1f wall h %.1f ratio %.0f%%"%(api/3600,wall/3600,100*api/wall))
def suite(i):
    for k,v in (("PYDM","PyApp-DM"),("PYGP","PyApp-GP"),("PY1","PyApp-V1"),("ADM","Android-DM"),("AN1","Android-V1"),("WDM","Dash-DM"),("WGP","Dash-GP"),("WD1","Dash-V1"),("SV","Server"),("SC","Contracts"),("SY","Workspace")):
        if i.startswith(k): return v
    return "?"
g=collections.defaultdict(list)
for r in rows: g[suite(r["id"])].append(r)
print("pkg\tn\tusd\twall_h\tapi%\tmed_turns\tgate_runs(sum known)\tmulti-gate sessions")
for k,v in sorted(g.items()):
    w=sum(r["wall"] for r in v); a=sum(r["api"] for r in v)
    nr=[r["nruns"] for r in v if r["nruns"]]
    print(f"{k}\t{len(v)}\t{sum(r['usd'] for r in v):.0f}\t{w/3600:.1f}\t{100*a/max(w,1):.0f}\t{st.median([r['turns'] for r in v]):.0f}\t{sum(nr)}\t{sum(1 for x in nr if x>1)}")
print("\nGate lines with >1 run or not pass:")
for r in sorted(rows,key=lambda r:r["id"]):
    if (r["nruns"] or 0)>1 or (r["gate"] and not r["gate"].startswith("pass")): print(r["id"],"|",r["gate"][:200])
print("\nno Gate line:",[r["id"] for r in rows if not r["gate"]])
print("\nReview lines:", collections.Counter(re.sub(r"\d+","#",r["review"])[:40] for r in rows).most_common(12))
print("subagents spawned:", collections.Counter(r["sub"] for r in rows))
print("permission denials total:", sum(r["denials"] for r in rows), [(r["id"],r["denials"]) for r in rows if r["denials"]])
print("Needs you non-none:"); 
for r in rows:
    if r["needs"] and not r["needs"].lower().startswith("none"): print(" ",r["id"],"|",r["needs"][:220])
tk=sum(r["think"] or 0 for r in rows); ot=sum(r["out"] or 0 for r in rows); print("output tok %.1fM thinking %.1fM"%(ot/1e6,tk/1e6))
