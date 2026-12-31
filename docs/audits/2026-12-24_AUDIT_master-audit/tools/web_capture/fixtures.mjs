// Fixture data: rich, empty; every shape from plantlibrary.openapi.yaml.
let n=0; export const uid=(k,i)=>`${k.padStart(8,"0")}-0000-4000-8000-${String(i).padStart(12,"0")}`;
const now=new Date(); const iso=(d)=>d.toISOString();
export const day=(o)=>{const d=new Date(now.getFullYear(),now.getMonth(),now.getDate()+o,12);return d.toISOString().slice(0,10)};
const ago=(o)=>iso(new Date(now.getTime()-o*864e5));
export const LONG_GARDEN="Grandmother Rosalinde's allotment and greenhouse garden on the north side of the old railway line (plot 14b)";
export const GID=uid("a1",1);
export const garden=(name="Home garden",role="owner",id=GID)=>({role,garden:{sync_id:id,name}});
export const me={sync_id:uid("ee",1),email:"robin.example@example.invalid",display_name:"Robin Example"};
// species: name, sci, family, habit, sun, water, spread, conf, review
const SP=[
["Tomato","Solanum lycopersicum","Solanaceae","annual","full_sun","high",60,"high"],
["Weeping fig","Ficus benjamina","Moraceae","tree","part_sun","medium",150,"high"],
["Lavender","Lavandula angustifolia","Lamiaceae","shrub","full_sun","low",70,"verified_by_user"],
["Rosemary","Salvia rosmarinus","Lamiaceae","shrub","full_sun","low",90,"medium"],
["Common hazel","Corylus avellana","Betulaceae","tree","part_sun","medium",400,"high"],
["Hosta 'Sum and Substance'","Hosta sieboldiana var. elegans","Asparagaceae","perennial","full_shade","high",120,"medium",true],
["Climbing rose 'New Dawn'","Rosa × wichurana 'New Dawn'","Rosaceae","climber","full_sun","medium",180,"high"],
["Zucchini","Cucurbita pepo subsp. pepo","Cucurbitaceae","annual","full_sun","high",120,"high"],
["Basil","Ocimum basilicum","Lamiaceae","annual","full_sun","medium",30,"high"],
["Garden pea","Pisum sativum","Fabaceae","climber","full_sun","medium",30,"medium"],
["Snowdrop","Galanthus nivalis","Amaryllidaceae","bulb","part_shade","medium",10,"high"],
["Male fern","Dryopteris filix-mas","Dryopteridaceae","fern","full_shade","medium",80,"low",true],
["Houseleek","Sempervivum tectorum","Crassulaceae","succulent","full_sun","very_low",20,"high"],
["Apple 'Boskoop'","Malus domestica 'Schöner von Boskoop'","Rosaceae","tree","full_sun","medium",450,"high"],
["White waterlily","Nymphaea alba","Nymphaeaceae","aquatic","full_sun","aquatic",100,"medium"],
["Fountain grass","Pennisetum alopecuroides","Poaceae","grass","full_sun","low",70,"medium"],
["Foxglove","Digitalis purpurea","Plantaginaceae","biennial","part_shade","medium",40,"high"],
["Strawberry","Fragaria × ananassa","Rosaceae","perennial","full_sun","medium",35,"high"],
["Rhubarb","Rheum rhabarbarum","Polygonaceae","perennial","part_sun","high",120,"low",true],
["Swiss cheese plant","Monstera deliciosa","Araceae","climber","part_shade","medium",120,"high"],
["Chives","Allium schoenoprasum","Amaryllidaceae","perennial","full_sun","medium",25,"high"],
["Kohlrabi","Brassica oleracea var. gongylodes","Brassicaceae","biennial","full_sun","high",30,"medium"],
["Blackcurrant","Ribes nigrum","Grossulariaceae","shrub","part_sun","medium",150,"high"],
["Peppermint","Mentha × piperita","Lamiaceae","perennial","part_sun","high",60,"high"]];
const pid=(i)=>uid("b1",i+1), lid=(i)=>uid("c1",i+1), iid=(i)=>uid("d1",i+1);
const media=(i,k,j)=>({sync_id:uid("f1",i*10+j),image_type:k,download_status:"remote_only",remote_url:`https://images.example.test/${i}-${j}.svg`,has_stored_file:false,caption:j===1?"in flower, early summer":null,photographer:j===2?null:"A. Example",license_name:"CC BY-SA 4.0",license_url:"https://creativecommons.org/licenses/by-sa/4.0/",source_name:"Wikimedia Commons",width_px:800,height_px:600,is_selected_preview:j===0,sort_order:j});
export const summaries=SP.map((s,i)=>({sync_id:pid(i),display_name:s[0],scientific_name:s[1],family:s[2],data_confidence:s[7],needs_review:!!s[8],thumbnail:i%4===3?null:media(i,"whole_plant",0)}));
export const detail=(id)=>{const i=summaries.findIndex(s=>s.sync_id===id);if(i<0)return null;const s=SP[i],m=summaries[i];const sparse=i===18;
 const src=(f,v,c="gbif",nme="GBIF",sel=true)=>({field_name:f,source_code:c,source_name:nme,normalized_value:v,retrieved_at:ago(20+i),license_name:c==="gbif"?"CC BY 4.0":null,attribution_text:c==="gbif"?"GBIF Backbone Taxonomy":null,is_user_confirmed:false,is_selected:sel});
 return {sync_id:id,display_name:s[0],scientific_name:s[1],family:s[2],data_confidence:s[7],needs_review:!!s[8],last_enriched_at:sparse?null:ago(20+i),
 taxonomy:{scientific_name:s[1],canonical_name:s[1],authorship:"L.",rank:"species",genus:s[1].split(" ")[0],species_epithet:s[1].split(" ")[1],infraspecific_epithet:null,cultivar_name:null,family:s[2],order_name:"Solanales",taxonomic_status:"accepted",identification_status:"matched",is_hybrid:s[1].includes("×"),wfo_id:"wfo-0001026293",gbif_usage_key:"2930137",powo_id:null,ipni_id:null,common_names:[{name:s[0],name_type:"common",language_code:"en",is_preferred:true},{name:"Tomate",name_type:"common",language_code:"de",is_preferred:false}]},
 display_fields:{display_name:s[0],profile_summary:sparse?null:"A widely grown garden plant. Pinch out the side shoots of cordon varieties, water at the base and keep the leaves dry; feed weekly once the first truss has set.",native_region:sparse?null:"Western South America and Central America",flower_colors:sparse?null:"yellow"},
 care_fields:{sun_requirement:sparse?"unknown":s[4],water_requirement:sparse?"unknown":s[5],watering_frequency_days:sparse?null:2,soil_ph_category:sparse?"unknown":"slightly_acidic",care_difficulty:sparse?null:"moderate",special_requirements:sparse?null:"Needs support from 40 cm; protect from rain to avoid late blight. Do not plant after potatoes.",soil_textures:sparse?[]:[{soil_texture:"loamy",suitability:"preferred"},{soil_texture:"moist_but_well_drained",suitability:"preferred"},{soil_texture:"clay",suitability:"tolerated"},{soil_texture:"sandy",suitability:"avoid"}],propagation_methods:sparse?[]:[{code:"seed",label:"Seed",difficulty:"easy"},{code:"cutting",label:"Stem cutting",difficulty:"moderate"}]},
 growth_fields:{growth_habit:s[3],life_cycle:"annual",is_evergreen:false,is_edible:true,toxicity:"mildly_toxic",mature_height_min_cm:60,mature_height_max_cm:250,hardiness_zone_min:"10",hardiness_zone_max:"11",bloom_start_month:6,bloom_end_month:9,bloom_months:sparse?[]:[{month:6,intensity:"early"},{month:7,intensity:"peak"},{month:8,intensity:"peak"},{month:9,intensity:"late"}]},
 care_schedule:sparse?[]:[{month:3,task_type:"planting_sowing",description:"Sow indoors at 20 °C",priority:"essential"},{month:5,task_type:"transplanting",description:"Plant out after the last frost",priority:"essential"},{month:6,task_type:"fertilizing",description:"Feed weekly once the first fruit has set, with a high-potash liquid feed",priority:"recommended"},{month:7,task_type:"watering",description:null,priority:"essential"},{month:7,task_type:"pruning",description:"Pinch out side shoots",priority:"recommended"},{month:8,task_type:"harvesting",description:"Pick when fully coloured",priority:"essential"},{month:10,task_type:"other",description:"Compost healthy plants only",priority:"optional"}],
 media:sparse?[]:["whole_plant","flower","fruit","leaf","seedling"].map((k,j)=>j===4?{...media(i,k,j),remote_url:null,download_status:"failed"}:media(i,k,j)),
 provenance:{field_sources:sparse?[]:[src("scientific_name",s[1]),src("family",s[2],"wfo","World Flora Online"),src("display_name",s[0],"wikidata","Wikidata"),src("native_region","Western South America","powo","Plants of the World Online"),src("order_name","Solanales")],conflicting_fields:sparse?[]:["family"]},
 mature_spread_min_cm:Math.round(s[6]*.7),mature_spread_max_cm:s[6]}};
// locations: a chain of eight levels plus siblings  [name,type,parentIndex]
const L=[["Back garden","area",null],["Vegetable plot","area",0],["Raised bed north","bed",1],["Row 2 (tomatoes and basil)","row",2],["Big blue container next to the rain barrel","container",3],["Upper planting pocket","pot",4],["Seed tray","tray",5],["Cell 7","cell",6],
["Raised bed south","bed",1],["Herb spiral","bed",0],["Orchard corner","area",0],["Shade border along the neighbour's garage wall","bed",0],["Pond","area",0],["Greenhouse","structure",0],["Front garden","area",null],["Living room windowsill","indoor",null],["Balcony","container",null]];
export const placeOf=(i)=>[2,3,4,4,8,8,9,9,10,11,11,12,13,14,14,15,15,16,1,3][i%20];
const NAMES={0:"Beefsteak tomato in the big blue container next to the rain barrel",1:"Ficus Fred",5:"Hosta by the garage wall that the slugs always find first",12:"Houseleek, roof tile planting (from Aunt Mechthild, spring 2019, third offset)"};
const ST=["established","planted","established","germinating","established","planned","dormant","established","planted","established"], HE=["good","excellent","fair","good",null,"good","poor","unknown","good","excellent"];
export const plants=Array.from({length:72},(_,i)=>{const s=i%24;const p=i%17===16?null:placeOf(i);return{sync_id:iid(i),plant_profile_id:pid(s),garden_location_id:p===null?null:lid(p),custom_name:NAMES[i]??(i%19===18?null:`${SP[s][0].replace(/'.*/,"").trim()}${i>=24?` ${Math.floor(i/24)+1}`:""}`),quantity:[1,1,3,1,6,1,2,12][i%8],current_status:i===70?"dead":i===71?"gifted":ST[i%10],health_status:HE[i%10],personal_notes:i===0?"Grown from Aunt Mechthild's seed. Very heavy fruit: tie in twice a week. The rain barrel overflows onto the roots after storms, so lift the pot in August.":null,is_favorite:i%9===0,planting_date:i%3?day(-200+i):null,position_x:null,position_y:null,drawn_diameter_m:null,garden_plan_id:null,server_version:3}});
export const locations=L.map((l,i)=>{const kids=(k)=>L.flatMap((x,j)=>x[2]===k?[j,...kids(j)]:[]);const c=(k)=>plants.filter(p=>p.garden_location_id===lid(k)&&!["dead","removed","gifted"].includes(p.current_status)).reduce((a,p)=>a+p.quantity,0);return{sync_id:lid(i),name:l[0],location_type:l[1],description:i===2?"Oak sleepers, 1.2 × 4 m, filled 2023 with compost and loam.":null,parent_location_id:l[2]===null?null:lid(l[2]),plant_count:c(i),total_plant_count:c(i)+kids(i).reduce((a,j)=>a+c(j),0),sun_exposure:i===11?"full_shade":"full_sun",soil_texture:"loamy",soil_ph:"neutral",server_version:2}});
const TT=["water","fertilize","prune","deadhead","repot","sow","harvest","inspect_pests","winter_protection","custom"];
const mk=(i,o,p,t,title,pr="normal",st="open",loc=null)=>({sync_id:uid("e1",i+1),plant_instance_id:p===null?null:iid(p),garden_location_id:loc===null?null:lid(loc),task_type:t,title,description:null,due_date:o===null?null:day(o),priority:pr,status:st});
export const tasks=[
 mk(0,-9,0,"water","Water the beefsteak tomato in the big blue container and check the rain barrel overflow","urgent"),
 mk(1,-3,6,"prune","Prune climbing rose","high"),mk(2,-2,18,"fertilize","Feed rhubarb"),mk(3,-1,null,"winter_protection","Fleece over the raised bed","high","open",2),
 mk(4,0,1,"water","Water Ficus Fred"),mk(5,0,19,"inspect_pests","Check Monstera for thrips"),mk(6,0,8,"harvest","Cut basil","low"),mk(7,0,null,"custom","Empty the greenhouse gutter","normal","open",13),mk(8,0,2,"prune","Trim lavender"),
 mk(9,1,12,"repot","Repot houseleek"),mk(10,2,3,"water","Water rosemary"),mk(11,3,5,"winter_protection","Mulch the hosta"),mk(12,5,13,"prune","Winter-prune apple","high"),
 ...Array.from({length:22},(_,k)=>mk(20+k,-20+k*2+(k%3),(k*5)%60,TT[k%10],`${["Water","Feed","Prune","Deadhead","Repot","Sow","Harvest","Check","Protect","Tidy"][k%10]} ${SP[(k*5)%24][0]}`,"normal",k<10?"done":"open")),
 mk(50,null,4,"custom","Order new labels")];
const cnt=(a,f)=>{const m=new Map();a.forEach(x=>{const k=f(x);if(k!=null)m.set(k,(m.get(k)??0)+1)});return[...m].map(([key,count])=>({key,count}))};
export const statistics={total_plants:plants.length,plants_by_status:cnt(plants,p=>p.current_status),plants_by_health:cnt(plants,p=>p.health_status??"unknown"),plants_by_location:cnt(plants,p=>locations.find(l=>l.sync_id===p.garden_location_id)?.name),tasks_by_status:cnt(tasks,t=>t.status),tasks_due_today:tasks.filter(t=>t.status==="open"&&t.due_date===day(0)).length,tasks_overdue:tasks.filter(t=>t.status==="open"&&t.due_date&&t.due_date<day(0)).length};
const EV=["watered","fertilized","pruned","harvested","repotted","treated_pest","bloom_observed","planted"];
export const events=EV.map((e,i)=>({sync_id:uid("a2",i+1),event_type:e,event_date:ago(i*9+1),title:i===3?"First ripe fruit, 412 g":null,description:i===5?"Sprayed with soft soap against whitefly; repeat in a week if the eggs are still under the lower leaves.":null}));
export const notes=[{sync_id:uid("a3",1),note_date:ago(4),title:"Late blight?",body:"Brown spots on two lower leaves. Removed them and put them in the bin, not in the compost.\n\nCheck again after the next rain."},{sync_id:uid("a3",2),note_date:ago(60),title:null,body:"Moved the container half a metre away from the barrel."}];
export const tags=["edible","from seed","gift","needs support during storms","pollinator friendly","winter hardy"].map((label,i)=>({sync_id:uid("a4",i+1),label,color:null}));
export const tagLinks=plants.slice(0,40).map((p,i)=>({sync_id:uid("a5",i+1),tag_id:tags[i%6].sync_id,entity_type:"plant_instance",entity_id:p.sync_id}));
const cf=(i,t,e,pay)=>({sync_id:uid("a6",i),entity_type:t,entity_sync_id:e,base_server_version:2,server_version_at_conflict:3,client_payload:pay,status:"open"});
export const conflicts=[cf(1,"plant_instance",iid(0),{custom_name:"Beefsteak tomato 'Marmande' in the blue container",current_status:"established",health_status:"poor",quantity:2,personal_notes:"Grown from Aunt Mechthild's seed. Lost one truss to blight on Saturday; the rest is fine."}),cf(2,"garden_location",lid(2),{name:"Raised bed 1 (north)",location_type:"bed",description:"Oak sleepers, rebuilt."}),cf(3,"care_task",tasks[1].sync_id,{status:"done",completed_at:ago(0)}),cf(4,"plant_instance",iid(12),{health_status:"fair",is_favorite:false}),cf(5,"plant_instance",uid("dead",9),{custom_name:"Gone"})];
const rq=(c,id,summary,detail)=>({id,category:c,summary,detail});
export const review={conflicts:conflicts.map(c=>rq("conflicts",c.sync_id,"Conflict",null)),
 stale:[18,5,11].map((i,k)=>rq("stale",pid(i),SP[i][0],{plant_profile_id:pid(i),display_name:SP[i][0],scientific_name:SP[i][1],last_enriched_at:ago(212+k*90),days_stale:212+k*90})),
 broken_images:[rq("broken_images",uid("a7",1),"Photo failed to download",{image_type:"user_photo",download_status:"failed",plant_profile_id:null,plant_instance_id:iid(0),remote_url:null,created_at:ago(3)}),rq("broken_images",uid("a7",2),"Lavender — image failed",{image_type:"flower",download_status:"queued",plant_profile_id:pid(2),plant_instance_id:null,remote_url:null,created_at:ago(3)})],
 failed_jobs:[rq("failed_jobs",uid("a8",1),"Rhubarb failed",{job_id:uid("a8",1),job_type:"profile_enrichment",plant_profile_id:pid(18),display_name:"Rhubarb",message:"Every provider failed: GBIF timed out after 30 s, POWO answered 503",finished_at:ago(1)})]};
export const providers=[["gbif","GBIF",true,"ready","success",null],["wfo","World Flora Online",true,"ready","success",null],["trefle","Trefle",true,"needs_key",null,null],["powo","Plants of the World Online",true,"ready","connection_failed","connection_failed"],["perenual","Perenual",true,"ready","rate_limited","rate_limited"],["inat","iNaturalist",false,"disabled",null,null]].map(([provider,display_name,configured,readiness,lo,le])=>({provider,display_name,configured,readiness,last_outcome:lo,last_error_class:le,last_checked_at:lo?ago(0):null,detail:le?"HTTPSConnectionPool: read timed out":null}));
export const jobs=["running","queued","completed","failed","cancelled","needs_user_choice","completed","completed"].map((status,i)=>({sync_id:uid("a9",i+1),job_type:["profile_enrichment","image_search","refresh_profile"][i%3],status,plant_profile_id:pid([18,5,0,18,2,11,6,7][i]),plant_profile_display_name:SP[[18,5,0,18,2,11,6,7][i]][0],input_query:SP[[18,5,0,18,2,11,6,7][i]][1],progress_percent:status==="running"?40:null,message:status==="failed"?"Every provider failed: GBIF timed out after 30 s":null,created_at:ago(i*.3),started_at:status==="queued"?null:ago(i*.3),finished_at:["completed","failed","cancelled"].includes(status)?ago(i*.3):null}));
export const external=(q)=>({query:q,candidates:[["Tomato","Solanum lycopersicum L.","Solanaceae","high",["gbif","wfo"]],["Cherry tomato","Solanum lycopersicum var. cerasiforme (Dunal) D.M.Spooner, G.J.Anderson & R.K.Jansen","Solanaceae","medium",["gbif"]],["Currant tomato","Solanum pimpinellifolium L.","Solanaceae","medium",["wfo"]],["Tamarillo","Solanum betaceum Cav.","Solanaceae","low",["gbif"]],[null,"Solanum cheesmaniae (L.Riley) Fosberg","Solanaceae","low",["gbif"]],["Cape gooseberry","Physalis peruviana L.","Solanaceae",null,["wfo"]]].map(([display_name,scientific_name,family,confidence,s],i)=>({display_name,scientific_name,family,rank:"species",gbif_usage_key:String(2930137+i),wfo_id:null,powo_id:null,ipni_id:null,thumbnail_url:null,confidence,sources:s.map(c=>({source_code:c,source_name:c==="gbif"?"GBIF":"World Flora Online",external_id:String(2930137+i)}))})),
 providers:[["gbif","GBIF","success",5],["wfo","World Flora Online","success",3],["trefle","Trefle","skipped_no_api_key",0],["powo","Plants of the World Online","connection_failed",0],["perenual","Perenual","rate_limited",0]].map(([source_code,source_name,outcome,candidate_count])=>({source_code,source_name,outcome,candidate_count,detail:null}))});
// plan 18 x 12 m
export const PLAN=uid("ab",1);
export const plan={sync_id:PLAN,name:"Home garden plan",width_m:18,depth_m:12,boundary_points:null,north_angle_deg:20,grid_step_m:0.25,server_version:7};
let si=0; const sh=(kind,geometry,x_m,y_m,o={})=>({sync_id:uid("ac",++si),garden_plan_id:PLAN,kind,geometry,x_m,y_m,rotation_deg:0,width_m:null,depth_m:null,points:null,stroke_width_m:null,surface_kind:null,line_kind:null,symbol_id:null,text:null,text_size:null,relative_height_m:null,z_index:si,is_locked:false,garden_location_id:null,server_version:2,...o});
const R=(w,d,o)=>({width_m:w,depth_m:d,...o});
export const shapes=[
 sh("surface","rect",9,6,R(17.4,11.4,{surface_kind:"lawn",is_locked:true})),
 sh("surface","rect",3.4,10.6,R(5.6,1.8,{surface_kind:"paving"})),
 sh("surface","polygon",9,8.6,{points:[[-6,-.5],[5.5,-.7],[5.5,.3],[-6,.4]],surface_kind:"gravel"}),
 sh("area","rect",3,2.2,R(4,1.4,{surface_kind:"raised_bed",garden_location_id:lid(2)})),
 sh("area","rect",3,4.6,R(4,1.4,{surface_kind:"raised_bed",garden_location_id:lid(8)})),
 sh("area","ellipse",7.6,4,R(2.6,2.6,{surface_kind:"bed",garden_location_id:lid(9)})),
 sh("area","polygon",13.8,3.2,{points:[[-3,-2.4],[3.6,-2.4],[3.6,2],[.5,2.4],[-3,1.2]],surface_kind:"mulch",garden_location_id:lid(10)}),
 sh("area","rect",17.1,8.3,R(1.2,6,{surface_kind:"soil",garden_location_id:lid(11)})),
 sh("area","ellipse",13,9.6,R(3.6,2.4,{surface_kind:"water",garden_location_id:lid(12)})),
 sh("line","polyline",9,.35,{points:[[-8.5,0],[8.5,0]],line_kind:"hedge",stroke_width_m:.5}),
 sh("line","polyline",.3,6,{points:[[0,-5.5],[0,5.5]],line_kind:"fence",stroke_width_m:.1}),
 sh("symbol","point",7.6,10.6,R(3,2,{symbol_id:"greenhouse",text:"Greenhouse"})),
 sh("symbol","point",.9,3.4,R(.6,.6,{symbol_id:"rain-barrel"})),
 sh("symbol","point",3.2,10.6,R(1.6,1.4,{symbol_id:"table-chairs"})),
 sh("symbol","point",10.6,7.2,R(1.6,.6,{symbol_id:"bench",rotation_deg:15})),
 sh("symbol","point",10.2,1.5,R(1,1,{symbol_id:"compost-bin"})),
 sh("symbol","point",5.4,8.6,R(1,1,{symbol_id:"fire-pit"})),
 sh("symbol","point",16,1.6,R(5,5,{symbol_id:"tree-deciduous",text:"Neighbour's walnut"})),
 sh("label","point",3.4,9.5,{text:"Terrace",text_size:"medium"}),
 sh("label","point",13,11.3,{text:"Frog pond – keep clear in March",text_size:"small"})];
const P=(i,x,y,l,d=null)=>({i,x,y,l,d});
const placed=[P(0,1.6,2.2,2),P(24,2.3,2,2),P(48,3,2.4,2),P(8,3.6,1.9,2),P(32,4,2.4,2),P(20,4.6,2.1,2),P(7,2,4.6,8),P(9,3,4.3,8),P(21,3.6,4.8,8),P(17,4.3,4.5,8),P(33,4.6,4.9,8),P(2,7.2,3.4,9),P(3,8.1,3.5,9),P(26,7.1,4.5,9),P(27,8.2,4.5,9),P(23,7.6,4,9),P(13,12.6,2.4,10,3),P(22,14.6,4,10),P(46,16,4.2,10),P(4,15.4,2.6,10,3.4),P(5,17,6.2,11),P(11,17.1,7.4,11),P(29,17,8.6,11),P(35,17.1,9.8,11),P(16,17,10.8,11),P(14,12.4,9.4,12),P(38,13.8,9.9,12),P(15,10.8,10.6,12),P(6,6.2,.9,null)];
export const aggregate=()=>{const m=new Map(placed.map(p=>[p.i,p]));return{plan,shapes,locations:locations.map(({plant_count,total_plant_count,...l})=>l),plants:plants.map(({personal_notes,is_favorite,...p},i)=>{const q=m.get(i);return q?{...p,garden_plan_id:PLAN,position_x:q.x,position_y:q.y,drawn_diameter_m:q.d,garden_location_id:q.l===null?null:lid(q.l),current_status:p.current_status}:p}),profiles:Object.fromEntries(SP.map((s,i)=>[pid(i),{display_name:s[0],scientific_name:s[1],growth_habit:s[3],mature_spread_min_cm:Math.round(s[6]*.7),mature_spread_max_cm:s[6],sun_requirement:s[4]}]))}};
export const ids={pid,lid,iid};
