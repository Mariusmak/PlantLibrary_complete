def run(g):
    from PySide6.QtWidgets import QTableWidget, QTableView, QTreeWidget, QTreeView
    import shots
    shot, modal, go, V, w, ids, settle = (g[k] for k in ("shot","modal","go","V","window","IDS","settle"))
    a = V["admin_review"]
    go("admin_review"); a.tabs.setCurrentIndex(1); settle()
    def rows(tag):
        for t in a.tabs.currentWidget().findChildren(QTableView):
            print(tag, [t.rowHeight(r) for r in range(t.model().rowCount())][:4], [t.cellWidget(0,c).sizeHint().height() for c in range(t.model().columnCount()) if hasattr(t,"cellWidget") and t.cellWidget(0,c)])
    rows("conflicts first")
    from PySide6.QtWidgets import QPushButton
    b=[x for x in a.findChildren(QPushButton) if x.text()=="Refresh" and x.isVisible()]
    b[0].click(); settle(800); rows("conflicts after Refresh while visible")
    shot("v_admin","refreshed")
    a.tabs.setCurrentIndex(2); settle(); rows("missing first"); b[0].click(); settle(800); rows("missing after refresh"); shot("v_admin","missing_refreshed")
    for W,H in ((1600,1000),(1920,1032),(1920,1400)):
        w.resize(W,H); settle()
        shot("v_overview", f"{W}x{H}", lambda: (shots._detail(g,"lav1","Lavender"), w.plant_detail_view.open_at("Overview")))
        shot("v_overview_long", f"{W}x{H}", lambda: (shots._detail(g,"tom",ids["long"]), w.plant_detail_view.open_at("Overview")))
        shot("v_quality", f"{W}x{H}", lambda: (shots._detail(g,"sedum","Unknown sedum from the market"), w.plant_detail_view.open_at("Quality")))
        shot("v_calendar", f"{W}x{H}", lambda: go("calendar"))
        go("garden_plan"); settle()
        for t in V["garden_plan"].findChildren(QTreeView):
            if t.isVisible(): print(W,H,"tree",t.objectName(),t.width(),[t.columnWidth(c) for c in range(t.model().columnCount())])
    w.resize(1600,1000); settle()
    def st5(h):
        def act(d):
            d.step_enter_name.name_edit.setText("Test"); d._go_manual_from_step_one(); settle(200); d._go_to_images_or_garden(); d._go_to_garden_from_images(); d.resize(900,h); settle(300)
            print("wizard",h,"got",d.size(),"min",d.minimumSizeHint(), "step hint", d.step_garden_details.sizeHint() if hasattr(d,"step_garden_details") else "")
        return act
    for h in (640,800,1000): modal("v_step5", str(h), w._open_add_plant_wizard, st5(h))
