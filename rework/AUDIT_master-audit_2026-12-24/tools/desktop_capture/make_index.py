import json,glob,collections
from pathlib import Path
OUT=Path("G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/screens/desktop")
seen={}; msgs=collections.defaultdict(set); cnt=collections.Counter(); net=0
for f in sorted(glob.glob('logs/*.json'),key=lambda p:('partial' in p,p)):
    if 'verify' in f: continue
    d=json.load(open(f,encoding='utf-8')); net+=len(d['network'])
    for s in d['shots']: seen[s['file']]=s
    for m in d['messages']:
        k=(m['kind'],m['text'][:200]); cnt[k]+=1; msgs[k].add(m['shot'].split('__light')[0].split('__dark')[0])
D={ # base -> (what, odd)
"dashboard__full":("Dashboard with care tasks, data quality, recently added","19, 20, 22: raw blue link, 'Added' always '—', scientific name cut, grey cell blocks, subtitle wraps"),
"dashboard__full_scrolled":("Dashboard scrolled to the end (near-duplicate, shows the whole Recently added table)","19, 20"),
"dashboard__empty":("Dashboard, empty library","20 (subtitle wraps)"),
"shell_menu_file__open":("File menu open over the Dashboard","ok; PDF export disabled with its reason"),
"shell_menu_edit__no_plant_selected":("Edit menu, nothing selected","ok"),
"dialog_quick_switcher__open":("Quick switcher over the Dashboard","last visible row cut at the list edge"),
"shell_toasts__three":("Success, error and info toast with Undo over the plant list","24: opaque block behind the stack, unequal widths"),
"plants_list__full":("Plants, list, filter panel open (its default)","15: Action column hidden, 'Planted' cut, sideways scroll"),
"plants_list__row_selected":("Plants, one row selected","15; accent bar repeats inside the row"),
"plants_list__filters_closed":("Plants, filter panel closed","16 px-size thumbnails fine; at 1280 a needless scrollbar (hidden 1 px)"),
"plants_list__filter_no_match":("Plants, two filters, no match","ok"),
"plants_list__search_no_match":("Plants, library search without a match","ok"),
"plants_list__search_match":("Plants, library search 'rose'","ok"),
"plants_list__grid":("Plants, photo grid","14: long names run over the photo"),
"plants_list__grid_profiles":("Plant profiles, photo grid","14"),
"plants_list__profiles":("Plant profiles, list","ok"),
"plants_list__row_menu":("Plants, context menu of a row","ok"),
"plants_list__empty":("Plants, empty library","filter panel open although there is nothing to filter"),
"plant_detail_overview__full":("Plant detail, Overview, full data","1: content crushed; 16"),
"plant_detail_overview__sparse":("Plant detail, Overview, plant with almost no data","1; hero placeholder is an empty square"),
"plant_detail_overview__long_name":("Plant detail, Overview, long name and long summary","1: worst case, facts cut in half"),
"plant_detail_overview__no_instance":("Plant detail, Overview, profile without a garden plant","1; 'Edit/Delete garden instance' still shown"),
"plant_detail_care__full":("Plant detail, Care profile","16, 18 ('sandy, well_drained'); at 1280: 6"),
"plant_detail_care__pests":("Plant detail, Care, pests and diseases","16; first list row cut in half"),
"plant_detail_care__sparse":("Plant detail, Care, no care profile","16"),
"plant_detail_garden__full":("Plant detail, Garden, top","16"),
"plant_detail_garden__full_scrolled":("Plant detail, Garden, scrolled to events and notes","notes are one line each, 1830 px hidden sideways"),
"plant_detail_garden__long_notes":("Plant detail, Garden, long personal note","notes on one line"),
"plant_detail_media__full":("Plant detail, Media, garden plant with one own photo","5: the profile's four local photos are missing"),
"plant_detail_media__sparse":("Plant detail, Media, no image","ok"),
"plant_detail_media__profile_images":("Plant detail, Media, profile with four local photos and one broken remote record","5: 'No images saved' under the photo itself"),
"plant_detail_data__full":("Plant detail, Data, source records, conflicts, provenance","18 (raw values); second conflict row cut"),
"plant_detail_quality__full":("Plant detail, Quality","18; 'Images: 0%' with five images"),
"plant_detail_quality__sparse":("Plant detail, Quality, 14 fields missing","2: unreadable heap of labels"),
"dialog_edit_profile__full":("Edit profile","4"),
"dialog_edit_plant__full":("Edit garden plant","4"),
"dialog_reenrich__offline":("Re-enrich, choice of providers, offline","4 (check the button variant)"),
"dialog_data_conflict__full":("Data conflict of one field","4, 17, 18"),
"dialog_add_task__empty_form":("Add task","ok; year of the date touches the arrow"),
"dialog_confirm_delete__plant":("Confirm deleting a garden plant","4: delete button is not red"),
"dialog_confirm_delete__location":("Confirm deleting a location","4; 'holds 1 sub-locations'"),
"dialog_image_viewer__full":("Image viewer","Previous and Next look active with one image"),
"dialog_image_attribution__full":("Attribution of an own photo","13: 'Restricted' unreadable, and wrong in sense for an own photo"),
"search__pre_search":("Search (botanical databases) before a search","25"),
"search__empty_first_run":("Search, empty library","25"),
"search__offline_notice":("Search, offline","25"),
"search__provider_error":("Search, provider error (view's own handler called)","25; page empty below the bar"),
"search__no_results":("Search, no results (view's own handler called)","25"),
"search__matches_injected":("Search, three matches (answer handed to the view's handler)","25: hybrid mark '[x]' stands alone"),
"search__direct_match_injected":("Search, one direct match (answer handed to the view's handler)","25: card fills the page"),
"calendar__month":("Calendar, December","7: today not visible, three weeks shown; at 1280 one week. The 'overdue Chives' chip comes from the fixture"),
"calendar__day_open":("Calendar, day list of today","8: no task titles; popup away from its hidden day"),
"calendar__task_open":("Calendar, one task's popup","8"),
"calendar__empty":("Calendar, empty library","20; the full month fits here"),
"statistics__full":("Statistics, top","20; each chart repeats its numbers as a text line; bar start shifts with a long label"),
"statistics__full_scrolled":("Statistics, end","20"),
"statistics__empty":("Statistics, empty library","20"),
"locations__full":("Locations, nothing selected","20"),
"locations__selected":("Locations, South border selected","21: open buttons empty, list three rows high"),
"locations__empty":("Locations, empty library","20"),
"dialog_location_add__empty_form":("Add location","4"),
"dialog_location_add__missing_name_error":("Add location, name missing","4"),
"dialog_location_edit__full":("Edit location","4"),
"dialog_area_edit__full":("Edit area of the plan","11: help text runs into the Kind box; 4"),
"garden_plan__view":("Garden plan, reading","9, 10"),
"garden_plan__view_area_selected":("Garden plan, area selected","9, 10; lines cut in the side panel"),
"garden_plan__view_plant_selected":("Garden plan, plant selected","9, 10"),
"garden_plan__view_hover_card":("Garden plan, hover card","9, 10"),
"garden_plan__edit_library_open":("Garden plan, editing, Library","9, 10: 'Plant' column 'Pl', tile text cut"),
"garden_plan__edit_area_selected":("Garden plan, editing, area in the inspector","9, 10; panel text touches the edge"),
"garden_plan__edit_plant_selected":("Garden plan, editing, plant in the inspector","9, 10"),
"garden_plan__edit_elements_tab":("Garden plan, editing, Elements list","9: names cut"),
"garden_plan__edit_draw_tool":("Garden plan, editing, Surface tool","tool rail widens and pushes the canvas aside"),
"garden_plan__empty":("Garden plan, none yet","ok"),
"dialog_plan_setup__empty":("Set up the garden plan","narrow dialog that scrolls; 4"),
"dialog_plan_settings__full":("Plan settings","narrow dialog that scrolls; 4, 17"),
"dialog_plan_label__empty_form":("Text label for the plan","4"),
"admin_review__low_confidence":("Admin review, Low confidence","badge cut ('Low confider'); 20"),
"admin_review__data_conflicts":("Admin review, Data conflicts","3: buttons overlap; 18"),
"admin_review__missing_data":("Admin review, Missing data","3: buttons overlap, names cut"),
"admin_review__failed_jobs":("Admin review, Failed jobs","no action to retry in the row"),
"admin_review__ai_extraction":("Admin review, AI extraction","ok"),
"admin_review__empty":("Admin review, empty library","20"),
"dialog_field_review__full":("Low-confidence fields of Fig","field name cut 'Water …' beside free space"),
"sources__full":("Sources & imports with six jobs","23: jobs cut and scroll sideways"),
"sources__empty":("Sources & imports, no job","23: 'Manual' reads Not ready"),
"dialog_provider_setup__full":("Provider setup","4, 16 ('Save  close')"),
"dialog_provider_setup__first_launch":("Provider setup, empty library","4, 16"),
"settings_general__full":("Settings, General","20"),
"settings_appearance__full":("Settings, Appearance","20"),
"settings_data_sources__full":("Settings, Data sources","20; provider rows do not line up in columns"),
"settings_tasks_reminders__full":("Settings, Tasks & reminders","20"),
"settings_storage_data_management__full":("Settings, Storage & data management","20; section name cut in the list"),
"settings_account_sync__full":("Settings, Account & sync, signed out, offline, two conflicts","'Last sync: — — Idle'; Connect as wide as the page"),
"dialog_sync_conflicts__list":("List of sync conflicts","3: buttons overlap"),
"dialog_sync_conflict__review":("One sync conflict, this device and server","4, 17; status in lower case"),
"dialog_first_sync__offline":("First-sync assistant, offline","11: both notices cut; 18 ('9 garden location, 1 garden plan')"),
"dialog_tags__full":("Tags","12: whole rows in the tag colour, dark on mid-green"),
"dialog_backup__ready":("Create backup","4"),
"dialog_restore__ready":("Restore backup","11: warning cut in half; 4"),
"dialog_about__full":("About","ok; long paths break after 'G:'"),
"dialog_export_scope__json":("JSON export, choice of scope","ok"),
"wizard_add_plant__step1_empty":("Add plant 1, empty","ok"),
"wizard_add_plant__step1_name":("Add plant 1, name entered","ok"),
"wizard_add_plant__step1_missing_name_error":("Add plant 1, name missing","ok"),
"wizard_add_plant__step2_matches_injected":("Add plant 2, three matches (handed to the wizard's handler)","17, 18 ('Wfo', 'Gbif')"),
"wizard_add_plant__step2_offline_search":("Add plant 2, search without a connection","'Searching for …' stays after the search ended; no word about being offline"),
"wizard_add_plant__step3_manual_profile":("Add plant 3, profile by hand","hints wrap into three short lines"),
"wizard_add_plant__step4_images":("Add plant 4, images","preview hint overlaps the preview frame"),
"wizard_add_plant__step5_garden":("Add plant 5, garden details","2nd worst: finding 3a, fields overlap and cannot be read"),
"wizard_add_plant__step6_confirm":("Add plant 6, confirm","18 (date as 2026-12-24)"),
}
D["plants_list__filters_closed"]=("Plants, filter panel closed","at 1280 a needless scrollbar (1 px hidden)")
D["wizard_add_plant__step5_garden"]=("Add plant 5, garden details","26: fields overlap and cannot be read")
D["dialog_reenrich__offline"]=("Re-enrich, choice of providers, offline","4")
def ref(o):
    import re
    return re.sub(r'(?<![\w\'.:-])(\d{1,2})(?=[,;:]| \(|$)', lambda m:f"D-{int(m.group(1)):02d}", o)
files=sorted(p.name for p in OUT.glob("*.png"))
rows=[];miss=[]
for f in files:
    b=f[:-4]; small=b.endswith("__1280"); b=b.removesuffix("__1280"); base,theme=b.rsplit("__",1)
    if base not in D or f not in seen: miss.append(f); continue
    w,o=D[base]; s=seen[f]
    if small and base=="calendar__month": o="7: only one week of the month visible"
    rows.append(f"| `{f}` | {w}{' — window title: '+s['title'] if s['title'] and s['title']!='PlantLibrary' and not base.startswith(('dashboard','plants','plant_','search','cal','stat','loc','garden','admin','sources','settings','shell')) else ''} | {s['size'][0]}×{s['size'][1]} | {ref(o)} |")
print("missing",miss,"rows",len(rows),"net",net)
for k,v in cnt.items(): print(v,k,sorted(msgs[k])[:40])
head=Path("index_head.md").read_text(encoding="utf-8")
t=["| Message (all runs) | Times | Shots |","|---|---|---|"]
for k,v in cnt.most_common():
    if 'wizard after' in k[1]: continue
    t.append(f"| {k[1]} | {v} | {', '.join(sorted(msgs[k]))} |")
body=head.replace("@@N@@",str(len(files))).replace("@@MSG@@","\n".join(t)).replace("@@ROWS@@","\n".join(["| File | Shows | Size | Odd (finding GUI-D-nn, or a note) |","|---|---|---|---|"]+rows)).replace("@@NET@@",str(net))
(OUT/"INDEX_desktop.md").write_text(body,encoding="utf-8")
