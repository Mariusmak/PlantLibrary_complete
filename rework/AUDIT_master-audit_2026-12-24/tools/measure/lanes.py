import re, datetime as dt, collections
L = open(r"G:/Programmierung/PlantLibrary/.tmp/orchestrator/log.md", encoding="utf-8").read().splitlines()
ev=[]
for l in L:
    m = re.match(r"- (\d{4}-\d\d-\d\d \d\d:\d\d:\d\d) (\S+) +(.*)", l)
    if m: ev.append((dt.datetime.strptime(m.group(1), "%Y-%m-%d %H:%M:%S"), m.group(2), m.group(3)))
# locks per id from queue files
import glob
locks={}
for q in glob.glob(r"G:/Programmierung/PlantLibrary/PlantLibrary_*/implementation/QUEUE.md"):
    for l in open(q,encoding="utf-8"):
        c=[x.strip() for x in l.split("|")]
        if len(c)>8 and re.match(r"[A-Z0-9]+-[BPOR]\d",c[2]): locks[c[2]]=c[6]
suite={}; start={}; spans=collections.defaultdict(list)
for t,i,x in ev:
    if x.startswith("started:"): suite[i]=x.rsplit(", ",1)[-1]; start[i]=t
    elif x.startswith("done at") and i in start: spans[suite[i]].append((start[i],t,i))
down=[(dt.datetime(2026,12,23,15,10),dt.datetime(2026,12,23,15,23)),(dt.datetime(2026,12,24,11,16),dt.datetime(2026,12,24,13,45)),(dt.datetime(2026,12,23,10,10),dt.datetime(2026,12,23,10,10))]
def downmin(a,b): return sum(max(0,(min(b,e)-max(a,s)).total_seconds())/60 for s,e in down)
tot=collections.Counter(); 
for s,v in spans.items():
    v.sort(); print("==",s)
    for (a1,b1,i1),(a2,b2,i2) in zip(v,v[1:]):
        gap=(a2-b1).total_seconds()/60 - downmin(b1,a2)
        if gap>3:
            tot[(s, "STACK" if "STACK" in locks.get(i2,"") else ("EMU" if "EMULATOR" in locks.get(i2,"") else "other"))]+=gap
            print(f"  {b1:%d %H:%M} -> {a2:%d %H:%M} {gap:5.0f} min before {i2} [{locks.get(i2,'?')}]")
print({k: round(v) for k,v in tot.items()})
# STACK holder timeline utilisation
st=[(a,b,i) for s,v in spans.items() for a,b,i in v if "STACK" in locks.get(i,"")]
st.sort(); busy=sum((b-a).total_seconds() for a,b,i in st)/3600
print("STACK held h %.1f by %d steps; share of 27.4 driver-up hours: %.0f%%"%(busy,len(st),100*busy/27.4))
by=collections.Counter()
for a,b,i in st: by[suite_ := [s for s,v in spans.items() if (a,b,i) in v][0]]+= (b-a).total_seconds()/3600
print({k:round(v,1) for k,v in by.items()})
em=[(a,b,i) for s,v in spans.items() for a,b,i in v if "EMULATOR" in locks.get(i,"")]
print("EMULATOR held h %.1f by %d steps"%(sum((b-a).total_seconds() for a,b,i in em)/3600,len(em)))
ds=[(a,b,i) for s,v in spans.items() for a,b,i in v if "DESKTOP" in locks.get(i,"")]
print("DESKTOP held h %.1f by %d steps"%(sum((b-a).total_seconds() for a,b,i in ds)/3600,len(ds)))
