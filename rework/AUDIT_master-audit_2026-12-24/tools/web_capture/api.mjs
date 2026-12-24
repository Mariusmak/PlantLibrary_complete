import * as F from "./fixtures.mjs";
const CATS=[["conflicts",true],["low_confidence",false],["stale",true],["broken_images",true],["failed_jobs",true],["ai_extraction",false]];
/** Answers one request. o: {memberships,empty,noPlan,signedOut,over:[[method,regex,status|"abort"|"hang"|fn]],patch} */
export function answer(req,o,rec){
  const u=new URL(req.url()),p=u.pathname,m=req.method(),q=u.searchParams;
  for(const [mm,re,act] of o.over??[]) if((mm==="*"||mm===m)&&re.test(p+u.search)){ if(typeof act==="function"){const r=act(req,u);if(r)return r;} else return act; }
  const J=(b,s=200)=>({s,b}); const E=!!o.empty;
  const plants=E?[]:F.plants, locs=E?[]:F.locations, tasks=E?[]:F.tasks;
  if(p==="/api/v1/me") return o.signedOut?J({detail:"Not authenticated"},401):J(F.me);
  if(p==="/api/v1/gardens") return m==="POST"?J({sync_id:F.GID,name:"New"},201):J(o.memberships??[F.garden()]);
  if(p==="/auth/logout") return J(null,204);
  if(p==="/api/v1/plant-profiles"&&m==="GET"){let it=E&&q.get("garden_id")?[]:F.summaries;const s=(q.get("q")??"").toLowerCase();if(s)it=it.filter(x=>(x.display_name+x.scientific_name).toLowerCase().includes(s));const off=+(q.get("offset")??0),lim=+(q.get("limit")??50);return J({items:it.slice(off,off+lim),total:it.length,limit:lim,offset:off});}
  if(p==="/api/v1/plant-profiles"&&m==="POST") return J(F.detail(F.ids.pid(18)),201);
  if(p==="/api/v1/plant-profiles/from-candidate") return J(F.detail(F.ids.pid(0)),201);
  let r;
  if((r=p.match(/^\/api\/v1\/plant-profiles\/([^/]+)$/))){const d=F.detail(r[1]);return d?J(d):J({detail:"Plant profile not found"},404);}
  if(/enrichment-jobs$/.test(p)&&m==="POST") return J({...F.jobs[1]},201);
  if(p==="/api/v1/enrichment-jobs"){const st=q.getAll("status"),pf=q.get("plant_profile_id");const it=(E?[]:F.jobs).filter(j=>(!st.length||st.includes(j.status))&&(!pf||j.plant_profile_id===pf));return J({items:it,total:it.length,limit:50,offset:0});}
  if(p==="/api/v1/providers/status") return J({providers:F.providers});
  if(p==="/api/v1/search/external") return J(q.get("q")?.startsWith("zz")?{...F.external(q.get("q")),candidates:[]}:F.external(q.get("q")));
  if((r=p.match(/^\/api\/v1\/gardens\/[^/]+\/(.*)$/))){const s=r[1];let k;
    if(s==="plants") return m==="POST"?J({...F.plants[0],custom_name:"Tomato"},201):J(q.get("limit")?plants.slice(0,+q.get("limit")):plants);
    if((k=s.match(/^plants\/([^/]+)$/))){const x=F.plants.find(y=>y.sync_id===k[1]);return m==="DELETE"?J(null,204):x?J({...x,...(m==="PATCH"?req.postDataJSON():{})}):J({detail:"nf"},404);}
    if(/^plants\/[^/]+\/events$/.test(s)) return m==="POST"?J(F.events[0],201):J(o.sparse?[]:F.events);
    if(/^plants\/[^/]+\/notes/.test(s)) return m==="GET"?J(o.sparse?[]:F.notes):J(F.notes[0],m==="POST"?201:200);
    if(s==="locations") return m==="POST"?J({...F.locations[0],...req.postDataJSON()},201):J(locs);
    if((k=s.match(/^locations\/([^/]+)$/))) return m==="DELETE"?J(null,204):J({...F.locations.find(l=>l.sync_id===k[1]),...(m==="PATCH"?req.postDataJSON():{})});
    if(s==="tags") return J(E?[]:F.tags); if(s==="tag-links") return J(E?[]:F.tagLinks);
    if(s==="tasks"){const d=q.get("due"),T=F.day(0);let t=tasks;if(d==="today")t=t.filter(x=>x.status==="open"&&x.due_date===T);if(d==="overdue")t=t.filter(x=>x.status==="open"&&x.due_date&&x.due_date<T);if(q.get("from"))t=t.filter(x=>x.due_date&&x.due_date>=q.get("from").slice(0,10)&&x.due_date<=(q.get("to")??"9").slice(0,10));if(q.get("plant_instance_id"))t=t.filter(x=>x.plant_instance_id===q.get("plant_instance_id"));return J(t);}
    if((k=s.match(/^tasks\/([^/]+)$/))){const t=F.tasks.find(x=>x.sync_id===k[1]);return t?J({...t,...(m==="PATCH"?req.postDataJSON():{})}):J({detail:"nf"},404);}
    if(s==="admin-review/summary") return J({categories:CATS.map(([category,available])=>({category,count:E?0:(F.review[category]?.length??0),available}))});
    if(s==="admin-review/queue"){const c=q.get("category");return J({category:c,available:!!CATS.find(x=>x[0]===c)?.[1],items:E?[]:(F.review[c]??[])});}
    if(s==="statistics/summary") return J(E?{total_plants:0,plants_by_status:[],plants_by_health:[],plants_by_location:[],tasks_by_status:[],tasks_due_today:0,tasks_overdue:0}:F.statistics);
    if(s==="sync/status") return J({last_change_at:E?null:new Date(Date.now()-36e5).toISOString(),last_cursor:3,open_conflict_count:E||o.noConflicts?0:F.conflicts.length});
    if(s==="sync/conflicts") return J(E?[]:F.conflicts);
    if((k=s.match(/^sync\/conflicts\/([^/]+)\/resolve$/))) return J({...F.conflicts.find(c=>c.sync_id===k[1]),status:"resolved"});
    if(s==="sync/pull") return J({changes:[],next_cursor:3});
    if(s==="plans") return J(E||o.noPlan?[]:[F.plan]);
    if(/^plans\/[^/]+\/aggregate$/.test(s)) return J(F.aggregate());
    if(/^plans\/[^/]+\/batch$/.test(s)) return J({results:req.postDataJSON().operations.map(x=>({operation_id:x.operation_id,entity_sync_id:x.entity_sync_id,server_version:9,status:"applied",detail:null}))});
    if(/^plans\/[^/]+$/.test(s)&&m==="PATCH") return J({...F.plan,...req.postDataJSON(),server_version:8});
  }
  rec.unexpected.push(`${m} ${p}${u.search}`); return "abort";
}
