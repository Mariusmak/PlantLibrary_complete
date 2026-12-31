# Desktop screenshots, 2026-12-24

199 PNG files of the real `MainWindow` and its dialogs, taken by script. PyApp `HEAD`
`fea9084cde011f81980abfb8631c33eef835e436`, plus the uncommitted changes of the running driver session
(five sync and repository modules, a new `profile_link_service.py`, and migration `m0018`, so About shows schema 0018). They touch
no view.

## How they were made

- Name: `<view>__<state>__<light|dark>.png`; `__1280` at the end means a 1280×800 window, otherwise 1600×1000.
- Library: 32 profiles, 30 garden plants, 9 locations, a 20 × 12 m plan with 22 placed plants, tasks, events, notes, tags,
  3 data conflicts, 6 jobs, 2 sync conflicts. All generated. An empty library for the empty states.
- Isolation: app data in the scratch folder, checked before the start; credential store replaced by one in memory; sockets
  refused. Network attempts logged: 0.
- Images could be attached: 19 generated pictures through `ImageService.add_profile_photo`, one through `add_user_photo`.
- Platform `offscreen`, style forced to `windows11`, font Segoe UI 9, light system palette. Text is drawn by FreeType, so
  its edges differ from a real Windows screen. Fusion, the platform's own choice, gave almost the same pictures.
- Dialogs have no window frame; their title is in the table. Popups and menus are painted at their real place.
- `*_injected`, `search__provider_error` and `search__no_results`: the answer was handed to the view's own handler.
- The dark pass of the full library leaves out 39 states whose structure the light pass already shows.
- Fixture fault, not a defect: the calendar shows a snoozed task ("Chives", 20 Dec) as overdue. The fixture snoozed it with
  the repository call, which does not move the due date; the app uses `TaskService.snooze_task`, which does.
- Scripts: `G:\Programmierung\PlantLibrary\.tmp\audit-2026-12-24\desktop-shots\` (`make_fixture.py`, `shoot.py`, `shots.py`).

## Not reached

| View or state | Why |
|---|---|
| Live search running, wizard enrichment progress, image candidates from providers | needs the network |
| Signed in to an account, sync running, first sync running or finished | needs the server |
| File choosers of import, export, backup, restore, add image; export finished | native windows |
| Loading skeletons, "could not load" regions | the local library answers at once; no fault was injected |
| Dragging on the plan, drawing a shape, discard-changes question | not scripted |
| View, Tools and Help menus | left out; same component as File and Edit |
| Source detail, provider result detail, field provenance detail, conflict detail dialogs | not scripted |
| Care by month | the app says it "isn't available yet" |

## Messages while shooting

No Python exception and no logged warning or error in any run. The Qt lines below come from the offscreen platform.

| Message (all runs) | Times | Shots |
|---|---|---|
| This plugin does not support propagateSizeHints() | 47 | dialog_about__full, dialog_area_edit__full, dialog_backup__ready, dialog_confirm_delete__location, dialog_confirm_delete__plant, dialog_data_conflict__full, dialog_edit_plant__full, dialog_edit_profile__full, dialog_export_scope__json, dialog_field_review__full, dialog_first_sync__offline, dialog_image_attribution__full, dialog_image_viewer__full, dialog_location_add__empty_form, dialog_location_add__missing_name_error, dialog_location_edit__full, dialog_plan_label__empty_form, dialog_plan_settings__full, dialog_plan_setup__empty, dialog_provider_setup__first_launch, dialog_provider_setup__full, dialog_quick_switcher__open, dialog_reenrich__offline, dialog_restore__ready, dialog_sync_conflict__review, dialog_sync_conflicts__list, dialog_tags__full |
| no calendar popup is visible | 16 | calendar__day_open, calendar__task_open |
| This plugin does not support raise() | 15 | calendar__day_open, calendar__task_open, dialog_quick_switcher__open, garden_plan__view_hover_card, plants_list__row_menu, shell_menu_edit__no_plant_selected, shell_menu_file__open |
| This plugin does not support grabbing the keyboard | 9 | calendar__day_open, calendar__task_open, plants_list__row_menu, shell_menu_edit__no_plant_selected, shell_menu_file__open |

The line about the calendar popup is the script's own: it comes from partial runs that skipped the calendar.

## Findings

"Checked" says what was done beyond looking at the picture. Code places are under
`G:\Programmierung\PlantLibrary\PlantLibrary_PyApp\app\`. Covering rows were searched only in the PyApp packages, by file
name and keyword; "none found" is no proof that there is none.

### GUI-D-01 The Overview tab of a plant is crushed instead of scrolling
- **Place:** `gui/views/plant_detail_view.py` (tab added at :840; Care and Garden have a scroll area, Overview has none).
  `plant_detail_overview__full`, `__sparse`, `__long_name`, `__no_instance`.
- **Effect:** facts are cut in half and the "Care detail" fields shrink to lines at 1600×1000. Checked: still crushed at
  1920×1032 (a maximised Full HD window); readable at 1920×1400.
- **Change:** put the tab's content in a scroll area.
- S, high priority, confidence high. **Covered by:** none found.

### GUI-D-02 Missing fields on the Quality tab are an unreadable heap
- **Place:** `gui/widgets/missing_fields_widget.py` (`set_fields`), tab at `plant_detail_view.py:1502`.
  `plant_detail_quality__sparse`.
- **Effect:** with 14 missing fields the names lie on top of each other and the reasons are 1 px high. Checked: the same at
  1920×1032.
- **Change:** scroll the tab; give each reason once instead of once per field.
- S, high, confidence high. **Covered by:** none found (`PY-DM-DETAIL-05` made the reasons and is `needs-reverify`).

### GUI-D-03 Buttons overlap across table rows
- **Place:** `gui/views/admin_review_view.py` (Data conflicts and Missing data; only one table there calls
  `resizeRowsToContents`, :800) and `gui/dialogs/sync_conflict_list_dialog.py`. `admin_review__data_conflicts`,
  `admin_review__missing_data`, `dialog_sync_conflicts__list`.
- **Effect:** rows are 30 px high, their buttons need 44 px; a click can hit the neighbour's button, and plant names are cut.
  Checked: row heights read from the two Admin review tables, also after Refresh with the tab open.
- **Change:** set the row height from the cell widgets in all three tables.
- S, high, confidence high. **Covered by:** none found (`PY-DM-ADMIN-01` is `needs-reverify`).

### GUI-D-04 The main button of most dialogs is not styled; delete is not red
- **Place:** `gui/widgets/dialog_scaffold.py:118-130`: `variant` is set after `addButton`. `dialog_edit_profile__full`,
  `dialog_confirm_delete__plant`, and the other dialogs built with it.
- **Effect:** Save, Apply and "Delete Lavender" look like Cancel. "Save task" in the Add task dialog is green. Checked: the
  buttons carry the right `variant`; after a repolish of the style they turn green and red.
- **Change:** repolish the button after setting the property, as `gui/widgets/action_button.py` does.
- S, high, confidence high (seen offscreen; not seen on a real Windows screen). **Covered by:** none found
  (`PY-DM-DLG-04` is `needs-reverify`).

### GUI-D-05 A photo added to a plant profile never appears in Media
- **Place:** `services/image_service.py:177` (`get_licensed_images` asks for `license_name IS NOT NULL`), called at
  `gui/views/plant_detail_view.py:1555`; "Add image" stores the photo without a licence (`:2504`), as the wizard does
  (`gui/wizard/add_plant_wizard.py:1305`). `plant_detail_media__profile_images`, `plant_detail_media__full`.
- **Effect:** the header shows the user's photo and Media says "No images saved". Checked: four photos attached through the
  same service call, none listed. The garden plant's own photos have an exception for this case (`:1569`); profiles do not.
- **Change:** let local photos (`remote_url IS NULL`) pass the filter for profiles too.
- S, high, confidence high. **Covered by:** none found (`PY-DM-FIX-13` touches the function, not this case).

### GUI-D-06 At 1280×800 the buttons of the plant header lose their words
- **Place:** header card of `gui/views/plant_detail_view.py`. `plant_detail_care__full__light__1280`, `__dark__1280`.
- **Effect:** "Delete garden instance" reads "garden in", "Edit garden instance" reads "garden inst". Checked: 143 px
  needed, 99 px given.
- **Change:** move the actions under the name, or into a menu, when the header is narrow.
- S, high, confidence high. **Covered by:** none found.

### GUI-D-07 The calendar does not show today
- **Place:** `gui/views/calendar_view.py`. `calendar__month`, all sizes.
- **Effect:** Bloom periods take the height. At 1600×1000 three weeks are visible and 24 December is not; at 1280×800 one
  week. Checked: also three weeks at 1920×1032; the full month needs about 1400 px.
- **Change:** give the month its full height and let the page scroll, or scroll the grid to today.
- M, high, confidence high. **Covered by:** none found.

### GUI-D-08 The calendar's day list names plant and type, not the task
- **Place:** day form in `gui/views/calendar_view.py` (`_DayFormRow`, :423). `calendar__day_open`, `calendar__task_open`.
- **Effect:** "Lavender / Custom" instead of "Order gravel for the lavender". Two custom tasks of a plant look the same.
- S, medium, confidence high. **Covered by:** none found.

### GUI-D-09 The garden list hides its names
- **Place:** `gui/garden_plan/garden_list.py` (no column width set), `elements_list.py`, `library_panel.py`.
  `garden_plan__*`.
- **Effect:** names read "Home…", "H…" or nothing; only the counts are readable. Checked: name column 82 px, count column
  162 px in a 260 px list, also at 1920 px width.
- **Change:** stretch the name column, shorten the count text.
- S, high, confidence high. **Covered by:** none found (`PY-GP1-LIST-01` is done).

### GUI-D-10 Labels on the plan overlap; side panel text is cut
- **Place:** `gui/garden_plan/scene.py`, `plant_panel.py`, `inspector.py`. `garden_plan__view`,
  `garden_plan__view_area_selected`.
- **Effect:** "South border" and "Herb corner" print over each other; "Size" and the "none planned" lines are cut; panel text
  touches the window's edge.
- S, medium, confidence high. **Covered by:** none found.

### GUI-D-11 Notices in small dialogs are cut in half
- **Place:** `gui/dialogs/backup_restore_dialog.py:45`, `gui/wizard/first_sync_assistant_dialog.py:53`,
  `gui/dialogs/location_dialog.py:88` (fixed start sizes). `dialog_restore__ready`, `dialog_first_sync__offline`,
  `dialog_area_edit__full`.
- **Effect:** the warning that a restore replaces the current data cannot be read; in Edit area the help text runs into the
  Kind box.
- **Change:** size the dialog from its content.
- S, high, confidence high. **Covered by:** none found.

### GUI-D-12 The tag list paints whole rows in the tag's colour
- **Place:** `gui/dialogs/tag_dialog.py:230`. `dialog_tags__full`.
- **Effect:** a solid green block with weak contrast; the selected tag is the only one that does not show its colour.
- **Change:** a colour dot beside the name.
- S, medium, confidence high. **Covered by:** none found.

### GUI-D-13 "Restricted" cannot be read in the attribution dialog
- **Place:** `gui/dialogs/image_attribution_dialog.py`. `dialog_image_attribution__full`.
- **Effect:** dark text on an orange-red bar; it is also said of the user's own photo.
- S, medium, confidence high. **Covered by:** none found.

### GUI-D-14 Long names run over the photo in the plant grid
- **Place:** `gui/views/plant_list_view.py:329` (`_PlantGridCard`). `plants_list__grid`, `plants_list__grid_profiles`.
- S, medium, confidence high. **Covered by:** none found.

### GUI-D-15 The plant table does not fit beside its own filter panel
- **Place:** `gui/views/plant_list_view.py`. `plants_list__full`, `plants_list__row_selected`.
- **Effect:** the panel is open by default; "Planted" is cut and the Open buttons are out of sight at 1600 px; at 1280 px
  Confidence is gone too.
- S, medium, confidence high. **Covered by:** the journal of `PYDM1-B73` names the sideways scroll for long names only.

### GUI-D-16 "&" is swallowed
- **Place:** `gui/views/plant_detail_view.py:866, 931, 1021, 1039`, `gui/dialogs/provider_setup_dialog.py:258`.
- **Effect:** "Pests  diseases", "Garden location  status", "Save  close". The `&` also makes the space a shortcut mark.
- **Change:** write `&&` in button and group titles.
- S, low, confidence high (:1039 read in the code only). **Covered by:** none found.

### GUI-D-17 Radio buttons look like check boxes
- **Place:** the radio indicator in `resources/styles/*.qss`. `dialog_data_conflict__full`, `dialog_sync_conflict__review`,
  `wizard_add_plant__step2_matches_injected`, `dialog_plan_settings__full`.
- **Effect:** squares for a choice of one.
- S, medium, confidence medium (offscreen only). **Covered by:** none found.

### GUI-D-18 Stored values and codes are shown as text
- **Place:** several views. `plant_detail_care__full`, `plant_detail_data__full`, `plant_detail_quality__full`,
  `admin_review__data_conflicts`, `dialog_data_conflict__full`, `dialog_first_sync__offline`, `wizard_…step6_confirm`.
- **Effect:** "sandy, well_drained", "full_sun vs part_shade", "sun_requirement: full_sun (perenual)", "Wfo", "Soil Ph
  Category", "8 plant event, 3 plant note", "2026-12-24".
- M, medium, confidence high. **Covered by:** none found.

### GUI-D-19 Dashboard: raw blue link, and "Added" is always "—"
- **Place:** `gui/views/dashboard_view.py:223` (rich-text link without a colour) and `:568`: it reads `created_at`,
  which `ProfileDetail` (`dto/profile_detail.py:143`) does not have, and falls back to the date of the last enrichment. `dashboard__full`.
- **Effect:** in the dark theme "View all plants" is dark blue on black and nearly invisible. The scientific name is cut.
- S, medium, confidence high. **Covered by:** the cut name is the
  finding without a row in the journal of `PYDM1-B73`.

### GUI-D-20 Page subtitles wrap after a few words
- **Place:** `gui/widgets/page_header.py:44-52` (wrapping label beside a stretch). Dashboard, Calendar, Statistics,
  Locations, Garden plan, Admin review, Settings.
- **Effect:** "26 care tasks in / December" beside an empty row. **Change:** give the text column the stretch.
- S, medium, confidence high. **Covered by:** none found.

### GUI-D-21 Locations: empty open buttons, a list three rows high
- **Place:** `gui/views/locations_view.py:267` (button text "→" is not visible in its fixed size). `locations__selected`.
- **Effect:** a box without a sign at each plant; the list scrolls after three plants above an empty page; all rows look
  selected; three plants named "Lavender" cannot be told apart.
- S, medium, confidence high. **Covered by:** none found.

### GUI-D-22 Off-white blocks inside white cards
- **Place:** widget backgrounds in table cells, filter rows, the wizard's page, group boxes, the toolbar's spacer. All themes.
- **Effect:** patches in every table with cell widgets, and a different-coloured strip between Export and the search field.
- M, medium, confidence medium (style forced offscreen). **Covered by:** none found.

### GUI-D-23 Sources & imports: jobs are cut and scroll sideways
- **Place:** `gui/views/sources_imports_view.py`. `sources__full`.
- **Effect:** 239 px hidden at 1600 px; plant names and messages cut without "…"; the plant filter shows "Pl…". The provider
  "Manual" reads "Not ready: implementation is not available" although it is always available in the list above.
- M, medium, confidence high. **Covered by:** none found.

### GUI-D-24 Toasts sit on an opaque block
- **Place:** `gui/widgets/toast_notification.py`. `shell_toasts__three`.
- **Effect:** a plain rectangle hides table rows beside the narrower toasts.
- S, low, confidence medium. **Covered by:** none found.

### GUI-D-25 Search page: no heading, doubled arrow, loose marks
- **Place:** `gui/views/plant_search_view.py`. `search__*`.
- **Effect:** the only page without a title; "Language: English ▾" next to a second arrow; the hybrid mark "[x]" stands far
  from the name; one direct match fills the page.
- S, low, confidence high. **Covered by:** none found.

### GUI-D-26 Step 5 of Add plant cannot be read at the wizard's own size
- **Place:** `gui/wizard/steps/step5_garden_details.py` (no scroll area; steps 2 and 3 have one),
  `gui/wizard/add_plant_wizard.py:157` (900×640). `wizard_add_plant__step5_garden`.
- **Effect:** Location, dates, status and notes lie over each other. Every user who adds a plant passes this step. Checked:
  the content needs 1033 px of height; still overlapping at 900×800, readable at 900×1000.
- **Change:** a scroll area, as in step 3.
- S, high, confidence high. **Covered by:** none found.

### GUI-D-27 Toolbar: icon of "Add plant" nearly invisible, search glass out of place
- **Place:** toolbar in `gui/main_window.py`. Every light picture; the glass in both themes.
- **Effect:** dark plus sign on dark green; the magnifier sits in the lower left corner of the search field.
- S, low, confidence medium. **Covered by:** none found.

### GUI-D-28 Plant counts differ from page to page without a word why
- **Place:** status bar and Plants 30; Locations 147; Garden plan header 137, its list 150 and 139; "6 areas" and "9 areas".
- **Effect:** some pages count records, others pieces or only planted ones; none says which.
- M, medium, confidence high for the numbers; that each is wrong was not checked. **Covered by:** none found.

## Pictures

"D-nn" stands for `GUI-D-nn`. "ok" means nothing odd was seen, not that the design was judged.

| File | Shows | Size | Odd (finding GUI-D-nn, or a note) |
|---|---|---|---|
| `admin_review__ai_extraction__light.png` | Admin review, AI extraction | 1600×1000 | ok |
| `admin_review__data_conflicts__dark.png` | Admin review, Data conflicts | 1600×1000 | D-03: buttons overlap; D-18 |
| `admin_review__data_conflicts__light.png` | Admin review, Data conflicts | 1600×1000 | D-03: buttons overlap; D-18 |
| `admin_review__empty__dark.png` | Admin review, empty library | 1600×1000 | D-20 |
| `admin_review__empty__light.png` | Admin review, empty library | 1600×1000 | D-20 |
| `admin_review__failed_jobs__dark.png` | Admin review, Failed jobs | 1600×1000 | no action to retry in the row |
| `admin_review__failed_jobs__light.png` | Admin review, Failed jobs | 1600×1000 | no action to retry in the row |
| `admin_review__low_confidence__dark.png` | Admin review, Low confidence | 1600×1000 | badge cut ('Low confider'); D-20 |
| `admin_review__low_confidence__light.png` | Admin review, Low confidence | 1600×1000 | badge cut ('Low confider'); D-20 |
| `admin_review__missing_data__light.png` | Admin review, Missing data | 1600×1000 | D-03: buttons overlap, names cut |
| `calendar__day_open__dark.png` | Calendar, day list of today | 1600×1000 | D-08: no task titles; popup away from its hidden day |
| `calendar__day_open__light.png` | Calendar, day list of today | 1600×1000 | D-08: no task titles; popup away from its hidden day |
| `calendar__empty__dark.png` | Calendar, empty library | 1600×1000 | D-20; the full month fits here |
| `calendar__empty__light.png` | Calendar, empty library | 1600×1000 | D-20; the full month fits here |
| `calendar__month__dark.png` | Calendar, December | 1600×1000 | D-07: today not visible, three weeks shown; at 1280 one week. The 'overdue Chives' chip comes from the fixture |
| `calendar__month__dark__1280.png` | Calendar, December | 1280×800 | D-07: only one week of the month visible |
| `calendar__month__light.png` | Calendar, December | 1600×1000 | D-07: today not visible, three weeks shown; at 1280 one week. The 'overdue Chives' chip comes from the fixture |
| `calendar__month__light__1280.png` | Calendar, December | 1280×800 | D-07: only one week of the month visible |
| `calendar__task_open__dark.png` | Calendar, one task's popup | 1600×1000 | D-08 |
| `calendar__task_open__light.png` | Calendar, one task's popup | 1600×1000 | D-08 |
| `dashboard__empty__dark.png` | Dashboard, empty library | 1600×1000 | D-20 (subtitle wraps) |
| `dashboard__empty__light.png` | Dashboard, empty library | 1600×1000 | D-20 (subtitle wraps) |
| `dashboard__full__dark.png` | Dashboard with care tasks, data quality, recently added | 1600×1000 | D-19, D-20, D-22: raw blue link, 'Added' always '—', scientific name cut, grey cell blocks, subtitle wraps |
| `dashboard__full__dark__1280.png` | Dashboard with care tasks, data quality, recently added | 1280×800 | D-19, D-20, D-22: raw blue link, 'Added' always '—', scientific name cut, grey cell blocks, subtitle wraps |
| `dashboard__full__light.png` | Dashboard with care tasks, data quality, recently added | 1600×1000 | D-19, D-20, D-22: raw blue link, 'Added' always '—', scientific name cut, grey cell blocks, subtitle wraps |
| `dashboard__full__light__1280.png` | Dashboard with care tasks, data quality, recently added | 1280×800 | D-19, D-20, D-22: raw blue link, 'Added' always '—', scientific name cut, grey cell blocks, subtitle wraps |
| `dashboard__full_scrolled__light.png` | Dashboard scrolled to the end (near-duplicate, shows the whole Recently added table) | 1600×1000 | D-19, D-20 |
| `dialog_about__full__dark.png` | About — window title: About PlantLibrary | 500×294 | ok; long paths break after 'G:' |
| `dialog_about__full__light.png` | About — window title: About PlantLibrary | 500×294 | ok; long paths break after 'G:' |
| `dialog_add_task__empty_form__dark.png` | Add task — window title: Add task | 448×380 | ok; year of the date touches the arrow |
| `dialog_add_task__empty_form__light.png` | Add task — window title: Add task | 448×380 | ok; year of the date touches the arrow |
| `dialog_area_edit__full__light.png` | Edit area of the plan — window title: Edit location | 460×414 | D-11: help text runs into the Kind box; D-04 |
| `dialog_backup__ready__light.png` | Create backup — window title: Create backup | 560×260 | D-04 |
| `dialog_confirm_delete__location__light.png` | Confirm deleting a location — window title: Delete South border? | 459×200 | D-04; 'holds 1 sub-locations' |
| `dialog_confirm_delete__plant__dark.png` | Confirm deleting a garden plant — window title: Delete Lavender? | 451×181 | D-04: delete button is not red |
| `dialog_confirm_delete__plant__light.png` | Confirm deleting a garden plant — window title: Delete Lavender? | 451×181 | D-04: delete button is not red |
| `dialog_data_conflict__full__dark.png` | Data conflict of one field — window title: Resolve data conflict — Sun requirement | 560×460 | D-04, D-17, D-18 |
| `dialog_data_conflict__full__light.png` | Data conflict of one field — window title: Resolve data conflict — Sun requirement | 560×460 | D-04, D-17, D-18 |
| `dialog_edit_plant__full__dark.png` | Edit garden plant — window title: Edit garden instance[*] | 680×560 | D-04 |
| `dialog_edit_plant__full__light.png` | Edit garden plant — window title: Edit garden instance[*] | 680×560 | D-04 |
| `dialog_edit_profile__full__dark.png` | Edit profile — window title: Edit plant profile[*] | 720×560 | D-04 |
| `dialog_edit_profile__full__light.png` | Edit profile — window title: Edit plant profile[*] | 720×560 | D-04 |
| `dialog_export_scope__json__light.png` | JSON export, choice of scope — window title: JSON export | 364×201 | ok |
| `dialog_field_review__full__dark.png` | Low-confidence fields of Fig — window title: Review low-confidence fields for Fig | 720×420 | field name cut 'Water …' beside free space |
| `dialog_field_review__full__light.png` | Low-confidence fields of Fig — window title: Review low-confidence fields for Fig | 720×420 | field name cut 'Water …' beside free space |
| `dialog_first_sync__offline__light.png` | First-sync assistant, offline — window title: First sync assistant | 560×320 | D-11: both notices cut; D-18 ('9 garden location, 1 garden plan') |
| `dialog_image_attribution__full__light.png` | Attribution of an own photo — window title: Image attribution | 600×216 | D-13: 'Restricted' unreadable, and wrong in sense for an own photo |
| `dialog_image_viewer__full__dark.png` | Image viewer — window title: Image viewer | 960×720 | Previous and Next look active with one image |
| `dialog_image_viewer__full__light.png` | Image viewer — window title: Image viewer | 960×720 | Previous and Next look active with one image |
| `dialog_location_add__empty_form__light.png` | Add location — window title: Add location | 504×333 | D-04 |
| `dialog_location_add__missing_name_error__dark.png` | Add location, name missing — window title: Add location | 504×356 | D-04 |
| `dialog_location_add__missing_name_error__light.png` | Add location, name missing — window title: Add location | 504×356 | D-04 |
| `dialog_location_edit__full__light.png` | Edit location — window title: Edit location | 504×333 | D-04 |
| `dialog_plan_label__empty_form__light.png` | Text label for the plan — window title: Add a label | 207×153 | D-04 |
| `dialog_plan_settings__full__dark.png` | Plan settings — window title: Plan settings | 345×542 | narrow dialog that scrolls; D-04, D-17 |
| `dialog_plan_settings__full__light.png` | Plan settings — window title: Plan settings | 345×542 | narrow dialog that scrolls; D-04, D-17 |
| `dialog_plan_setup__empty__dark.png` | Set up the garden plan — window title: Set up garden plan | 345×542 | narrow dialog that scrolls; D-04 |
| `dialog_plan_setup__empty__light.png` | Set up the garden plan — window title: Set up garden plan | 345×542 | narrow dialog that scrolls; D-04 |
| `dialog_provider_setup__first_launch__dark.png` | Provider setup, empty library — window title: Provider setup | 980×620 | D-04, D-16 |
| `dialog_provider_setup__first_launch__light.png` | Provider setup, empty library — window title: Provider setup | 980×620 | D-04, D-16 |
| `dialog_provider_setup__full__dark.png` | Provider setup — window title: Provider setup | 980×620 | D-04, D-16 ('Save  close') |
| `dialog_provider_setup__full__light.png` | Provider setup — window title: Provider setup | 980×620 | D-04, D-16 ('Save  close') |
| `dialog_quick_switcher__open__dark.png` | Quick switcher over the Dashboard — window title: Plant Library | 1600×1000 | last visible row cut at the list edge |
| `dialog_quick_switcher__open__light.png` | Quick switcher over the Dashboard — window title: Plant Library | 1600×1000 | last visible row cut at the list edge |
| `dialog_reenrich__offline__light.png` | Re-enrich, choice of providers, offline — window title: Re-enrich Lavender | 400×402 | D-04 |
| `dialog_restore__ready__light.png` | Restore backup — window title: Restore backup | 560×280 | D-11: warning cut in half; D-04 |
| `dialog_sync_conflict__review__dark.png` | One sync conflict, this device and server — window title: Resolve sync conflict — Lavender | 640×520 | D-04, D-17; status in lower case |
| `dialog_sync_conflict__review__light.png` | One sync conflict, this device and server — window title: Resolve sync conflict — Lavender | 640×520 | D-04, D-17; status in lower case |
| `dialog_sync_conflicts__list__light.png` | List of sync conflicts — window title: Sync conflicts | 720×480 | D-03: buttons overlap |
| `dialog_tags__full__dark.png` | Tags — window title: Manage tags[*] | 680×420 | D-12: whole rows in the tag colour, dark on mid-green |
| `dialog_tags__full__light.png` | Tags — window title: Manage tags[*] | 680×420 | D-12: whole rows in the tag colour, dark on mid-green |
| `garden_plan__edit_area_selected__dark.png` | Garden plan, editing, area in the inspector | 1600×1000 | D-09, D-10; panel text touches the edge |
| `garden_plan__edit_area_selected__dark__1280.png` | Garden plan, editing, area in the inspector | 1280×800 | D-09, D-10; panel text touches the edge |
| `garden_plan__edit_area_selected__light.png` | Garden plan, editing, area in the inspector | 1600×1000 | D-09, D-10; panel text touches the edge |
| `garden_plan__edit_area_selected__light__1280.png` | Garden plan, editing, area in the inspector | 1280×800 | D-09, D-10; panel text touches the edge |
| `garden_plan__edit_draw_tool__light.png` | Garden plan, editing, Surface tool | 1600×1000 | tool rail widens and pushes the canvas aside |
| `garden_plan__edit_elements_tab__light.png` | Garden plan, editing, Elements list | 1600×1000 | D-09: names cut |
| `garden_plan__edit_library_open__dark.png` | Garden plan, editing, Library | 1600×1000 | D-09, D-10: 'Plant' column 'Pl', tile text cut |
| `garden_plan__edit_library_open__light.png` | Garden plan, editing, Library | 1600×1000 | D-09, D-10: 'Plant' column 'Pl', tile text cut |
| `garden_plan__edit_plant_selected__dark.png` | Garden plan, editing, plant in the inspector | 1600×1000 | D-09, D-10 |
| `garden_plan__edit_plant_selected__light.png` | Garden plan, editing, plant in the inspector | 1600×1000 | D-09, D-10 |
| `garden_plan__empty__dark.png` | Garden plan, none yet | 1600×1000 | ok |
| `garden_plan__empty__light.png` | Garden plan, none yet | 1600×1000 | ok |
| `garden_plan__view__dark.png` | Garden plan, reading | 1600×1000 | D-09, D-10 |
| `garden_plan__view__dark__1280.png` | Garden plan, reading | 1280×800 | D-09, D-10 |
| `garden_plan__view__light.png` | Garden plan, reading | 1600×1000 | D-09, D-10 |
| `garden_plan__view__light__1280.png` | Garden plan, reading | 1280×800 | D-09, D-10 |
| `garden_plan__view_area_selected__light.png` | Garden plan, area selected | 1600×1000 | D-09, D-10; lines cut in the side panel |
| `garden_plan__view_hover_card__dark.png` | Garden plan, hover card | 1600×1000 | D-09, D-10 |
| `garden_plan__view_hover_card__light.png` | Garden plan, hover card | 1600×1000 | D-09, D-10 |
| `garden_plan__view_plant_selected__dark.png` | Garden plan, plant selected | 1600×1000 | D-09, D-10 |
| `garden_plan__view_plant_selected__light.png` | Garden plan, plant selected | 1600×1000 | D-09, D-10 |
| `locations__empty__dark.png` | Locations, empty library | 1600×1000 | D-20 |
| `locations__empty__light.png` | Locations, empty library | 1600×1000 | D-20 |
| `locations__full__dark.png` | Locations, nothing selected | 1600×1000 | D-20 |
| `locations__full__light.png` | Locations, nothing selected | 1600×1000 | D-20 |
| `locations__selected__dark.png` | Locations, South border selected | 1600×1000 | D-21: open buttons empty, list three rows high |
| `locations__selected__light.png` | Locations, South border selected | 1600×1000 | D-21: open buttons empty, list three rows high |
| `plant_detail_care__full__dark.png` | Plant detail, Care profile | 1600×1000 | D-16, D-18 ('sandy, well_drained'); at 1280: D-06 |
| `plant_detail_care__full__dark__1280.png` | Plant detail, Care profile | 1280×800 | D-16, D-18 ('sandy, well_drained'); at 1280: D-06 |
| `plant_detail_care__full__light.png` | Plant detail, Care profile | 1600×1000 | D-16, D-18 ('sandy, well_drained'); at 1280: D-06 |
| `plant_detail_care__full__light__1280.png` | Plant detail, Care profile | 1280×800 | D-16, D-18 ('sandy, well_drained'); at 1280: D-06 |
| `plant_detail_care__pests__dark.png` | Plant detail, Care, pests and diseases | 1600×1000 | D-16; first list row cut in half |
| `plant_detail_care__pests__light.png` | Plant detail, Care, pests and diseases | 1600×1000 | D-16; first list row cut in half |
| `plant_detail_care__sparse__dark.png` | Plant detail, Care, no care profile | 1600×1000 | D-16 |
| `plant_detail_care__sparse__light.png` | Plant detail, Care, no care profile | 1600×1000 | D-16 |
| `plant_detail_data__full__dark.png` | Plant detail, Data, source records, conflicts, provenance | 1600×1000 | D-18 (raw values); second conflict row cut |
| `plant_detail_data__full__light.png` | Plant detail, Data, source records, conflicts, provenance | 1600×1000 | D-18 (raw values); second conflict row cut |
| `plant_detail_garden__full__dark.png` | Plant detail, Garden, top | 1600×1000 | D-16 |
| `plant_detail_garden__full__light.png` | Plant detail, Garden, top | 1600×1000 | D-16 |
| `plant_detail_garden__full_scrolled__dark.png` | Plant detail, Garden, scrolled to events and notes | 1600×1000 | notes are one line each, 1830 px hidden sideways |
| `plant_detail_garden__full_scrolled__light.png` | Plant detail, Garden, scrolled to events and notes | 1600×1000 | notes are one line each, 1830 px hidden sideways |
| `plant_detail_garden__long_notes__light.png` | Plant detail, Garden, long personal note | 1600×1000 | notes on one line |
| `plant_detail_media__full__dark.png` | Plant detail, Media, garden plant with one own photo | 1600×1000 | D-05: the profile's four local photos are missing |
| `plant_detail_media__full__light.png` | Plant detail, Media, garden plant with one own photo | 1600×1000 | D-05: the profile's four local photos are missing |
| `plant_detail_media__profile_images__dark.png` | Plant detail, Media, profile with four local photos and one broken remote record | 1600×1000 | D-05: 'No images saved' under the photo itself |
| `plant_detail_media__profile_images__light.png` | Plant detail, Media, profile with four local photos and one broken remote record | 1600×1000 | D-05: 'No images saved' under the photo itself |
| `plant_detail_media__sparse__light.png` | Plant detail, Media, no image | 1600×1000 | ok |
| `plant_detail_overview__full__dark.png` | Plant detail, Overview, full data | 1600×1000 | D-01: content crushed; D-16 |
| `plant_detail_overview__full__light.png` | Plant detail, Overview, full data | 1600×1000 | D-01: content crushed; D-16 |
| `plant_detail_overview__long_name__dark.png` | Plant detail, Overview, long name and long summary | 1600×1000 | D-01: worst case, facts cut in half |
| `plant_detail_overview__long_name__light.png` | Plant detail, Overview, long name and long summary | 1600×1000 | D-01: worst case, facts cut in half |
| `plant_detail_overview__no_instance__light.png` | Plant detail, Overview, profile without a garden plant | 1600×1000 | D-01; 'Edit/Delete garden instance' still shown |
| `plant_detail_overview__sparse__dark.png` | Plant detail, Overview, plant with almost no data | 1600×1000 | D-01; hero placeholder is an empty square |
| `plant_detail_overview__sparse__light.png` | Plant detail, Overview, plant with almost no data | 1600×1000 | D-01; hero placeholder is an empty square |
| `plant_detail_quality__full__dark.png` | Plant detail, Quality | 1600×1000 | D-18; 'Images: 0%' with five images |
| `plant_detail_quality__full__light.png` | Plant detail, Quality | 1600×1000 | D-18; 'Images: 0%' with five images |
| `plant_detail_quality__sparse__light.png` | Plant detail, Quality, 14 fields missing | 1600×1000 | D-02: unreadable heap of labels |
| `plants_list__empty__dark.png` | Plants, empty library | 1600×1000 | filter panel open although there is nothing to filter |
| `plants_list__empty__light.png` | Plants, empty library | 1600×1000 | filter panel open although there is nothing to filter |
| `plants_list__filter_no_match__dark.png` | Plants, two filters, no match | 1600×1000 | ok |
| `plants_list__filter_no_match__light.png` | Plants, two filters, no match | 1600×1000 | ok |
| `plants_list__filters_closed__dark__1280.png` | Plants, filter panel closed | 1280×800 | at 1280 a needless scrollbar (1 px hidden) |
| `plants_list__filters_closed__light.png` | Plants, filter panel closed | 1600×1000 | at 1280 a needless scrollbar (1 px hidden) |
| `plants_list__filters_closed__light__1280.png` | Plants, filter panel closed | 1280×800 | at 1280 a needless scrollbar (1 px hidden) |
| `plants_list__full__dark.png` | Plants, list, filter panel open (its default) | 1600×1000 | D-15: Action column hidden, 'Planted' cut, sideways scroll |
| `plants_list__full__dark__1280.png` | Plants, list, filter panel open (its default) | 1280×800 | D-15: Action column hidden, 'Planted' cut, sideways scroll |
| `plants_list__full__light.png` | Plants, list, filter panel open (its default) | 1600×1000 | D-15: Action column hidden, 'Planted' cut, sideways scroll |
| `plants_list__full__light__1280.png` | Plants, list, filter panel open (its default) | 1280×800 | D-15: Action column hidden, 'Planted' cut, sideways scroll |
| `plants_list__grid__dark.png` | Plants, photo grid | 1600×1000 | D-14: long names run over the photo |
| `plants_list__grid__light.png` | Plants, photo grid | 1600×1000 | D-14: long names run over the photo |
| `plants_list__grid_profiles__light.png` | Plant profiles, photo grid | 1600×1000 | D-14 |
| `plants_list__profiles__light.png` | Plant profiles, list | 1600×1000 | ok |
| `plants_list__row_menu__dark.png` | Plants, context menu of a row | 1600×1000 | ok |
| `plants_list__row_menu__light.png` | Plants, context menu of a row | 1600×1000 | ok |
| `plants_list__row_selected__dark.png` | Plants, one row selected | 1600×1000 | D-15; accent bar repeats inside the row |
| `plants_list__row_selected__light.png` | Plants, one row selected | 1600×1000 | D-15; accent bar repeats inside the row |
| `plants_list__search_match__light.png` | Plants, library search 'rose' | 1600×1000 | ok |
| `plants_list__search_no_match__light.png` | Plants, library search without a match | 1600×1000 | ok |
| `search__direct_match_injected__light.png` | Search, one direct match (answer handed to the view's handler) | 1600×1000 | D-25: card fills the page |
| `search__empty_first_run__dark.png` | Search, empty library | 1600×1000 | D-25 |
| `search__empty_first_run__light.png` | Search, empty library | 1600×1000 | D-25 |
| `search__matches_injected__dark.png` | Search, three matches (answer handed to the view's handler) | 1600×1000 | D-25: hybrid mark '[x]' stands alone |
| `search__matches_injected__light.png` | Search, three matches (answer handed to the view's handler) | 1600×1000 | D-25: hybrid mark '[x]' stands alone |
| `search__no_results__light.png` | Search, no results (view's own handler called) | 1600×1000 | D-25 |
| `search__offline_notice__dark.png` | Search, offline | 1600×1000 | D-25 |
| `search__offline_notice__light.png` | Search, offline | 1600×1000 | D-25 |
| `search__pre_search__light.png` | Search (botanical databases) before a search | 1600×1000 | D-25 |
| `search__provider_error__dark.png` | Search, provider error (view's own handler called) | 1600×1000 | D-25; page empty below the bar |
| `search__provider_error__light.png` | Search, provider error (view's own handler called) | 1600×1000 | D-25; page empty below the bar |
| `settings_account_sync__full__dark.png` | Settings, Account & sync, signed out, offline, two conflicts | 1600×1000 | 'Last sync: — — Idle'; Connect as wide as the page |
| `settings_account_sync__full__light.png` | Settings, Account & sync, signed out, offline, two conflicts | 1600×1000 | 'Last sync: — — Idle'; Connect as wide as the page |
| `settings_appearance__full__dark.png` | Settings, Appearance | 1600×1000 | D-20 |
| `settings_appearance__full__light.png` | Settings, Appearance | 1600×1000 | D-20 |
| `settings_data_sources__full__dark.png` | Settings, Data sources | 1600×1000 | D-20; provider rows do not line up in columns |
| `settings_data_sources__full__light.png` | Settings, Data sources | 1600×1000 | D-20; provider rows do not line up in columns |
| `settings_general__full__light.png` | Settings, General | 1600×1000 | D-20 |
| `settings_storage_data_management__full__dark.png` | Settings, Storage & data management | 1600×1000 | D-20; section name cut in the list |
| `settings_storage_data_management__full__light.png` | Settings, Storage & data management | 1600×1000 | D-20; section name cut in the list |
| `settings_tasks_reminders__full__light.png` | Settings, Tasks & reminders | 1600×1000 | D-20 |
| `shell_menu_edit__no_plant_selected__light.png` | Edit menu, nothing selected | 1600×1000 | ok |
| `shell_menu_file__open__dark.png` | File menu open over the Dashboard | 1600×1000 | ok; PDF export disabled with its reason |
| `shell_menu_file__open__light.png` | File menu open over the Dashboard | 1600×1000 | ok; PDF export disabled with its reason |
| `shell_toasts__three__dark.png` | Success, error and info toast with Undo over the plant list | 1600×1000 | D-24: opaque block behind the stack, unequal widths |
| `shell_toasts__three__light.png` | Success, error and info toast with Undo over the plant list | 1600×1000 | D-24: opaque block behind the stack, unequal widths |
| `sources__empty__dark.png` | Sources & imports, no job | 1600×1000 | D-23: 'Manual' reads Not ready |
| `sources__empty__light.png` | Sources & imports, no job | 1600×1000 | D-23: 'Manual' reads Not ready |
| `sources__full__dark.png` | Sources & imports with six jobs | 1600×1000 | D-23: jobs cut and scroll sideways |
| `sources__full__dark__1280.png` | Sources & imports with six jobs | 1280×800 | D-23: jobs cut and scroll sideways |
| `sources__full__light.png` | Sources & imports with six jobs | 1600×1000 | D-23: jobs cut and scroll sideways |
| `sources__full__light__1280.png` | Sources & imports with six jobs | 1280×800 | D-23: jobs cut and scroll sideways |
| `statistics__empty__dark.png` | Statistics, empty library | 1600×1000 | D-20 |
| `statistics__empty__light.png` | Statistics, empty library | 1600×1000 | D-20 |
| `statistics__full__dark.png` | Statistics, top | 1600×1000 | D-20; each chart repeats its numbers as a text line; bar start shifts with a long label |
| `statistics__full__light.png` | Statistics, top | 1600×1000 | D-20; each chart repeats its numbers as a text line; bar start shifts with a long label |
| `statistics__full_scrolled__light.png` | Statistics, end | 1600×1000 | D-20 |
| `wizard_add_plant__step1_empty__light.png` | Add plant 1, empty — window title: Add plant | 900×640 | ok |
| `wizard_add_plant__step1_missing_name_error__dark.png` | Add plant 1, name missing — window title: Add plant | 900×640 | ok |
| `wizard_add_plant__step1_missing_name_error__light.png` | Add plant 1, name missing — window title: Add plant | 900×640 | ok |
| `wizard_add_plant__step1_name__light.png` | Add plant 1, name entered — window title: Add plant | 900×640 | ok |
| `wizard_add_plant__step2_matches_injected__dark.png` | Add plant 2, three matches (handed to the wizard's handler) — window title: Add plant | 900×640 | D-17, D-18 ('Wfo', 'Gbif') |
| `wizard_add_plant__step2_matches_injected__light.png` | Add plant 2, three matches (handed to the wizard's handler) — window title: Add plant | 900×640 | D-17, D-18 ('Wfo', 'Gbif') |
| `wizard_add_plant__step2_offline_search__light.png` | Add plant 2, search without a connection — window title: Add plant | 900×640 | 'Searching for …' stays after the search ended; no word about being offline |
| `wizard_add_plant__step3_manual_profile__dark.png` | Add plant 3, profile by hand — window title: Add plant | 900×640 | hints wrap into three short lines |
| `wizard_add_plant__step3_manual_profile__light.png` | Add plant 3, profile by hand — window title: Add plant | 900×640 | hints wrap into three short lines |
| `wizard_add_plant__step4_images__light.png` | Add plant 4, images — window title: Add plant | 900×640 | preview hint overlaps the preview frame |
| `wizard_add_plant__step5_garden__light.png` | Add plant 5, garden details — window title: Add plant | 900×640 | D-26: fields overlap and cannot be read |
| `wizard_add_plant__step6_confirm__dark.png` | Add plant 6, confirm — window title: Add plant | 900×640 | D-18 (date as 2026-12-24) |
| `wizard_add_plant__step6_confirm__light.png` | Add plant 6, confirm — window title: Add plant | 900×640 | D-18 (date as 2026-12-24) |
