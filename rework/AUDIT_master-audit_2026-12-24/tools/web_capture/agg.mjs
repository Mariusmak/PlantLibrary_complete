import fs from "node:fs";const m=fs.readdirSync("shots-meta").map(f=>JSON.parse(fs.readFileSync("shots-meta/"+f)));
const ax=new Map();for(const r of m)for(const v of r.axe??[]){for(const nd of v.nodes){const k=v.id+" ["+v.impact+"] "+nd.replace(/:r\w+:/g,"").replace(/nth-child\(\d+\)/g,"nth");const s=ax.get(k)??new Set();s.add(r.name);ax.set(k,s);}}
console.log("AXE");for(const[k,s]of [...ax].sort((a,b)=>b[1].size-a[1].size))console.log(s.size,k.slice(0,220),"::",[...s].slice(0,3).join(", "));
const cl=new Map();for(const r of m){for(const c of r.layout.clip??[]){const k=`${c.el} ${c.hidden}/${c.ell}`;const e=cl.get(k)??{d:0,s:new Set()};e.d=Math.max(e.d,c.sw-c.cw);e.s.add(r.name);cl.set(k,e)}}
console.log("\nCLIP");for(const[k,e]of [...cl].sort((a,b)=>b[1].s.size-a[1].s.size).slice(0,45))console.log(e.s.size,"+"+e.d,k,"::",[...e.s].slice(0,2).join(", "));
console.log("\nSCROLLX");for(const r of m)if(r.layout.docScrollX>0||r.layout.off?.length)console.log(r.name,r.layout.docScrollX,(r.layout.off??[]).slice(0,3).join(" ; "));
console.log("\nTABLES");const ts=new Map();for(const r of m)for(const t of r.layout.tableScroll??[]){const k=t+" @"+r.w;ts.set(k,[...(ts.get(k)??[]),r.name])}for(const[k,v]of ts)console.log(k,v.slice(0,3).join(","));
console.log("\nSELECTS");const ss=new Map();for(const r of m)for(const t of r.layout.sel??[])ss.set(t,[...(ss.get(t)??[]),r.name]);for(const[k,v]of ss)console.log(k,v.slice(0,3).join(","));
console.log("\nSMALL");const sm=new Map();for(const r of m)for(const t of r.layout.small??[])sm.set(t,[...(sm.get(t)??[]),r.name]);for(const[k,v]of [...sm].slice(0,15))console.log(v.length,k,v[0]);
console.log("\nCONSOLE (no 'Failed to load')");for(const r of m){const c=r.console.filter(x=>!x.startsWith("Failed to load"));if(c.length)console.log(r.name,[...new Set(c)].join(" | ").slice(0,300))}
console.log("\nUNEXPECTED",m.filter(r=>r.unexpected.length).map(r=>r.name+" "+r.unexpected.join()).join("\n"));
console.log("\nFAILS",m.filter(r=>r.actError).map(r=>r.name+" "+r.actError).join("\n"));
console.log("\nHEIGHT",[...new Set(m.filter(r=>r.w===1440&&r.theme==="light").map(r=>r.name+":"+r.layout.docHeight))].join(" "));
