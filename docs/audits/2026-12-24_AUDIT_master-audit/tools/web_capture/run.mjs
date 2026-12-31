import { createRequire } from "node:module"; import fs from "node:fs";
import * as F from "./fixtures.mjs"; import { answer } from "./api.mjs"; import { shots } from "./shots.mjs";
const D="G:/Programmierung/PlantLibrary/PlantLibrary_Dashboard"; const require=createRequire(D+"/package.json");
const { chromium }=require("@playwright/test"); const AXE=fs.readFileSync(D+"/node_modules/axe-core/axe.min.js","utf8");
const OUT="G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/screens/dashboard"; fs.mkdirSync(OUT,{recursive:true});
const BASE="http://127.0.0.1:5391"; const re=process.argv[2]?new RegExp(process.argv[2]):null; const T0=Date.now(); const LIMIT=+(process.argv[3]??520)*1000;
const SIZES={1440:[1440,900],1024:[1024,768],390:[390,844]};
const list=[]; for(const s of shots) for(const w of s.widths??[1440]) for(const t of s.themes??["light","dark"]) list.push({s,w,t,name:`${s.page}__${s.state}__${t}${w===1440?"":`__w${w}`}`});
const todo=list.filter(x=>re?re.test(x.name):!fs.existsSync(`shots-meta/${x.name}.json`)); console.log("todo",todo.length,"of",list.length);
const browser=await chromium.launch({headless:true}); let bad=0,done=0;
for(const {s,w,t,name} of todo){ if(Date.now()-T0>LIMIT){console.log("time limit, done",done);break;}
  const rec={name,page:s.page,state:s.state,theme:t,w,what:s.what,console:[],unexpected:[],status4xx:[],actError:null};
  const ctx=await browser.newContext({viewport:{width:SIZES[w][0],height:SIZES[w][1]},colorScheme:t,reducedMotion:"reduce",serviceWorkers:"block",locale:"en-GB",...(w===390?{hasTouch:true,isMobile:true,deviceScaleFactor:2}:{})});
  await ctx.addInitScript(([m,x])=>{localStorage.setItem("plantlibrary-theme-mode",m);for(const[k,v]of Object.entries(x))localStorage.setItem(k,v);},[t.toUpperCase(),s.storage??{}]);
  const o={...(s.o??{})}; const page=await ctx.newPage(); page.setDefaultTimeout(6000);
  page.on("pageerror",e=>rec.console.push("pageerror: "+e.message)); page.on("console",m=>{if(m.type()==="error")rec.console.push(m.text().slice(0,300));});
  page.on("response",r=>{if(r.status()>=400)rec.status4xx.push(r.status()+" "+new URL(r.url()).pathname);});
  await ctx.route(u=>!u.href.startsWith(BASE)||/^\/(api|auth)\//.test(u.pathname),async route=>{const r=route.request(),u=new URL(r.url());
    if(u.hostname==="images.example.test"){const h=(+u.pathname.replace(/\D/g,"")*47)%360;return route.fulfill({contentType:"image/svg+xml",body:`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600" width="800" height="600"><rect width="800" height="600" fill="hsl(${h},35%,45%)"/><circle cx="400" cy="300" r="180" fill="hsl(${(h+60)%360},45%,65%)"/></svg>`});}
    if(u.origin!==BASE){rec.unexpected.push("external "+r.url());return route.abort();}
    const a=answer(r,o,rec); if(a==="abort")return route.abort("connectionrefused"); if(a==="hang")return; 
    if(typeof a==="number")return route.fulfill({status:a,contentType:"application/json",body:JSON.stringify({detail:"Internal Server Error"})});
    return route.fulfill({status:a.s,contentType:"application/json",body:a.b===null?"":JSON.stringify(a.b)});});
  try{ await page.goto(BASE+s.url,{waitUntil:"load",timeout:60000}); await page.locator(s.ready??"h1").first().waitFor({timeout:20000}); if(!s.hang)await page.waitForLoadState("networkidle",{timeout:8000}).catch(()=>{}); await page.waitForTimeout(250);
    if(s.act){await s.act(page,{w,t,o,F}); await page.waitForTimeout(s.wait??350);} }
  catch(e){rec.actError=String(e.message).split("\n").slice(0,4).join(" | ").slice(0,400);bad++;console.log("FAIL",name,rec.actError);}
  await page.screenshot({path:`${OUT}/${name}.png`,fullPage:!!s.full}).catch(e=>{rec.actError="shot "+e.message});
  rec.layout=await page.evaluate(()=>{const de=document.documentElement;const d=(e)=>`${e.tagName.toLowerCase()}.${(typeof e.className==="string"?e.className:"").trim().split(/\s+/).slice(0,2).join(".")} "${(e.textContent??"").trim().replace(/\s+/g," ").slice(0,70)}"`;
    const clip=[],off=[];const vw=de.clientWidth;
    for(const e of document.querySelectorAll("h1,h2,h3,button,a,td,th,p,span,li,dt,dd,label,select,input,legend,strong,figcaption")){const b=e.getBoundingClientRect(),c=getComputedStyle(e);if(b.width<2||b.height<2||c.visibility==="hidden"||e.closest(".pl-visually-hidden"))continue;
      if(c.display!=="inline"&&(e.scrollWidth>e.clientWidth+1&&e.clientWidth>0||(c.overflowY==="hidden"&&e.scrollHeight>e.clientHeight+2))&&!(e.tagName==="INPUT"))clip.push({el:d(e),sw:e.scrollWidth,cw:e.clientWidth,hidden:c.overflowX,ell:c.textOverflow});
      if(b.right>vw+1&&!e.closest(".pl-table__scroll")&&e.children.length===0&&!e.closest("svg"))off.push(d(e)+" right="+Math.round(b.right));}
    const sel=[...document.querySelectorAll("select")].filter(e=>{const o=e.selectedOptions[0];if(!o)return false;const c=document.createElement("canvas").getContext("2d");const cs=getComputedStyle(e);c.font=cs.font;return c.measureText(o.text).width>e.clientWidth-20}).map(e=>`select "${e.selectedOptions[0].text.slice(0,60)}"`);
    const small=[...document.querySelectorAll("button,a,input,select")].filter(e=>{const b=e.getBoundingClientRect();return b.width>1&&b.height>1&&b.height<24&&getComputedStyle(e).display!=="inline"&&!e.closest(".pl-visually-hidden")}).slice(0,5).map(d);
    return{docScrollX:de.scrollWidth-de.clientWidth,docHeight:de.scrollHeight,tableScroll:[...document.querySelectorAll(".pl-table__scroll")].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>`${e.querySelector("caption")?.textContent} ${e.scrollWidth}>${e.clientWidth}`),clip:clip.slice(0,12),off:off.slice(0,8),sel,small,h1:document.querySelector("h1")?.textContent}}).catch(e=>({err:e.message}));
  if(!s.noAxe){ try{await page.evaluate(AXE); rec.axe=await page.evaluate(async()=>{const r=await axe.run(document,{runOnly:["wcag2a","wcag2aa","wcag21a","wcag21aa","wcag22aa","best-practice"]});return r.violations.map(v=>({id:v.id,impact:v.impact,n:v.nodes.length,nodes:v.nodes.slice(0,4).map(x=>x.target.join(" ")+(x.any?.[0]?.data?.contrastRatio?` ratio ${x.any[0].data.contrastRatio} (${x.any[0].data.fgColor} on ${x.any[0].data.bgColor})`:""))}))});}catch(e){rec.axe=[{id:"axe-failed",impact:"",n:0,nodes:[e.message.slice(0,200)]}];} }
  fs.writeFileSync(`shots-meta/${name}.json`,JSON.stringify(rec,null,1)); await ctx.close(); done++; }
await browser.close(); console.log("done",done,"failed",bad,"sec",Math.round((Date.now()-T0)/1000));
