import re, datetime as dt, collections, json, statistics as st
L = open(r"G:/Programmierung/PlantLibrary/.tmp/orchestrator/log.md", encoding="utf-8").read().splitlines()
ev = []
for l in L:
    m = re.match(r"- (\d{4}-\d\d-\d\d \d\d:\d\d:\d\d) (\S+) +(.*)", l)
    if not m: continue
    t = dt.datetime.strptime(m.group(1), "%Y-%m-%d %H:%M:%S"); ev.append((t, m.group(2), m.group(3)))
suite_of = {}
start = {}; spans = []; other = collections.Counter(); lines_other=[]
for t, i, txt in ev:
    if txt.startswith("started:"):
        start[i] = t; suite_of[i] = txt.rsplit(", ",1)[-1]
    elif txt.startswith("done at"):
        if i in start: spans.append((i, suite_of.get(i), start[i], t, txt))
    else:
        if i not in ("nightly:", "SCREEN"):
            other[re.sub(r"[0-9a-f]{7,}|Q-C2-\d+|\d+","#",txt)[:60]] += 1; lines_other.append((t,i,txt[:230]))
print("steps done:", len(spans))
# wall durations per step
d = [(e-s).total_seconds()/60 for _,_,s,e,_ in spans]
print("wall min per step: median %.1f mean %.1f max %.1f total h %.1f" % (st.median(d), st.mean(d), max(d), sum(d)/60))
# driver windows: gaps > 20 min with no event = driver down/paused
allt = [t for t,i,_ in ev if i not in("nightly:","SCREEN")]
first, last = allt[0], allt[-1]
print("window", first, last, "h=%.1f" % ((last-first).total_seconds()/3600))
gaps = [(a,b,(b-a).total_seconds()/60) for a,b in zip(allt, allt[1:]) if (b-a).total_seconds()>1800]
print("gaps >30min:", [(str(a),str(b),round(g)) for a,b,g in gaps])
# lane busy time per suite
by = collections.defaultdict(float)
for i,s,a,b,_ in spans: by[s]+= (b-a).total_seconds()/3600
print("lane busy hours:", {k: round(v,1) for k,v in by.items()})
# concurrency over time: sample each minute
t = first; busy = collections.Counter(); 
while t <= last:
    n = sum(1 for _,_,a,b,_ in spans if a <= t < b); busy[n]+=1; t += dt.timedelta(minutes=1)
tot = sum(busy.values()); print("minutes by concurrent steps:", dict(sorted(busy.items())), "avg %.2f" % (sum(k*v for k,v in busy.items())/tot))
# left open stats
lo = [x for x in spans if "left open" in x[4]]
print("steps done with rows left open:", len(lo), "of", len(spans))
nrv = sum(x[4].count("needs-reverify") for x in spans); print("needs-reverify row mentions:", nrv)
print("\nother events:"); 
for k,v in other.most_common(40): print(v, k)
print()
for t,i,x in lines_other: print(t.strftime("%d %H:%M"), i, x)
