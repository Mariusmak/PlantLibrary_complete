# 05 — PyApp GUI code (without the garden planner), audit of 2026-12-24

## Read

PyApp commit `fea9084`; line numbers are the working tree's. Paths are under `PlantLibrary_PyApp/app/gui/` unless they start with `app/`.

- **Whole:** `main_window.py`, `app_state.py`, all `workers/*.py`, `views/plant_detail_view.py`, `views/dashboard_view.py`,
  `views/locations_view.py`, `views/plant_search_view.py`, `views/settings_view.py` (from 90), `views/sources_imports_view.py`,
  `views/admin_review_view.py`, `views/statistics_view.py`, `wizard/add_plant_wizard.py`, wizard steps 4 and 5,
  `models/plant_list_table_model.py`, the dialogs `edit_profile`, `edit_instance`, `conflict`, `location`, `provider_setup`, `tag`,
  `sync_conflict`, `sync_conflict_list`, `backup_restore`, `image_attribution`, the widgets `dialog_scaffold`, `skeleton_widget`,
  `filter_chip_bar`, `location_tree`, `formatters`, `image_gallery`, `image_lightbox`, `toast_notification`, `provider_health_panel`,
  `task_list_widget`.
- **In part:** `views/plant_list_view.py` (from 440; of 1-440 nothing), `views/calendar_view.py` (all but about 680-712), wizard steps 1, 2, 3
  and 6 and `first_sync_assistant_dialog.py` (logic, not every layout line), `widgets/filter_panel.py` (from 150),
  `widgets/disambiguation_widget.py` (method list only), `app/main.py`, `app/db/session.py`, `app/services/image_service.py`, `app/services/task_service.py`.
- **Not read:** `dialogs/source_detail_dialog.py`, `field_provenance_detail_dialog.py`, `provider_result_detail_dialog.py`, `theme_utils.py`,
  `navigation.py`, `actions.py`, `devtools/`, `widgets/media.py`, `table.py`, `state_helpers.py`, `profile_field_row.py`, `chart_list.py`,
  `calendar_grid.py`, `region_error_announcer.py`, `dialog_recovery.py` and the small badge and form widgets; both `.qss` files.
- **Run:** six small scripts (real `MainWindow` or real wizard, real services, a new temporary library each, Qt offscreen, `--offline`), in
  `PlantLibrary/.tmp/audit-2026-12-24/pyapp-gui/` (`s1_wrong` … `s6_prof`). No test, no suite, no gate. Times were taken while another
  session used the machine: read them as sizes, not as benchmarks.

## Findings

### PG-01 "Open plant" on the Locations page opens a different plant
- place: `views/locations_view.py:276` `self.plant_activated.emit(instance.profile_id, instance.instance_id)`, connected at `main_window.py:570` to `_on_plant_activated(self, instance_id, profile_id)` (`:1059`)
- effect: the two ids are swapped. As soon as profile and instance ids differ, another plant's page opens (seen: "Plant-of-08" opened "P03"). The page and the selection then hold a mixed pair, so a note, event, task or edit made there goes to another record.
- change: one order for every `plant_activated` signal (better: one small `PlantRef(profile_id, instance_id)` object). A test on the real `MainWindow` with ids that differ.
- size: S      priority: P0      confidence: high (confirmed by running)
- covered by: nothing found

### PG-02 "Open plant →" in the Calendar opens a different plant
- place: `views/calendar_view.py:1297` `lambda instance_id: self.plant_activated.emit(0, instance_id)`, connected at `main_window.py:542` to the same slot
- effect: the instance id is taken as the profile id (seen: a task of instance 2, profile 7, opened profile 2). Same consequences as PG-01.
- change: emit the instance and let the shell look the profile up; `_show_plant_detail` (`main_window.py:1124`) needs that lookup, it returns without a profile id.
- size: S      priority: P0      confidence: high (confirmed by running)
- covered by: nothing found

### PG-03 Opening a species selects an unrelated garden plant; Edit and Delete in the toolbar then act on it
- place: `views/plant_list_view.py:1510` `def _on_app_selection_changed(self, entity_id: int, _entity_type: str)` (the type is ignored), `:1862` `_select_table_row_for_entity`, `:1528` `_on_table_selection_changed` writes the found row back to `AppState`
- effect: profile 2 opened from Search selects the row whose **instance** id is 2. Seen: the page showed "P02", the selection was instance 2 of profile 7, and the toolbar's Edit opened "Plant-of-07". Delete and Refresh read the same selection (`main_window.py:1220`, by reading). The grid's `set_selected_entity` and `_restore_selection` (`:1875`) have the same fault.
- change: compare (type, id) everywhere; never write back to `AppState` while the program sets the selection.
- size: S      priority: P0      confidence: high (confirmed by running; Delete by reading)
- covered by: nothing found

### PG-04 Editing a garden plant writes old values over newer ones and sends them to the Server
- place: `dialogs/edit_instance_dialog.py:320` `self._instance_repo.update_instance(self._instance_detail.instance_id, **values)` (all 12 fields); `views/plant_detail_view.py:494` opens the dialog on the copy the page loaded; `main_window.py:1741` `_on_sync_finished` does not reload the open page
- effect: phone sets quantity 7, a bed and a note; the desktop pulls; the user renames the plant on the page that is still open: quantity is 1 again, bed and note are gone, and the next push carries that. If the plant was deleted meanwhile, `update_instance` returns `None` and the app still says "Garden instance updated.".
- change: read the record again when the dialog opens; write only the fields the user changed (as `EditProfileDialog._save` does, `edit_profile_dialog.py:326`); treat `None` as an error. `LocationDialog._save` (`location_dialog.py:284-286`) needs the same.
- size: S      priority: P0      confidence: high (confirmed by running; the location half by reading)
- covered by: nothing found (F-GP3-1 is the same class of fault, for Settings and the planner)

### PG-05 "Create manually" after a search saves the new plant with the other species' data
- place: `wizard/add_plant_wizard.py` `_go_manual_from_step_one_now` clears matches and images but not `profile_data`; `_prepare_manual_profile_defaults` starts with `if not self.wizard_state.profile_data:`
- effect: search "Acer palmatum", go back to step 1, type "My own tomato", choose Create manually: step 3 shows Acer palmatum, and the plant is saved as "Acer palmatum", family Sapindaceae. The typed name is lost.
- change: clear `profile_data` and `dirty_fields` when the name changed or the last values came from a provider; the search path already does.
- size: S      priority: P0      confidence: high (confirmed by running)
- covered by: nothing found (`PY-DM-ADD-02` built the other manual path, from step 2, which is right)

### PG-06 Add wizard: garden details are lost when the user goes back
- place: `wizard/add_plant_wizard.py` `_back_from_garden_details` and `_handle_step_indicator_click` leave step 5 without `store_state`; coming back runs `load_state`
- effect: nickname, notes, quantity, dates, price and location typed in step 5 are empty after Back + Next. No warning.
- change: one place that stores the current step before **every** change of step (a form that is not valid may be stored as it is; check only on Next).
- size: S      priority: P1      confidence: high (confirmed by running)
- covered by: nothing found

### PG-07 Add wizard: the user's own photos and ticks vanish from the image step
- place: `wizard/steps/step4_choose_images.py` `load_state` clears both lists and fills them from the state; `wizard/add_plant_wizard.py` `_handle_image_candidates_ready` and `_handle_retry_image_candidates` call it while the step is open; Back does not store
- effect: a photo added while the search still runs disappears when the results arrive; ticks return to "first picture only". The page itself promises "Your current selections and local images will be preserved."
- change: store the step before each `load_state`, or add new candidates to the list instead of rebuilding it. Same fix as PG-06.
- size: S      priority: P1      confidence: high (confirmed by running)
- covered by: nothing found; stands between a user and their photo beside U-PY-01

### PG-08 Add wizard: typed plant facts are replaced by provider values and still marked "confirmed by you"
- place: `wizard/add_plant_wizard.py` `_apply_selected_match_and_begin_enrichment` → `_load_profile_data_from_repository` replaces `profile_data` as a whole; `_handle_partial_profile_result` → `ReviewProfileStep.load_state` rewrites the fields while the user types
- effect: (a) type a name and summary in step 3, Back, "Use this match": both are gone, but `dirty_fields` still names them, so the provider's value is saved as the user's. (b) "Dog " + a result + "rose" becomes "Dogrose"; the cursor in the description jumps to the start. (c) By reading only: `_handle_partial_profile_result` does not check which job sent the result, so a late result of a cancelled search can still be merged into the next plant; the late `finished` of an old worker also clears the reference to the new one, which can then not be cancelled.
- change: merge, never replace, fields in `dirty_fields`; in `load_state` skip dirty fields and the focused field. Ignore signals of any worker that is not the current one.
- size: S      priority: P1      confidence: high ((a) and (b) confirmed by running, (c) by reading)
- covered by: nothing found

### PG-09 Start-up and every plant page get slower with each plant: seconds with a normal library
- place: `views/statistics_view.py:111` `set_profiles` and `views/calendar_view.py:855` build one row of widgets (`widgets/bloom_strip.py`) per flowering plant, up to 1,000, also while hidden; `main_window.py:343` `_apply_theme` then styles every one of them
- effect: measured with 600 plants with bloom months: `MainWindow()` 17 s (11 s of it in `_apply_theme`), with 60 plants 4.8 s. A plant page takes 2.3 to 2.9 s to open, because each opening refreshes all ten views (PG-10); of that, Statistics takes 1.8 s and Calendar 0.5 s. All on the GUI thread: the window freezes. Changing the theme runs the same `_apply_theme`.
- change: (1) build Statistics and Calendar rows only when shown; (2) draw all bloom rows in one painted widget or a table with a delegate; (3) apply the theme before the views are built, not after.
- size: M      priority: P1      confidence: high (confirmed by running)
- covered by: nothing found (U-PY-30 is about the same section's missing text: do both together)

### PG-10 No common refresh: a change reaches some views, never the open plant page, and sometimes all ten for nothing
- place: `views/plant_detail_view.py:1610` `self.detail_changed.emit(` at the end of **every** `_reload`, → `main_window.py:1843` → `_refresh_all_views` (`:1799`); `:1741` `_on_sync_finished`; `:1857` `_on_conflict_resolved`
- effect:
  - Opening a page (no change at all) refreshes all ten views.
  - After a sync the open plant page keeps old data (this makes PG-04 possible).
  - A task done, snoozed or added on the plant page, the Dashboard or the Calendar refreshes only that view; the others and "n tasks due" in the status line stay old.
  - A decision in Admin review reaches Dashboard, Statistics and the open page, not the plant list, Calendar or Sources.
  - A renamed or deleted location reaches the planner and Locations (`locations_changed`), not the plant list's column and filter, the page or the Dashboard. A filter on a deleted location stays set.
  - `_refresh_all_views` swallows every exception without a log line.
- change: one signal, see "Notes for the lead" 1.
- size: M      priority: P1      confidence: high (page opening confirmed by running, the rest by reading)
- covered by: F-GP3-1 for the Settings conflict path only

### PG-11 Closing the window waits for no worker (adds to U-PY-02)
- place: `main_window.py:416` `closeEvent`; `workers/worker_thread.py:58` `wait_for_running` exists, but only the tests call it; `views/settings_view.py:1005` uses a bare `QThread`, which `wait_for_running` does not know
- effect: U-PY-02. Beyond it: `_commit_pending_delete()` runs **before** the "Discard unsaved changes?" question, so a cancelled close has already taken the Undo away.
- change: see "Notes for the lead" 2 (the full list of workers and the order).
- size: M      priority: P1      confidence: high (by reading)
- covered by: U-PY-02

### PG-12 The plant list sorts only the first 100 rows
- place: `models/plant_list_table_model.py:99` `FETCH_CHUNK = 100`; `views/plant_list_view.py:1572` `_on_sort_changed` and `:1606` `_apply_sort_from_controls` sort the proxy only
- effect: 260 plants, sort by Planted, newest first: the top rows were 068, 008, 039; the newest is 259. More rows appear in between while scrolling. `PAGE_SIZE = 1000` (`:740`) also ends the list at 1,000 plants with the count "1000 plants" and no hint, and "All loaded rows" exports only those.
- change: on a sort change reload with `_query_sort_state()` (it exists), or give the model all rows; show "1,000 of n" when the page is full.
- size: S      priority: P1      confidence: high (sort confirmed by running; the 1,000 limit by reading)
- covered by: nothing found

### PG-13 The search box removes the space between two words
- place: `main_window.py:924` `self.app_state.set_search_text(self._search_input.text().strip())`, then `_on_search_committed` (`:926`) writes the stripped text back; same through `views/plant_list_view.py:1500`
- effect: "rosa " + a short pause + "canina" becomes "rosacanina" in both boxes: no hits. The list's box also starts a full query for every key.
- change: strip only for the query; never write back into the box that has the focus; the same short delay for both boxes.
- size: S      priority: P1      confidence: high (confirmed by running)
- covered by: nothing found (PY-10 is the search query itself)

### PG-14 Selecting several plants does not work reliably
- place: `views/plant_list_view.py:1528` → `AppState` → `:1862` `self._table.selectRow(proxy_index.row())`
- effect: click row 4, then Select all: one plant selected. After any refresh the selection is reduced to one row or none. Bulk export and bulk refresh then work on fewer plants than the user chose.
- change: same guard as PG-03; keep the set of selected ids over a reload.
- size: S      priority: P1      confidence: high (Select all confirmed by running)
- covered by: nothing found

### PG-15 "Sync complete." is shown when nothing was synced
- place: `main_window.py:1747` `if not (summary.get("conflicts", 0) > 0 and unresolved): self.show_toast("Sync complete.", level="success")`
- effect: a sync skipped because the app is offline and a sync with 4 changes the Server refused both show the green "Sync complete.".
- change: read `skipped`, `rejected` and `deferred` of the summary: "Sync skipped: offline", "4 changes were not accepted" with a way to Settings.
- size: S      priority: P1      confidence: high (confirmed by running with the two summaries)
- covered by: nothing found; `PY-V1-UX-01` (`PY1-B02`) adds the indicator, not this text

### PG-16 A page opened for a deleted plant shows the previous plant; half-typed text follows to the next plant
- place: `views/plant_detail_view.py:1515` `_reload` returns when the profile is not found and leaves the old content; `:380` `load_selection` does not clear `note_body_edit`, `event_title_edit`, `event_description_edit`, `event_date_edit`
- effect: with ids of the deleted plant, the page shows "Inst 2". A note begun for plant 1 stands in plant 2's box and is saved to plant 2 with one click.
- change: show a "This plant no longer exists" state; clear or keep per plant the unsent form text when the plant changes (ask when there is text).
- size: S      priority: P1      confidence: high (confirmed by running)
- covered by: nothing found

### PG-17 Provider setup turns providers back on that the user switched off, and Settings undoes the setup again
- place: `dialogs/provider_setup_dialog.py:283` `is_enabled=bool(row.is_enabled) or (row.source_code in _DEFAULT_ENABLED_CODES)`; `views/settings_view.py:822` `_persist_provider_changes` writes all rows from the list loaded at start; `_open_setup_wizard` (`:884`) reloads nothing
- effect: Wikidata off in Settings, open Provider setup, Save & close: Wikidata is on again. Then any "Save changes" in Settings writes its old list back: Wikidata off, and the provider just enabled in the setup is off too.
- change: use the defaults only on the first run; reload the Settings list after the dialog; save only rows that changed.
- size: S      priority: P1      confidence: high (confirmed by running)
- covered by: nothing found

### PG-18 Resolving a field conflict on the plant page starts a new download from all providers
- place: `views/plant_detail_view.py:2330` `self.refresh_requested.emit(self._current_profile_id or 0)` → `main_window.py:469` `_queue_refresh_for_profiles`
- effect: the user's decision triggers network calls, and with PY-17 can bring the old value back; the page is not reloaded, so the conflict stays on screen until the refresh ends.
- change: `self._reload()` and the common signal (PG-10).
- size: S      priority: P1      confidence: high (by reading)
- covered by: nothing found

### PG-19 CSV files from Excel fail
- place: `main_window.py:2142` `path.open("r", encoding="utf-8", newline="")`; `app/services/import_service.py:63` also `utf-8`; dialogs start in `PROJECT_ROOT` (`main_window.py:1540, 1594, 1610, 1628`)
- effect: "CSV UTF-8" gives the first column the name `\ufeffname`, so it is not recognised; plain "CSV" with an umlaut raises `UnicodeDecodeError` that nobody catches: nothing visible happens. The import runs on the GUI thread. In the packaged app the dialogs open in the program's own folder.
- change: `utf-8-sig`, then the Windows code page; a clear message; start in Documents; run in a worker (with PY-13's one transaction).
- size: S      priority: P1      confidence: high (reading the headers confirmed by running, the rest by reading)
- covered by: nothing found; next to PY-13

### PG-20 Pictures look blurred or cut, and the user's photo never belongs to one garden plant
- place: `views/plant_list_view.py:539` `size=150` scaled up to about 250 x 148; `views/plant_detail_view.py:2345` `_set_preview_pixmap` draws at (0, 0), so the crop keeps the top left, not the centre; no `devicePixelRatio` in list, grid or header; `:2492` `_add_local_photo` always calls `add_profile_photo`; `app/services/image_service.py:118` `add_user_photo` (one garden plant) has no caller
- effect: grid cards and, on a screen with 150 %, all small pictures are soft; tall photos lose the plant at the bottom in the header. A photo of "my rose by the gate" becomes the picture of every rose of that species. In the wizard the provider's picture is always the preview, also when the user adds a photo. "Set as preview" on a picture of a garden plant does nothing and says nothing.
- change: request pictures at the drawn size x pixel ratio; centre the crop; offer "this plant / the species" when adding; a user's first photo becomes the preview. Order with U-PY-01 and PY-22: see "Notes for the lead" 3.
- size: M      priority: P1      confidence: high (by reading)
- covered by: U-PY-01 for the hidden photo only

### PG-21 The wizard's image step downloads every original in full, twice, on the GUI thread's memory
- place: `wizard/steps/step4_choose_images.py` `_request_candidate_thumbnail` and `_request_candidate_preview` both fetch `candidate.remote_url`; two unlimited dicts keep the full pictures; `ImageCandidate` (`app/dto/providers.py:166`) has no thumbnail address
- effect: 20 originals of 12 megapixels are about 1 GB in memory and each is decoded on the GUI thread; the chosen ones are downloaded a third time on Save. The requests carry no app name (Wikimedia asks for one) and go past the provider layer's rate limits.
- change: add `thumbnail_url` to `ImageCandidate` (Wikimedia, iNaturalist and GBIF offer sizes); one bounded cache; load through a worker that uses the providers' session.
- size: M      priority: P1      confidence: medium (by reading; the size is an estimate)
- covered by: nothing found

### PG-22 Other work that freezes the window
- place, act, time:
  - `views/settings_view.py:941` Test of a provider: `health_check` is an HTTP call, up to the provider's time limit. The setup dialog already does the same in `ProviderTestWorker`.
  - `views/plant_detail_view.py:2505` Add image: 1.8 s for a 24 megapixel photo (measured); wizard: the same per own photo on Save.
  - `views/plant_detail_view.py:2352`, `widgets/image_lightbox.py` `_load_pixmap`, step 4 own photos (each decoded two or three times): the full file, 0.2 to 0.5 s each (estimate).
  - `main_window.py` CSV import: the whole file.
  - `views/settings_view.py:1747` Sign out: one HTTP call when online.
  - `views/admin_review_view.py:732`: one full profile read per row at each refresh of all views.
- change: move the first two into workers (they exist or are one class each); the rest with PG-09, PG-10 and PG-19.
- size: M      priority: P2      confidence: high (photo confirmed by running, the rest by reading)
- covered by: nothing found

### PG-23 Sources & imports rebuilds its job list every 5 seconds, for good
- place: `views/sources_imports_view.py:515` `_maybe_refresh` runs also while hidden; `has_running = any(j.status in ("running", "queued") …)`; `app/services/plant_creation_service.py:192` a manual plant leaves a `queued` job that nothing ever runs
- effect: after the first plant added manually the list is thrown away and built new every 5 s, with one row per job ever made: scroll position and focus are lost, and the text in step 3 ("the queued enrichment job can still add suggestions later") is not true.
- change: no job for a manual plant (or close it at once); timer only while visible; update rows in place; show the last 200 jobs.
- size: S      priority: P1      confidence: high (confirmed by running)
- covered by: nothing found (U-PY-10 is the same fault on the Dashboard)

### PG-24 An arrow key on a grid card raises an error
- place: `views/plant_list_view.py:497-498` `super().keyPressEvent(event)` followed by `super().contextMenuEvent(event)`
- effect: every key but Space and Enter raises `TypeError` in the event handler; arrow keys do not move between cards, so the grid cannot be used well by keyboard.
- change: delete line 498; add arrow keys as the calendar grid has them.
- size: S      priority: P2      confidence: high (confirmed by running)
- covered by: nothing found (`PY-V1-DV-13` will meet it)

### PG-25 A late thumbnail can appear on the wrong plant
- place: `models/plant_list_table_model.py:349` `_on_thumbnail_ready(self, entity_id, pixmap)`; `:207` clears `_pending_loads` but does not disconnect the loaders
- effect: switch between Plants and Species while pictures load: the picture of instance 5 is put on species 5 and stays in the cache.
- change: key by (mode, id, path) or a generation number.
- size: S      priority: P2      confidence: medium (by reading)
- covered by: nothing found; do with PY-25

### PG-26 The priority arrows in Settings often do nothing visible
- place: `views/settings_view.py:797` `_move_source` swaps neighbours in one global list; the page shows four groups (`:675`)
- effect: 7 of 16 neighbour pairs lie in different groups: the order changes, the screen does not. After each press the rows are rebuilt and the keyboard focus is lost.
- change: move within the group; set the focus back on the pressed arrow.
- size: S      priority: P2      confidence: high (count confirmed by running)
- covered by: nothing found

### PG-27 Small places where a value is lost or misread
- place and effect:
  - `views/settings_view.py:477`: "Set key…" with an empty field and OK deletes the stored key without a question.
  - `dialogs/edit_profile_dialog.py:367`: a value that is empty in the library shows as the first entry (e.g. "Full sun"); choosing exactly that entry is not saved, because nothing changed.
  - `dialogs/location_dialog.py`: a type or parent not in the list falls back to "No type" / top level and is written on Save; Escape drops typed input without asking.
  - `dialogs/tag_dialog.py` "New tag" drops unsaved changes without asking; the list switch does ask.
  - `views/admin_review_view.py:1343-1394`: approve, reject and edit in the AI tab have no error handling; the dialog of the first tab has (`_submit_decision`).
  - Combo and number boxes in scrolling forms change their value when the wheel passes over them (no guard found outside `widgets/media.py`).
- change: one small batch; the wheel guard as one event filter in the form helper.
- size: M      priority: P2      confidence: medium (by reading)
- covered by: nothing found

### PG-28 Small wrong texts and counts
- place and effect:
  - `views/calendar_view.py:1163`: care-schedule entries with a month and no day are counted in "n care tasks in May" but never drawn.
  - `views/calendar_view.py:1276`: the task popup opens at the mouse, also when opened by keyboard (adds to U-PY-11).
  - `views/plant_detail_view.py:2289`: raw field codes in the Quality tab (adds to U-PY-29).
  - `views/plant_search_view.py:132`: "Start your plant library" as long as no **garden** plant exists, also with 50 species.
  - `wizard/add_plant_wizard.py` `_confirm_discard`: Escape while the pictures download says the plant "hasn't been saved" and discarding deletes it. The plant is already saved and stays.
  - `wizard/steps/step4_choose_images.py`: "12 of 8 selected" is possible, the limit is not applied; own photos are not counted.
  - `views/sources_imports_view.py:462`: "Today" means the last 24 hours.
  - `wizard/steps/step6_confirmation.py`: "care task(s)", "image(s)" (adds to U-PY-25).
- change: one copy-and-count batch with U-PY-25 and U-PY-29.
- size: M      priority: P2      confidence: medium (by reading)
- covered by: nothing found beyond the ids named

### PG-29 Nothing tests that a click in one view arrives as the right record in another
- place: `tests/gui/test_other_views.py:69-152, 581-670` (stubs for settings, registry, auth, sync, first sync, sources, admin and conflicts), `tests/gui/test_main_window_sync.py:8-16`, `tests/test_phase8_shared_widgets.py:804-962`, `tests/test_phase9_plant_list_view.py:191`, `tests/test_phase13_enriched_wizard.py:289`
- effect: PG-01 to PG-05 are all wiring faults between real parts; each part's own tests pass. In a fresh test library profile 1 has instance 1, which hides swapped ids.
- change: one file `tests/gui/test_window_wiring.py`: real `MainWindow`, real library, **profile and instance ids that never match**; for each view: click → page, selection, Edit and Delete name the same plant; for each write: every view shows it. Replace the stubs listed above by the real services over a temporary library.
- size: M      priority: P1      confidence: high (stubs by grep; not every test was read)
- covered by: `PY-V1-TEST-03` (`app_e2e` tier) is the right home: name these cases there. U-PY-36 names two of the stand-ins

### PG-30 Dead code and duplicates in the GUI
- place: `main_window.py:2353` `_placeholder_action_messages` (no caller); `views/placeholder_view.py`; `widgets/location_tree.py:166` `LocationActionRow`; `dialogs/conflict_detail_dialog.py` (an alias); `workers/image_verification_worker.py` (never started, PY-22); `views/calendar_view.py:731` an empty `closeEvent`. The provider registry is built in `views/settings_view.py:374`, `dialogs/provider_setup_dialog.py:148` and again in three services
- effect: two of the dead widgets have tests, so they look used. Each registry has its own rate limits, so Test and a running refresh do not know of each other.
- change: delete the dead ones with their tests; pass one registry from `MainWindow`.
- size: S      priority: P3      confidence: high (by grep)
- covered by: nothing found

## Quick wins

| Finding | Files | Change | Done when |
|---|---|---|---|
| PG-01, PG-02 | `locations_view.py`, `calendar_view.py`, `main_window.py` | one order of ids; look up the profile | on a library with ids that differ, both links open the clicked plant |
| PG-03, PG-14 | `plant_list_view.py` | compare type and id; no write-back while setting | after opening a species, Edit names the species' plant; Select all keeps all rows |
| PG-04 | `edit_instance_dialog.py`, `location_dialog.py`, `plant_detail_view.py` | fresh read, write only changed fields | a rename after a pull keeps the pulled quantity, bed and note |
| PG-05 | `add_plant_wizard.py` | clear the facts of the search | the manual plant has the typed name and no family |
| PG-06, PG-07 | `add_plant_wizard.py` | store the step before each change of step | Back + Next keeps every field, photo and tick |
| PG-12 | `plant_list_view.py` | reload on sort | 260 plants, newest first: the newest is on top |
| PG-13 | `main_window.py` | no strip into the box | "rosa ", pause, "canina" stays "rosa canina" |
| PG-15 | `main_window.py` | read `skipped` and `rejected` | offline and refused syncs show no green toast |
| PG-17 | `provider_setup_dialog.py`, `settings_view.py` | defaults on first run only; reload | a provider switched off stays off after Save & close |
| PG-18 | `plant_detail_view.py:2330` | `_reload()` | resolving a conflict sends no request and the entry disappears |
| PG-19 | `main_window.py`, `import_service.py` | `utf-8-sig`, then code page, message | both Excel formats import with umlauts |
| PG-23 | `sources_imports_view.py`, `plant_creation_service.py` | no queued job for a manual plant; timer only when visible | no rebuild after a manual add |
| PG-24 | `plant_list_view.py:498` | delete the line | an arrow key raises nothing |

## Notes for the lead

**1. The one refresh mechanism.** `AppState.library_changed(kinds, source)`; `kinds` is a set of `profile, instance, location, task, event,
image, tag, conflict, provider`. Emitted by whoever wrote (views, dialogs, wizard, import, restore, sync worker's end), never by a mere load.
Each view declares the kinds it shows, marks itself stale, and reloads when visible or at its next `showEvent`; the open plant page is a view
like the others, and an open form is never overwritten. The pattern is already in `locations_view.py:469` and `garden_plan_view.py:881`
(`_stale`). It replaces `_refresh_all_views`, `_on_conflict_resolved`, `locations_changed` and the broadcast in `detail_changed`, and closes
F-GP3-1, PG-10, half of PG-09 and the cause of PG-04. Selection, filter and scroll are kept by id over each reload.

**2. The close sequence** (U-PY-02, PG-11). Workers a close can abandon:

| Worker | Started at | Can it be cancelled today |
|---|---|---|
| `SyncWorker` | `main_window.py:1723` | yes |
| `EnrichmentWorker` | `main_window.py:1455`; wizard (search, care, images, retry) | yes |
| `ExportWorker` | `main_window.py:1692` | no |
| `SearchWorker` | `plant_search_view.py:375`; wizard | flag only: the running request ends first |
| `LoginWorker` | `settings_view.py:1719` | no; waits up to three minutes for the browser |
| USDA download (bare `QThread`) | `settings_view.py:1005` | no; unknown to `wait_for_running` |
| `ProviderHealthWorker`, `ProviderTestWorker` | `provider_health_panel.py:279`, `provider_setup_dialog.py:380` | no; short |
| `FirstSyncWorker`, `BackupWorker`, `ImageDownloadWorker` | their dialogs (modal, so a close normally cannot reach the window) | yes / no / yes |
| Plant list worker | `plant_list_view.py` | waited for (`:778`, 5 s) |
| `ThumbnailLoader` | global `QThreadPool` | no; short |
| "startup-housekeeping" | daemon thread in `app/main.py` | no; ends with the process |

Order: (a) "Discard unsaved changes?" (the window's, and Settings' unsaved provider list, which nothing asks about today); (b) if a sync,
export or backup runs: "Wait / Stop and close / Cancel"; (c) commit the pending delete; (d) stop the timers, `cancel()` every worker in
`worker_thread._running` (give the base class a `cancel()`; make the USDA thread and the login real `WorkerThread`s, the login with a server
that can be shut down); (e) hide the window, `wait_for_running(10 s)`, `QThreadPool.waitForDone(2 s)`; (f) log what still runs, close. The
wizard's `_drain_workers_for` is a working example.

**3. The picture path.** Today: chosen file → `add_profile_photo` (never one garden plant) → no licence → hidden (U-PY-01) → not the preview when a
provider picture exists → list, card and Dashboard read only the species' preview. In the wizard the photo can be lost before Save (PG-07).
Order that gives a visible result: U-PY-01 → PG-07 → rotation (PY-22) → "this plant / the species" and own photo first (PG-20) → sizes and
sharpness (PG-20, PG-21, PY-25) → sync of pictures (PY-04, a product decision). Attribution is shown in gallery, viewer, wizard and dialog;
the list, the cards and the page header show a provider's picture without one: for CC BY pictures a tooltip or the page's caption is needed.

**4. Views and dialogs without a test on the real widget over a real library** (from a search for the constructors and the stubs; tests not all
read): `SettingsView`, `SourcesImportsView`, `AdminReviewView` run on stubs in `test_other_views.py`, real only as part of a window;
`SourceDetailDialog`, `BackupRestoreDialog`, `LocationDialog`, `ProviderHealthPanel` appear only in `test_phase8_shared_widgets.py`;
`ImageAttributionDialog`, `ImageLightbox` only with made-up items. No test covers: Locations or Calendar → plant page, close with a running worker,
the wizard's Back paths, CSV with a byte-order mark, more than 100 plants in the list.

**5. Files over 1,200 lines.** `plant_detail_view.py` (3,017), `main_window.py` (2,370), `plant_list_view.py` (2,002), `settings_view.py` (1,983),
`add_plant_wizard.py` (1,638), `admin_review_view.py` (1,555), `calendar_view.py` (1,392), step 2 (1,350). Two splits help a named fault: the job
runners and the close sequence out of `main_window.py` (PG-11), and the Account & sync tab out of `settings_view.py` (`PY1-B02` works there).
The others can wait.

**6. Suggested order.** Batch 1 (S, Opus): PG-01 to PG-05 with the wiring test of PG-29. Batch 2: PG-06 to PG-08. Batch 3: PG-10, F-GP3-1, PG-16,
PG-18, U-PY-10, PG-23. Batch 4: PG-09 with U-PY-30. Batch 5: PG-11 with U-PY-02. Batch 6: pictures. PG-12 to PG-15, PG-17 and PG-19 fit anywhere.
Batches 1 and 3 should come before `PY-V1-WALK-01` (`PY1-B00`), whose walkthrough uses exactly these paths.
