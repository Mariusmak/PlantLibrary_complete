"""Screenshots of the real MainWindow, offscreen.

usage: python -B shoot.py representative|empty light|dark 1600|1280 [only-substring]
"""
from __future__ import annotations

import json
import os
import shutil
import sys
import time
import traceback
from pathlib import Path

from _common import NETWORK_ATTEMPTS, SCRATCH, isolate

LIB, THEME, WIDTH = sys.argv[1], sys.argv[2], int(sys.argv[3])
ONLY = sys.argv[4] if len(sys.argv) > 4 else ""
RUN = SCRATCH / "run" / f"{LIB}-{THEME}-{WIDTH}"
shutil.rmtree(RUN, ignore_errors=True)
shutil.copytree(SCRATCH / "data" / LIB, RUN)
isolate(RUN)
OUT = Path("G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/screens/desktop")
IDS = json.loads((RUN / "ids.json").read_text(encoding="utf-8")) if (RUN / "ids.json").exists() else {}

import logging

from PySide6.QtCore import QEvent, QPoint, QRect, Qt, QTimer, qInstallMessageHandler
from PySide6.QtGui import QPainter
from PySide6.QtWidgets import (QApplication, QDialog, QLabel, QMenu, QPushButton, QScrollArea, QToolButton, QWidget, QAbstractScrollArea, QTableView)

current = "startup"
MESSAGES: list[dict] = []
SHOTS: list[dict] = []


def note(kind, text):
    MESSAGES.append({"shot": current, "kind": kind, "text": str(text)[:1500]})


qInstallMessageHandler(lambda _t, _c, message: note("qt", message))


class Collect(logging.Handler):
    def emit(self, record):
        text = record.getMessage()
        if record.exc_info:
            text += " | " + "".join(traceback.format_exception(*record.exc_info))[-900:]
        note(f"log {record.levelname} {record.name}", text)


from app.db.migration_runner import run_migrations
from app.db.seed import seed_reference_data
from app.db.session import init_engine
from app.services.settings_service import SettingsService

run_migrations()
init_engine()
seed_reference_data()
handler = Collect(logging.WARNING)
logging.getLogger().addHandler(handler)
sys.excepthook = lambda *exc: note("exception", "".join(traceback.format_exception(*exc))[-1400:])
SettingsService().set("theme", THEME)

from app.gui.styles import load_stylesheet, resolve_theme_name

# The style Qt picks on Windows 11; the offscreen platform would fall back to Fusion.
os.environ["QT_STYLE_OVERRIDE"] = os.environ.get("SHOT_STYLE", "windows11")
app = QApplication(["shoot", "--offline"])
from PySide6.QtGui import QFont, QGuiApplication
app.setFont(QFont("Segoe UI", 9))  # what the Windows platform theme gives the app
print("screen", QGuiApplication.primaryScreen().geometry(), "style", app.style().name())
app.setStyleSheet(load_stylesheet(resolve_theme_name(THEME)))
from app.gui.main_window import MainWindow
from app.gui.workers import worker_thread


def settle(ms=350, limit=6000):
    start = time.monotonic()
    while True:
        app.processEvents()
        app.sendPostedEvents(None, QEvent.Type.DeferredDelete.value)
        spent = (time.monotonic() - start) * 1000
        if spent > ms and (not worker_thread._running or spent > limit):
            break
        time.sleep(0.01)


def clip_check(root: QWidget) -> list[str]:
    """Visible labels and buttons whose text needs more room than they have."""
    found = []
    for w in root.findChildren(QWidget):
        if not w.isVisible() or w.visibleRegion().isEmpty():
            continue
        if isinstance(w, QLabel) and w.text() and w.pixmap().isNull():
            text = w.text()
            if "<" in text:
                continue
            room = w.contentsRect()
            if w.wordWrap():
                need = w.fontMetrics().boundingRect(QRect(0, 0, max(room.width(), 1), 10000), int(Qt.TextFlag.TextWordWrap), text).height()
                if need > room.height() + 3:
                    found.append(f"label wrap cut {need}>{room.height()} '{text[:60]}'")
            else:
                need = max(w.fontMetrics().horizontalAdvance(t) for t in text.split("\n"))
                if need > room.width() + 1:
                    found.append(f"label cut {need}>{room.width()} '{text[:60]}'")
        elif isinstance(w, (QPushButton, QToolButton)) and w.text():
            if isinstance(w, QToolButton) and w.toolButtonStyle() == Qt.ToolButtonStyle.ToolButtonIconOnly:
                continue
            need = w.fontMetrics().horizontalAdvance(w.text().replace("&", ""))
            if need > w.width():
                found.append(f"button cut {need}>{w.width()} '{w.text()[:60]}'")
        if isinstance(w, QAbstractScrollArea) and w.horizontalScrollBar().isVisible() and w.horizontalScrollBar().maximum() > 0:
            found.append(f"horizontal scrollbar on {type(w).__name__} {w.objectName()} (hidden {w.horizontalScrollBar().maximum()} px)")
    return found


# Structure is the same in both themes: the dark pass of the full library leaves these out.
LIGHT_ONLY = {
    "shell_menu_edit__no_plant_selected", "plants_list__filters_closed", "plants_list__search_no_match", "plants_list__search_match", "plants_list__profiles",
    "plants_list__grid_profiles", "plant_detail_media__sparse", "plant_detail_quality__sparse", "plant_detail_garden__long_notes", "plant_detail_overview__no_instance",
    "dialog_reenrich__offline", "dialog_image_attribution__full", "dialog_confirm_delete__location", "search__no_results", "search__pre_search", "search__direct_match_injected",
    "statistics__full_scrolled", "dashboard__full_scrolled", "dialog_location_add__empty_form", "dialog_location_edit__full", "garden_plan__view_area_selected",
    "garden_plan__edit_elements_tab", "garden_plan__edit_draw_tool", "dialog_area_edit__full", "dialog_plan_label__empty_form", "admin_review__missing_data",
    "admin_review__ai_extraction", "settings_general__full", "settings_tasks_reminders__full", "dialog_sync_conflicts__list", "dialog_first_sync__offline",
    "dialog_backup__ready", "dialog_restore__ready", "dialog_export_scope__json", "wizard_add_plant__step1_empty", "wizard_add_plant__step1_name",
    "wizard_add_plant__step2_offline_search", "wizard_add_plant__step4_images", "wizard_add_plant__step5_garden",
}


def skipped():
    if ONLY and ONLY not in current:
        return True
    return THEME == "dark" and LIB == "representative" and WIDTH == 1600 and current.rsplit("__", 1)[0] in LIGHT_ONLY


def name_of(view, state):
    return f"{view}__{state}__{THEME}{'__1280' if WIDTH == 1280 else ''}"


def save(view, state, widget: QWidget, overlays=(), check=None):
    """widget.grab(), with other top-level windows (popup, menu) painted where they stand."""
    pixmap = widget.grab()
    if overlays:
        painter = QPainter(pixmap)
        origin = widget.mapToGlobal(QPoint(0, 0))
        for other in overlays:
            painter.drawPixmap(other.mapToGlobal(QPoint(0, 0)) - origin, other.grab())
        painter.end()
    name = name_of(view, state)
    pixmap.save(str(Path(os.environ.get("SHOT_OUT", str(OUT))) / f"{name}.png"))
    SHOTS.append({"file": f"{name}.png", "size": [pixmap.width(), pixmap.height()], "title": widget.windowTitle(), "clips": clip_check(check or (overlays[0] if overlays else widget))})


def shot(view, state, prepare=None, *, widget=None, overlays=None):
    global current
    current = name_of(view, state)
    if skipped():
        return
    try:
        if prepare:
            prepare()
        settle()
        save(view, state, widget() if widget else window, overlays() if overlays else ())
    except Exception:
        note("exception", traceback.format_exc()[-1400:])
        print("FAILED", current, traceback.format_exc().splitlines()[-1])


def modal(view, state, trigger, act=None, *, nested=False):
    """Open a dialog by its real trigger, grab it, close it by reject()."""
    global current
    current = name_of(view, state)
    if skipped():
        return
    done = []

    def attempt(tries=0):
        dialog = QApplication.activeModalWidget()
        if dialog is None:
            if tries < 40:
                QTimer.singleShot(50, lambda: attempt(tries + 1))
            else:
                done.append(1)
                note("shot", "no modal dialog appeared")
            return
        done.append(1)
        try:
            settle(250)
            if act:
                act(dialog)
                settle(250)
            top = QApplication.activeModalWidget() or dialog
            save(view, state, top)
            if top is not dialog:
                top.reject()
        except Exception:
            note("exception", traceback.format_exc()[-1400:])
            print("FAILED", current, traceback.format_exc().splitlines()[-1])
        finally:
            for _ in range(4):
                left = QApplication.activeModalWidget()
                if left is None:
                    break
                left._dirty = False
                left.done(0) if isinstance(left, QDialog) else left.close()

    QTimer.singleShot(0, attempt)
    try:
        trigger()
        limit = time.monotonic() + 8
        while not done and time.monotonic() < limit:
            settle(50, 100)
        settle(100)
    except Exception:
        note("exception", traceback.format_exc()[-1400:])
        print("FAILED", current, traceback.format_exc().splitlines()[-1])


def menu_overlay():
    return [w for w in (QApplication.activePopupWidget(),) if w]


def popup_menu(view, state, trigger):
    """A menu run by exec(): grab it over the window from a timer, then close it."""
    global current
    current = name_of(view, state)
    if skipped():
        return

    def attempt():
        menu = QApplication.activePopupWidget()
        try:
            if menu is None:
                note("shot", "no menu appeared")
                return
            settle(100)
            save(view, state, window, [menu])
        except Exception:
            note("exception", traceback.format_exc()[-1400:])
        finally:
            while QApplication.activePopupWidget():
                QApplication.activePopupWidget().close()

    QTimer.singleShot(150, attempt)
    try:
        trigger()
        settle(300)
    except Exception:
        note("exception", traceback.format_exc()[-1400:])


def go(view):
    window.app_state.set_active_view(view)
    window.view_stack.setCurrentWidget(window._view_widgets[view])


def scroll_to(widget, fraction):
    for area in widget.findChildren(QScrollArea):
        if area.isVisible() and area.verticalScrollBar().maximum() > 0:
            area.verticalScrollBar().setValue(int(area.verticalScrollBar().maximum() * fraction))


window = MainWindow(show_provider_setup_on_first_launch=False)
window.resize(WIDTH, 1000 if WIDTH == 1600 else 800)
window.show()
settle(800)
V = window._view_widgets

import importlib  # noqa: E402
run = importlib.import_module(os.environ.get("SHOTS_MODULE", "shots")).run

try:
    run(globals())
except Exception:
    note("exception", traceback.format_exc()[-1500:])
    print("RUN FAILED", traceback.format_exc())
current = "shutdown"
log = SCRATCH / "logs"
log.mkdir(exist_ok=True)
suffix = f"-partial-{ONLY}" if ONLY else os.environ.get("SHOTS_MODULE", "")
(log / f"{LIB}-{THEME}-{WIDTH}{suffix}.json").write_text(json.dumps({"shots": SHOTS, "messages": MESSAGES, "network": NETWORK_ATTEMPTS}, indent=1), encoding="utf-8")
print("style", app.style().name(), "font", app.font().family())
print(LIB, THEME, WIDTH, "shots", len(SHOTS), "messages", len(MESSAGES), "network attempts", len(NETWORK_ATTEMPTS))
worker_thread.wait_for_running(4000)
window.hide()
import os

sys.stdout.flush()
os._exit(0)
