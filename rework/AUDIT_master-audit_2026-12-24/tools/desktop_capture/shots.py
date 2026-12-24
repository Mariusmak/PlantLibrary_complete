from __future__ import annotations

from datetime import date


def run(g):
    LIB, WIDTH = g["LIB"], g["WIDTH"]
    if LIB == "empty":
        empty(g)
    elif WIDTH == 1280:
        small(g)
    else:
        full(g)


def _detail(g, instance, profile):
    w, ids = g["window"], g["IDS"]
    w._show_plant_detail(instance_id=ids["instances"].get(instance) if instance else None, profile_id=ids["profiles"][profile], return_view="plants")


def _plan_tools(g):
    v = g["V"]["garden_plan"]
    return v, g["IDS"]


def empty(g):
    shot, modal, go, V, window = g["shot"], g["modal"], g["go"], g["V"], g["window"]
    shot("dashboard", "empty", lambda: go("dashboard"))
    shot("plants_list", "empty", lambda: go("plants"))
    shot("search", "empty_first_run", lambda: go("plant_search"))
    shot("calendar", "empty", lambda: go("calendar"))
    shot("statistics", "empty", lambda: go("statistics"))
    shot("garden_plan", "empty", lambda: go("garden_plan"))
    modal("dialog_plan_setup", "empty", lambda: V["garden_plan"].open_setup())
    shot("locations", "empty", lambda: go("locations"))
    shot("admin_review", "empty", lambda: go("admin_review"))
    shot("sources", "empty", lambda: go("sources"))
    modal("dialog_provider_setup", "first_launch", window._open_provider_setup_dialog)


def small(g):
    shot, go, V, window, ids, settle = g["shot"], g["go"], g["V"], g["window"], g["IDS"], g["settle"]
    shot("dashboard", "full", lambda: go("dashboard"))
    shot("plants_list", "full", lambda: go("plants"))
    shot("plants_list", "filters_closed", lambda: V["plants"].set_filters_visible(False))
    shot("plant_detail_care", "full", lambda: (_detail(g, "lav1", "Lavender"), window.plant_detail_view.open_at("Care")))
    shot("calendar", "month", lambda: go("calendar"))
    plan = V["garden_plan"]
    shot("garden_plan", "view", lambda: go("garden_plan"))

    def edit():
        plan.toggle_edit_mode()
        settle(300)
        plan.select(("area", ids["locations"]["South border"]))
    shot("garden_plan", "edit_area_selected", edit)
    shot("sources", "full", lambda: go("sources"))


def full(g):
    from PySide6.QtCore import QPoint, Qt
    from PySide6.QtTest import QTest
    from PySide6.QtWidgets import QApplication, QTabWidget

    from app.dto.plant_list import FilterState

    shot, modal, popup_menu, go, V, window, ids, settle, scroll_to = (
        g[k] for k in ("shot", "modal", "popup_menu", "go", "V", "window", "IDS", "settle", "scroll_to"))
    I, P, L, LONG = ids["instances"], ids["profiles"], ids["locations"], ids["long"]
    state = window.app_state

    # shell / dashboard
    shot("dashboard", "full", lambda: go("dashboard"))
    shot("dashboard", "full_scrolled", lambda: scroll_to(V["dashboard"], 1.0))
    popup_menu("shell_menu_file", "open", lambda: next(m for m in window.menuBar().actions() if m.text() == "File").menu().popup(window.menuBar().mapToGlobal(QPoint(0, window.menuBar().height()))))
    popup_menu("shell_menu_edit", "no_plant_selected", lambda: next(m for m in window.menuBar().actions() if m.text() == "Edit").menu().popup(window.menuBar().mapToGlobal(QPoint(40, window.menuBar().height()))))
    shot("dialog_quick_switcher", "open", window._open_quick_switcher, overlays=lambda: [window._quick_switch_dialog])
    if window._quick_switch_dialog is not None:
        window._quick_switch_dialog.reject()

    # plants
    plants = V["plants"]
    shot("plants_list", "full", lambda: go("plants"))
    shot("plants_list", "row_selected", lambda: plants.table_view.selectRow(3))
    shot("plants_list", "filters_closed", lambda: plants.set_filters_visible(False))
    plants.set_filters_visible(True)
    shot("plants_list", "filter_no_match", lambda: state.set_filters(FilterState(sun_requirements=["full_shade"], only_edible=True)))
    plants.set_filters_visible(False)
    state.set_filters(FilterState())
    shot("plants_list", "search_no_match", lambda: (window.search_input.setText("zzz no such plant"), settle(600)))
    shot("plants_list", "search_match", lambda: (window.search_input.setText("rose"), settle(600)))
    window.search_input.clear()
    settle(600)
    shot("plants_list", "grid", lambda: state.set_plant_list_display_mode("grid"))
    shot("plants_list", "grid_profiles", lambda: state.set_plant_list_entity_mode("profiles"))
    state.set_plant_list_display_mode("list")
    shot("plants_list", "profiles", None)
    state.set_plant_list_entity_mode("instances")
    settle()
    popup_menu("plants_list", "row_menu", lambda: plants._show_context_menu_for_row(plants.current_rows()[2], plants.table_view.mapToGlobal(QPoint(260, 150))))

    # plant detail
    detail = window.plant_detail_view
    for tab in ("Overview", "Care", "Garden", "Media", "Data", "Quality"):
        shot(f"plant_detail_{tab.lower()}", "full", lambda tab=tab: (_detail(g, "lav1", "Lavender"), detail.open_at(tab)))
    shot("plant_detail_care", "pests", lambda: (detail.open_at("Care"), detail._show_care_panel(1)))
    detail._show_care_panel(0)
    shot("plant_detail_garden", "full_scrolled", lambda: (detail.open_at("Garden"), scroll_to(detail, 1.0)))
    for tab in ("Overview", "Care", "Media", "Quality"):
        shot(f"plant_detail_{tab.lower()}", "sparse", lambda tab=tab: (_detail(g, "sedum", "Unknown sedum from the market"), detail.open_at(tab)))
    shot("plant_detail_overview", "long_name", lambda: (_detail(g, "tom", LONG), detail.open_at("Overview")))
    shot("plant_detail_garden", "long_notes", lambda: (detail.open_at("Garden"), scroll_to(detail, 0.5)))
    shot("plant_detail_overview", "no_instance", lambda: (_detail(g, None, "Fig"), detail.open_at("Overview")))
    _detail(g, "lav1", "Lavender")
    settle()
    modal("dialog_edit_profile", "full", lambda: detail.open_profile_editor())
    modal("dialog_edit_plant", "full", lambda: detail.open_instance_editor())
    modal("dialog_reenrich", "offline", detail._on_reenrich_clicked)
    modal("dialog_data_conflict", "full", lambda: detail._open_conflict_dialog("sun_requirement"))
    modal("dialog_add_task", "empty_form", detail._open_add_task_dialog)
    modal("dialog_confirm_delete", "plant", detail.delete_current_instance)
    image_id = detail._images[0].id if detail._images else None
    if image_id:
        modal("dialog_image_viewer", "full", lambda: detail._open_image_lightbox(image_id))
        modal("dialog_image_attribution", "full", lambda: detail._show_image_attribution_dialog(detail._images[-1].id))

    shot("plant_detail_media", "profile_images", lambda: (_detail(g, None, "Lavender"), detail.open_at("Media")))
    # search
    search = V["plant_search"]
    go("plant_search")
    shot("search", "pre_search", lambda: go("plant_search"))
    shot("search", "offline_notice", lambda: (search._search_input.setText("Lavandula"), search._trigger_search()))
    shot("search", "provider_error", lambda: search._on_search_unavailable("error"))
    shot("search", "no_results", lambda: search._on_search_failed("No matches"))
    from app.dto.name_resolution import CandidateResult, DisambiguationResponse, SpeciesSuggestion
    from app.dto.providers import TaxonMatch

    many = DisambiguationResponse(query="Lavandula", detected_type="genus_or_higher", disambiguation_required=True, cache_hit=True, source_summary=["wfo", "gbif"],
        genus_overview={"name": "Lavandula", "rank": "genus", "family": "Lamiaceae", "species_count": 47, "source": "wfo"}, suggested_species=[
        SpeciesSuggestion("wfo-1", "wfo", "Lavandula angustifolia", "Mill.", ["English lavender", "True lavender", "Echter Lavendel"], "Lamiaceae", "species", "accepted", usda_hardiness="5-9", confidence=0.94, reason="Exact genus match"),
        SpeciesSuggestion("wfo-2", "wfo", "Lavandula stoechas", "L.", ["French lavender"], "Lamiaceae", "species", "accepted", usda_hardiness="8-9", confidence=0.81, reason="Same genus"),
        SpeciesSuggestion("gbif-3", "gbif", "Lavandula x intermedia var. superlongcultivarname 'Grosso de Provence Superieur'", "Emeric ex Loisel.", ["Lavandin"], "Lamiaceae", "hybrid", "synonym", is_hybrid=True, confidence=0.42, reason="Hybrid of the genus")])
    direct = DisambiguationResponse(query="Lavandula angustifolia", detected_type="species", disambiguation_required=False, source_summary=["wfo"],
        direct_match=CandidateResult("wfo-1", "wfo", "Lavandula angustifolia", "Mill.", "species", "Lamiaceae", "accepted", None, ["English lavender", "True lavender"], score=0.97))
    shot("search", "matches_injected", lambda: search._on_search_finished(many))
    shot("search", "direct_match_injected", lambda: search._on_search_finished(direct))
    search._clear_search()

    # calendar
    cal = V["calendar"]
    shot("calendar", "month", lambda: go("calendar"))

    def day_form():
        cell = cal._day_cells[date.today().day]
        cal._open_day_form(cell)

    def popups():
        from app.gui.views.calendar_view import _TaskPopup
        found = [w for w in QApplication.topLevelWidgets() if isinstance(w, _TaskPopup) and w.isVisible()]
        if not found:
            g["note"]("shot", "no calendar popup is visible")
        return found[-1:]
    shot("calendar", "day_open", day_form, overlays=popups)
    for w in popups():
        w.close()

    def task_popup():
        cell = cal._day_cells[date.today().day]
        chip = cell.chips[0]
        cal._open_task_popup(chip.task, chip.mapToGlobal(chip.rect().bottomLeft()))
    shot("calendar", "task_open", task_popup, overlays=popups)
    for w in popups():
        w.close()

    # statistics, locations
    shot("statistics", "full", lambda: go("statistics"))
    shot("statistics", "full_scrolled", lambda: scroll_to(V["statistics"], 1.0))
    loc = V["locations"]
    shot("locations", "full", lambda: go("locations"))
    shot("locations", "selected", lambda: loc._select_row(L["South border"]))
    modal("dialog_location_add", "empty_form", loc._add_location)
    modal("dialog_location_add", "missing_name_error", loc._add_location, lambda d: d._save())
    modal("dialog_location_edit", "full", loc._edit_location)
    modal("dialog_confirm_delete", "location", loc._delete_location)

    # garden plan
    plan = V["garden_plan"]
    shot("garden_plan", "view", lambda: go("garden_plan"))
    shot("garden_plan", "view_area_selected", lambda: plan.select(("area", L["South border"])))
    shot("garden_plan", "view_plant_selected", lambda: plan.select(("plant", I["rose"])))
    shot("garden_plan", "view_hover_card", lambda: plan.show_card(plan.scene.item_for("plant", I["lav1"])), overlays=lambda: [plan.hover_card])
    plan.hover_card.hide()
    plan.select(None)
    shot("garden_plan", "edit_library_open", lambda: (plan.toggle_edit_mode(), plan.edit_dock.setCurrentIndex(0)))
    shot("garden_plan", "edit_area_selected", lambda: plan.select(("area", L["South border"])))
    shot("garden_plan", "edit_plant_selected", lambda: plan.select(("plant", I["rose"])))
    shot("garden_plan", "edit_elements_tab", lambda: plan.left_tabs.setCurrentIndex(1))
    plan.left_tabs.setCurrentIndex(0)
    shot("garden_plan", "edit_draw_tool", lambda: (plan.select(None), plan.choose_tool("surface")))
    plan.choose_tool("select")
    plan.select(("area", L["South border"]))
    settle()
    modal("dialog_plan_settings", "full", plan.open_settings)
    modal("dialog_area_edit", "full", plan.open_edit_area)
    modal("dialog_plan_label", "empty_form", lambda: plan.open_label_dialog((5.0, 5.0)))
    plan.toggle_edit_mode()

    # admin review, sources
    admin = V["admin_review"]
    go("admin_review")
    for i in range(admin.tabs.count()):
        label = admin.tabs.tabText(i).split("(")[0].strip().lower().replace(" ", "_")
        label = "".join(c for c in label if c.isalpha() or c == "_").strip("_")
        shot("admin_review", label, lambda i=i: (go("admin_review"), admin.tabs.setCurrentIndex(i)))
    modal("dialog_field_review", "full", lambda: admin.low_confidence_tab._open_review(P["Fig"], "Fig"))
    shot("sources", "full", lambda: go("sources"))

    # settings
    settings = V["settings"]
    go("settings")
    for i in range(settings._section_list.count()):
        label = settings._section_list.item(i).text().lower().replace(" & ", "_").replace(" ", "_")
        shot(f"settings_{label}", "full", lambda i=i: (go("settings"), settings._section_list.setCurrentRow(i)))
    modal("dialog_sync_conflicts", "list", settings._account_sync_tab._review_conflicts)
    from app.gui.dialogs.sync_conflict_dialog import SyncConflictDialog

    def one_conflict():
        conflict = window._sync_service.list_conflicts()[0]
        SyncConflictDialog(conflict, sync_service=window._sync_service, parent=window).exec()
    modal("dialog_sync_conflict", "review", one_conflict)
    modal("dialog_first_sync", "offline", settings._account_sync_tab._run_first_sync_assistant)

    # shell dialogs
    modal("dialog_provider_setup", "full", window._open_provider_setup_dialog)
    modal("dialog_tags", "full", window._open_tag_dialog)
    modal("dialog_backup", "ready", window._open_backup_dialog)
    modal("dialog_restore", "ready", window._open_restore_dialog)
    modal("dialog_about", "full", window._show_about_dialog)
    state.set_selected_instance(I["lav1"], P["Lavender"])
    modal("dialog_export_scope", "json", lambda: window._ask_scope_choice("JSON export", selected_available=True, include_sources_option=True))

    # add plant wizard
    def wizard_step(n):
        def act(dialog):
            step1 = dialog.step_enter_name
            step1.name_edit.setText(LONG)
            if n == 1:
                return
            dialog._go_manual_from_step_one()
            settle(200)
            if n >= 4:
                dialog._go_to_images_or_garden()
            if n >= 5:
                dialog._go_to_garden_from_images()
            if n >= 6:
                dialog._go_to_confirm_from_garden_details()
            settle(200)
            if dialog._current_step_number != n:
                g["note"]("shot", f"wizard stands on step {dialog._current_step_number}, wanted {n}")
        return act

    def wizard_search(dialog):
        dialog.step_enter_name.name_edit.setText("Lavandula angustifolia")
        dialog._search_from_step_one()
        settle(1500, 8000)
        g["note"]("shot", f"wizard after offline search: step {dialog._current_step_number}")
    modal("wizard_add_plant", "step1_empty", window._open_add_plant_wizard)
    modal("wizard_add_plant", "step1_name", window._open_add_plant_wizard, wizard_step(1))
    modal("wizard_add_plant", "step1_missing_name_error", window._open_add_plant_wizard, lambda d: d._search_from_step_one())

    def wizard_matches(dialog):
        dialog.step_enter_name.name_edit.setText("Lavender")
        dialog.step_enter_name.store_state(dialog.wizard_state)
        dialog._show_step(2)
        dialog._handle_taxon_search_results([
            TaxonMatch("wfo", "Lavandula angustifolia", "Lavandula angustifolia", ["English lavender", "True lavender"], "Lamiaceae", "species", 0.82, "wfo-1", taxonomic_status="accepted"),
            TaxonMatch("gbif", "Lavandula stoechas", "Lavandula stoechas", ["French lavender"], "Lamiaceae", "species", 0.61, "gbif-2", taxonomic_status="accepted"),
            TaxonMatch("perenual", "Lavandula latifolia", "Lavandula latifolia", [], None, "species", 0.35, "p-3")])
    modal("wizard_add_plant", "step2_matches_injected", window._open_add_plant_wizard, wizard_matches)
    modal("wizard_add_plant", "step2_offline_search", window._open_add_plant_wizard, wizard_search)
    modal("wizard_add_plant", "step3_manual_profile", window._open_add_plant_wizard, wizard_step(3))
    modal("wizard_add_plant", "step4_images", window._open_add_plant_wizard, wizard_step(4))
    modal("wizard_add_plant", "step5_garden", window._open_add_plant_wizard, wizard_step(5))
    modal("wizard_add_plant", "step6_confirm", window._open_add_plant_wizard, wizard_step(6))

    # toasts
    def toasts():
        go("plants")
        window.show_toast("Plant saved with 6 generated care tasks.", level="success", timeout_ms=60000)
        window.show_toast("Sync failed: the server could not be reached.", level="error", timeout_ms=60000)
        toast = window.show_toast(f"'{LONG}' will be deleted.", level="info", timeout_ms=60000, collapse=False)
        toast.add_action("Undo", lambda: None, accessible_name="Undo")
    shot("shell_toasts", "three", toasts)
