"""The queue lines of MASTER_RUNBOOK.md: written once here, checked with the driver's own parser
(read-only import of scripts/orchestrator/suites.py), then printed as Markdown for the runbook.

usage: python -B runbook_lines.py check | emit
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path("G:/Programmierung/PlantLibrary")
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "scripts" / "orchestrator"))
import suites  # noqa: E402

A = "G:/Programmierung/_orchestrator_cr/audit/PlantLibrary"
F = f"{A}/areas/07_features.md"
QW = f"{A}/QUICK_WINS.md"
RB = f"{A}/MASTER_RUNBOOK.md"
NEW_PKG = ("(scripts/gate.toml [records], the hygiene roots, SCOPE.md with the standing invariants of the V1 package); "
           "the package argument of this line is only its carrier")
P2 = "at most six rows a batch; a finding that a done row already repaired is struck with its commit"

SUITES = {
    "PyApp": "PlantLibrary_PyApp", "Server": "PlantLibrary_Server", "SharedContracts": "PlantLibrary_SharedContracts",
    "Dashboard": "PlantLibrary_Dashboard", "AndroidApp": "PlantLibrary_AndroidApp", "Workspace": "PlantLibrary_Workspace",
}
# prefix -> (suite, package) that a creating plan line adds to scripts/gate.toml [records]
NEW_PREFIXES = {
    "PY2": ("PyApp", "System_V2_Implementation", "PY1-P12"), "PYGP2": ("PyApp", "Garden_Planner_V2", "PYGP1-P02"),
    "SV2": ("Server", "System_V2_Implementation", "SV1-P05"), "SVGP2": ("Server", "Garden_Planner_V2", "SVGP1-P01"),
    "SC2": ("SharedContracts", "System_V2_Implementation", "SC1-P05"), "SCGP2": ("SharedContracts", "Garden_Planner_V2", "SCGP1-P01"),
    "WD2": ("Dashboard", "System_V2_Implementation", "WD1-P04"), "WGP2": ("Dashboard", "Garden_Planner_V2", "WGP1-P04"),
    "AN2": ("AndroidApp", "System_V2_Implementation", "AN1-P05"), "SY2": ("Workspace", "System_V2_Implementation", "SY1-P04"),
}


def existing(name: str) -> dict[str, str]:
    """The plan lines already written in QUICK_WINS.md and areas/06_gui.md, verbatim."""
    found = {}
    for rel in ("QUICK_WINS.md", "areas/06_gui.md"):
        text = Path(A, rel).read_text(encoding="utf-8")
        for m in re.finditer(r"`(\| todo \|[^`]+\|)`", text):
            found[m[1].split("|")[2].strip()] = m[1]
    return found[name]


def L(ident, model, effort, requires, note, wave, when="", kind="plan", locks="-"):
    return {"id": ident, "line": f"| todo | {ident} | {kind} | {model} | {effort} | {locks} | {requires} | {note} |",
            "wave": wave, "when": when}


def Q(ident, wave, when=""):
    return {"id": ident, "line": existing(ident), "wave": wave, "when": when}


def planner(prefix, client, where):
    """The six later planner lines of one client."""
    cap = "Every row closes with the capture set of the planner in both themes at three window sizes, judged by the GUI reviewer agent against the page contract."
    return [
        L(f"{prefix}-P01", "opus", "high", f"{where}, SCGP2-P01",
          f"Plan into Garden_Planner_V2 slice GP2-B of {F} F3 for {client}: the canvas fills the window and the panels fold away; tools with icon, name and key; a palette that shows the drawings, with search, favourites and used lately; names on plants; inspector fields for everything drawn (line width, kind, text, height); snapping edge to edge with guides; layers with a lock; a list that does not cut its names (sources {A}/areas/raw/05_code_garden_planner.md GP-11 to GP-15, GP-19, GP-20, GP-26, GP-28). The page contract of SCGP2-P01 comes first. {cap} Risk M.",
          3, f"slice GP2-A is built in this suite (the batches of {where})"),
        L(f"{prefix}-P02", "opus", "high", f"{prefix}-P01, SCGP2-P02",
          f"Plan into Garden_Planner_V2 slices GP2-C and GP2-D of {F} F3 for {client}: the four scaling modes (stretch, tile, nine-slice, radial) so that the 150 objects of SCGP2-P02 draw at any typed size; plants in rows, a grid or fill this bed with the species' spacing, the count, a warning when two plants are too close, make this drawn tree a plant; the rules run the shared vectors. The recorded run with 2,000 plants is repeated. {cap} Risk M.",
          4, "slice GP2-B is built in this suite"),
        L(f"{prefix}-P03", "opus", "high", f"{prefix}-P01",
          f"Plan into Garden_Planner_V2 slice GP2-E of {F} F3 for {client}: print to a scale on A4 and A3 with legend, north arrow and scale bar; PDF, PNG, SVG; the plant list (species, amount, bed), the shopping list (planned and not yet planted) and the parts list (fence metres, paving square metres, soil litres) as CSV. Proof: a printed page measured against its scale by script. Risk L.",
          4, "slice GP2-B is built in this suite"),
        L(f"{prefix}-P04", "opus", "high", f"{prefix}-P01, SCGP2-P03, SVGP2-P01",
          f"Plan into Garden_Planner_V2 slices GP2-F and GP2-G of {F} F3 for {client}, against the contract of SCGP2-P03 and the Server's SVGP2-P01: a photo, site plan or map picture as the background, set to scale by two points and their distance, faded and locked; curved edges; align, distribute, group; dimension lines that stay. {cap} Risk M.",
          5, "the batches of SVGP2-P01 are built"),
        L(f"{prefix}-P05", "opus", "high", f"{prefix}-P02, SCGP2-P03, SC2-P02",
          f"Plan into Garden_Planner_V2 slices GP2-H and GP2-I of {F} F3 for {client}: a year slider (each plant at its size in that year, from planting date and years to maturity) and a month slider (what blooms in its colour, what is harvested, which bed is free), fed by the reviewed plant file of SC2-P02; sun and shade for a date and hour and as hours of sun per spot, from the heights of trees, buildings, fences and hedges, the plan's north and the garden's latitude, with the shared vectors of SCGP2-P03; a plant that needs full sun in a spot with three hours is marked. Risk M.",
          5, "the plant file of SC2-P02 is reviewed and the vectors of SCGP2-P03 are built"),
        L(f"{prefix}-P06", "opus", "high", f"{prefix}-P04, SVGP2-P01",
          f"Plan into Garden_Planner_V2 slice GP2-J of {F} F3 for {client}: several plans for one garden (as it is, spring 2027), copy a plan, an example garden to start from; the second plan syncs like the first. Proof on the seeded stack with two clients. Risk M.",
          5, "the batches of SVGP2-P01 are built"),
    ]


LINES: dict[str, list[dict]] = {
    "PyApp": [
        Q("PY1-P07", 0), Q("PY1-P05", 0), Q("PY1-P04", 0), Q("PYGP1-P01", 0), Q("PY1-P06", 0), Q("PY1-P08", 0),
        Q("PYDM1-P02", 0),
        L("PYDM1-P03", "opus", "high", "-",
          f"Amend Design_Migration_V1: one batch that makes the capture of every page one command. Take the scripts of the master audit ({A}/tools/desktop_capture/: a generated library, the real MainWindow offscreen, 199 pictures in both themes at two sizes within minutes, no screen and no lock) into scripts/capture/, driven by a manifest of pages and states. A run writes a contact sheet, a manifest with hashes and, into the folder that the environment variable PLANTLIBRARY_EVIDENCE names, the full pictures ({A}/areas/03_folders.md FO-05). The capture rows of PYDM1-B57 to PYDM1-B59 and of PY1-B10 that only need a picture then name this command; a row that needs a real window stays as it is. Placed before PYDM1-B57. Risk M.",
          0),
        L("PY1-P09", "opus", "high", "-",
          f"Amend System_V1_Implementation and Design_Migration_V1 as decided in {RB} section 3 (R-1 to R-4 and R-20, taken under the operator's standing order to choose the recommended option: record each as a decision file marked for review and do not ask again). (1) No act of the operator gates a batch: the audio leg of PY-V1-DV-13 becomes its own row, owned by line PY1-O01; PY1-B10.2, PYDM1-B29 and PY1-B05 no longer require it; the Workspace's release readiness names it. (2) PY-DM-RTL-09 is proved on a generated library of the size of a real one; the operator's own library is never read and the row no longer waits for a copy. (3) PY-V1-DV-15 is closed: no Conductor instance is bound and none is planned. (4) The capture and walkthrough batches PYDM1-B57 to PYDM1-B59, PY1-B00 and PY1-B10 require the repair batches planned by PY1-P07, PY1-P05, PY1-P08 and PYDM1-P02, so that no picture is taken of a screen about to change. (5) The release rows get validations that are commands and PySide6 gets an upper bound ({A}/areas/01_unowned_findings.md U-PY-33, U-PY-34). (6) Re-enrich names at its button that plant text goes to an AI service when AI gap fill is on, and asks once per library; off by default as today (R-20). Risk M.",
          0),
        L("PY1-P10", "opus", "high", "PY1-P05",
          f"Amend System_V1_Implementation from {F} F1 slice F1-S1: the desktop uploads the user's own photos of a garden plant to the Server (intent, upload, complete; a queue that survives a restart; files named by id as D-1 of {QW} makes them) and shows the photos taken on the phone; no contract change. This reverses decision Q-C2-833 (a) for the user's own photos only ({RB} section 3, R-5): write the decision file, marked for review, and do not ask again. One batch after the batches of PY1-P05. Proof on the seeded stack with a real JPEG: taken on the desktop, read back through the API. Risk H.",
          0),
        L("PY1-P11", "opus", "high", "-",
          f"Amend System_V1_Implementation from {A}/areas/03_folders.md FO-08 and FO-09 and {A}/areas/04_harness.md HA-20: one batch that retires what the app no longer uses, by git mv into docs/archive/ with nothing deleted: backend/ with Dockerfile, docker-compose.yml and the one test that imports it; Documentation/; GUI/ except the two files the guide binds, which go to docs/guide/gui/; .docpipeline/ with run_docs_pipeline.sh; .vscode/DRIVER_*.ps1; scripts/harness/ except reclaim_scratch.py. The package list of pyproject.toml, the allowlist test, the guide and the hygiene declarations follow in the same commit. .claude/settings.local.json and .vscode/ leave the index and stay on disk. Placed after PY1-B05. Risk M.",
          1),
        L("PY1-P12", "opus", "high", "PY1-P06, SY1-P04",
          f"Create the package implementation/System_V2_Implementation with the prefix PY2 {NEW_PKG}. Its scope is the PyApp's share of the V2 program that Workspace line SY1-P04 writes down. First batches: slice F2-S1 of {F} (quality that tells the truth: unknown counts as missing, verified is per field, plausibility limits, the newest record of a provider wins, a refresh goes past the cache; sources {A}/areas/raw/05_code_pyapp_core.md PY-17, PY-19, PY-20). Their lines stand after the V1 lines. Risk M.",
          1),
        L("PYGP1-P02", "opus", "xhigh", "PYGP1-P01, SCGP1-P01",
          f"Create the package implementation/Garden_Planner_V2 with the prefix PYGP2 {NEW_PKG}. Plan slice GP2-A of {F} F3 for the desktop in two batches: a tool registry (one module per tool with press, move, release, preview, finish, options; today a tool touches about ten files in two classes of 2,000 lines; source {A}/areas/raw/05_code_garden_planner.md GP-30) and the object catalogue read from the one source that SharedContracts line SCGP1-P01 plans (GP-17, GP-18; tests check rules, never a count). Nothing a user sees changes: the 46 shared geometry cases, the recorded walkthroughs and the recorded run with 2,000 plants are the net and each row names them. The second batch requires the SharedContracts batch. Risk H.",
          2),
        L("PY2-P01", "opus", "high", "PY1-P12, SC2-P01",
          f"Plan into System_V2_Implementation the desktop's share of slices F1-S4 and F2-S2 of {F}: the reference pictures a user chose go up with author, licence and source through the regenerated client; care facts are pushed with their source and the confirmed flag; a correction made on another device arrives and wins over every provider from then on. Proof on the seeded stack: corrected on one client, read on the other with its source. Risk H.",
          3, "the batches of SC2-P01 are built (the regenerated client exists)"),
        L("PY2-P02", "opus", "high", "PY1-P12",
          f"Plan into System_V2_Implementation slice F2-S5 of {F}: Permapeople as a provider with its key in Settings and its data kept as a separate layer that can be dropped (share-alike), Trefle read at the right level, provider tests on recorded real responses, one small live contract check for the nightly. Risk M.",
          3, "the batches of PY1-P12 are built"),
        L("PY2-P03", "opus", "high", "PY1-P12",
          f"Plan into System_V2_Implementation the findings of priority P2 that no row owns: {A}/areas/raw/05_code_pyapp_core.md, {A}/areas/raw/05_code_pyapp_gui.md, {A}/screens/desktop/INDEX_desktop.md and the PyApp lines of {A}/areas/01_unowned_findings.md; grouped by module, {P2}. Also the label sheet of slice F4-S2 of {F}: a QR label per plant that the phone opens. Risk M.",
          4, "V1 is tagged in this suite"),
        *planner("PYGP2", "the desktop", "PYGP1-P02"),
    ],
    "Server": [
        L("SV1-P04", "opus", "high", "-",
          f"Amend System_V1_Implementation from {A}/areas/raw/05_code_server_contracts.md: (1) a test that validates every pull payload against the pinned SharedContracts schemas (SC-01, together with SharedContracts line SC1-P04) and the contract version reported from the pin (SC-04); (2) the production baseline can serve photos and check a Keycloak login (SV-09); (3) slice F6-S1 of {F}: the household Caddy serves the Dashboard's build on the API's host with a content security policy (WD-10), and the setup guide says that the phone needs HTTPS and how to get a trusted certificate at home (AN-07; {RB} section 3, R-9: the app stays strict, do not ask again); (4) scripts/harness/ goes to docs/archive/ by git mv except reclaim_scratch.py ({A}/areas/04_harness.md HA-20). Placed after SV1-B20. Risk M.",
          0),
        L("SV1-P05", "opus", "xhigh", "SC1-P05",
          f"Create the package implementation/System_V2_Implementation with the prefix SV2 {NEW_PKG}. Plan the Server's share of slices F1-S3, F1-S7 and F2-S2 of {F} against the contract of SharedContracts line SC1-P05: reference pictures of a species copied into the object store with author, licence and source (stored unasked only when CC0, public domain, CC BY or CC BY-SA; the licence is parsed per picture and never trusted from a filter); thumbnails in three widths made by the worker; routes to list a plant's photos, attach a reference picture, download for a profile shared with the garden, delete, choose the preview (SV-01, SV-11); signed addresses on the public base address; care facts writable with source and confirmed flag (SV-03); a seed with six real CC0 photos and their credit. Every row's proof meets PostgreSQL and a real object store. Risk H.",
          2),
        L("SVGP1-P01", "opus", "high", "SCGP1-P01",
          f"Create the package implementation/Garden_Planner_V2 with the prefix SVGP2 {NEW_PKG}. Plan the Server's share of slice GP2-A of {F} F3: element kinds are checked against the catalogue of SharedContracts line SCGP1-P01 instead of lists in code, and the Server's limits run the shared vectors. Nothing a user sees changes. Risk M.",
          2),
        L("SV2-P01", "opus", "high", "SV1-P05",
          f"Plan into System_V2_Implementation what phone and web need next ({F} F5-S5, F4-S4, F4-S6; source {A}/areas/raw/05_code_server_contracts.md SV-08): the members of a garden for its owner (list, add by e-mail, change role, remove) and a user created on the first valid bearer token; a care task created by push; a harvest event with an amount. Risk H.",
          3, "the batches of SV1-P05 are built"),
        L("SV2-P02", "opus", "high", "SV1-P05",
          f"Plan into System_V2_Implementation the findings of priority P2 that no row owns ({A}/areas/raw/05_code_server_contracts.md and the Server lines of {A}/areas/01_unowned_findings.md), {P2}; SV-22 as one upkeep batch. Risk M.",
          4, "V1 is tagged in this suite"),
        L("SVGP2-P01", "opus", "high", "SVGP1-P01, SCGP2-P03",
          f"Plan into Garden_Planner_V2 the Server's share of slices GP2-F, GP2-G and GP2-J of {F} F3 against SharedContracts line SCGP2-P03: a background picture of a plan through the media routes; props, curved vertices, groups and dimension lines on a shape; several plans for one garden with one primary, and their sync. Risk H.",
          4),
    ],
    "SharedContracts": [
        Q("SC1-P03", 0),
        L("SC1-P04", "opus", "high", "-",
          f"Amend System_V1_Implementation from {A}/areas/raw/05_code_server_contracts.md SC-01 to SC-03: the entity schemas describe what the Server sends (seven of seven pull payload types fail their schema today; decide per field, mostly the schema is wrong); the media contract names the real routes and the served fields; the untrue statements of SC-03 go and the pull answer gets has_more; a check validates recorded Server payloads against the schemas so that the two cannot part again (the Server's half is Server line SV1-P04). One or two batches. Risk M.",
          0),
        L("SC1-P05", "fable", "xhigh", "SC1-P04, SY1-P04",
          f"Create the package implementation/System_V2_Implementation with the prefix SC2 {NEW_PKG}. Plan the contract of slices F1-S2 and F2-S2 of {F}: plant_image with taken_at, caption, title, author, author_url, source_page_url, license_id, license_url, kind, organ and is_preview, and the date of the shot in the pull payload; a profile's care facts writable and synced, each with its source and a confirmed flag, a correction being a change like any other; examples and schema checks for both. The product decisions behind it are recorded by Workspace line SY1-P04 ({RB} section 3, R-5 to R-7): cite them and do not ask again. Fable, because a wrong sync contract costs three clients weeks. Risk H.",
          1),
        L("SCGP1-P01", "fable", "xhigh", "SY1-P04",
          f"Create the package implementation/Garden_Planner_V2 with the prefix SCGP2 {NEW_PKG}. Plan slice GP2-A of {F} F3: sync-contracts/plan_elements.json becomes the one source of the object catalogue (id, name, other names, category, default, smallest and largest size, ratio lock, layer, a scaling mode of stretch, tile, nine-slice or radial, optional properties); the manifest, the gallery fixture and the element sheet are generated from it; surface and line kinds become entries; the catalogue ships as its own versioned bundle apart from the design version ({RB} section 3, R-8, recorded by SY1-P04); the rules that both clients and the Server implement become shared vectors (resize of a rotated shape, overlap, re-homing, the Server's limits). Nothing a user sees changes. Fable, because this format sets the price of every later planner slice in four suites. Risk H.",
          1),
        L("SC2-P01", "opus", "high", "SV1-P05",
          f"Plan into System_V2_Implementation the contract step for the Server's picture and care-fact routes (Server line SV1-P05): export, diff, the regenerated clients, the list of consumers. Its batch requires the Server's batches. Risk M.",
          2),
        L("SC2-P02", "opus", "high", "SC1-P05",
          f"Plan into System_V2_Implementation slice F2-S4 of {F}: one reviewed data file for the 300 most common garden plants of Central Europe (bloom, sowing and harvest months, spacing, years to mature size, mature height and spread, toxicity for people with its source), its schema, and how each client reads it as the first source. Facts only, never copied sentences; every value names its source; the sources that may be stored are in {A}/areas/raw/07_research.md Part C. Batches of 50 plants on Fable; a second session checks a sample of 30 against two references each before the file counts as reviewed. Risk M.",
          2),
        L("SC2-P03", "opus", "high", "SV2-P01",
          f"Plan into System_V2_Implementation the contract step for Server line SV2-P01 (the members of a garden, a care task created by push, a harvest event with an amount): entities, export, diff, the regenerated clients. Risk M.",
          3),
        L("SCGP2-P01", "opus", "high", "SCGP1-P01",
          f"Plan into Garden_Planner_V2 the page contracts of slice GP2-B of {F} F3 (points 1, 3 and 4: the canvas-first planner on desktop and web) with their gallery pages, as one design step. Risk M.",
          2),
        L("SCGP2-P02", "opus", "high", "SCGP2-P01",
          f"Plan into Garden_Planner_V2 slice GP2-C of {F} F3 and the vectors of GP2-D: about 150 objects in 15 categories with their default sizes ({A}/areas/raw/07_research.md A.4), most of them parametric; batches of 20 drawings, each judged on a rendered sheet by the GUI reviewer agent before it lands; vectors for rows, grid and fill with a species' spacing. Risk M.",
          3, "the batches of SCGP1-P01 are built"),
        L("SCGP2-P03", "opus", "xhigh", "SCGP2-P01",
          f"Plan into Garden_Planner_V2 the contract of slices GP2-F, GP2-G, GP2-I and GP2-J of {F} F3: a plan's background picture with scale, offset, rotation and opacity; props, curved vertices, group_id and a dimension kind on plan_shape; several plans for one garden with one primary; a garden's latitude, typed by the user; vectors for the sun's position and a shadow's outline, checked against published tables for three latitudes. Risk H.",
          3, "the batches of SCGP1-P01 are built"),
    ],
    "Dashboard": [
        Q("WDM1-P02", 0),
        L("WDM1-P03", "opus", "high", "-",
          f"Amend Design_Migration_V1: one batch that makes the capture of every page one command. Take the scripts of the master audit ({A}/tools/web_capture/: the app against recorded fixtures, 187 pictures in both themes at three widths, no stack and no lock) into scripts/capture/, driven by a manifest of pages and states, with the axe check on every page. A run writes a contact sheet, a manifest with hashes and, into the folder that the environment variable PLANTLIBRARY_EVIDENCE names, the full pictures ({A}/areas/03_folders.md FO-05). The capture rows that only need a picture then name this command. Placed before WDM1-B36. Risk M.",
          0),
        L("WD1-P04", "opus", "high", "WD1-P03, SY1-P04",
          f"Create the package implementation/System_V2_Implementation with the prefix WD2 {NEW_PKG}. Plan slices F5-S1, F5-S2 and F5-S3 of {F} (source {A}/areas/raw/05_code_dashboard.md WD-22): tasks can be created, edited, deleted, filtered, and moved in the calendar, also by keyboard; planting date, a location's parent, sun and soil, tags and a favourite are shown and can be edited; work on several plants at once, CSV of the loaded lists, a print style. The API has all of it; of the contract only the page texts change. Their lines stand after the V1 lines. Risk M.",
          1),
        L("WGP1-P04", "opus", "xhigh", "WGP1-P03, SCGP1-P01",
          f"Create the package implementation/Garden_Planner_V2 with the prefix WGP2 {NEW_PKG}. Plan slice GP2-A of {F} F3 for the web in two batches: a tool registry (one module per tool; today the state machine and the canvas component carry every tool; source {A}/areas/raw/05_code_garden_planner.md GP-30) and the object catalogue read from the one source that SharedContracts line SCGP1-P01 plans (GP-17, GP-18; tests check rules, never a count). Nothing a user sees changes: the 46 shared geometry cases and the planner's live specs are the net and each row names them. The second batch requires the SharedContracts batch. Risk H.",
          2),
        L("WD2-P01", "opus", "high", "WD1-P04, SC2-P01",
          f"Plan into System_V2_Implementation slices F1-S6, F2-S3 (web) and F5-S4 of {F}: one PlantPicture component (fixed box, lazy, a drawn placeholder by growth habit instead of a grey square, the credit when large) on Plants as table and cards, the garden plant, the species page, Add plant and the planner's palette; Your photos with upload and the choice of the preview; the species page shows growth, safety and the twelve care months and hides an empty group; correct this fact. Risk M.",
          3, "the batches of SC2-P01 are built (the regenerated client exists)"),
        L("WD2-P02", "opus", "high", "WD1-P04, SC2-P03",
          f"Plan into System_V2_Implementation slice F5-S5 of {F}: the members of a garden in Settings, against the contract step SC2-P03. Risk M.",
          4, "the batches of SC2-P03 are built"),
        L("WD2-P03", "opus", "high", "WD1-P04",
          f"Plan into System_V2_Implementation the findings of priority P2 that no row owns ({A}/areas/raw/05_code_dashboard.md, {A}/screens/dashboard/INDEX_dashboard.md and the Dashboard lines of {A}/areas/01_unowned_findings.md), {P2}. Slice F5-S6 of {F} (phone width: the sidebar as a drawer, tables as cards) as its own batches after a design step in SharedContracts. Risk M.",
          4, "V1 is tagged in this suite"),
        *planner("WGP2", "the web", "WGP1-P04"),
    ],
    "AndroidApp": [
        Q("AN1-P02", 0), Q("AN1-P03", 0), Q("ADM1-P02", 0),
        L("ADM1-P03", "opus", "high", "AN1-P02",
          f"Amend Design_Migration_V1: one batch that makes a capture run on the emulator one command instead of a hundred turns ({A}/areas/01_process.md PR-08): a script that takes pages and states from a manifest, resets the fixture, drives the app and writes PNG, UI dump and logcat in the house naming, a contact sheet and a manifest with hashes; the full files go to the folder that the environment variable PLANTLIBRARY_EVIDENCE names ({A}/areas/03_folders.md FO-05). The emulator runs on the graphics card (H-7 of {QW}). Capture rows then name this command. Placed after the first batch of AN1-P02. Risk M.",
          0),
        L("AN1-P04", "opus", "high", "-",
          f"Amend System_V1_Implementation: the signed release build is made in the gate's real tier, installed on the emulator, and the smoke runs on it ({A}/areas/01_unowned_findings.md U-AN-08; {A}/areas/raw/05_code_android.md AN-23); a row for Gradle 9 (UB-03 of the unplanned backlog). Placed before AN1-B10. Risk M.",
          0),
        L("AN1-P05", "opus", "high", "AN1-P02, SY1-P04",
          f"Create the package implementation/System_V2_Implementation with the prefix AN2 {NEW_PKG}. Plan slices F4-S1 and F4-S5 of {F}: edit a plant on the phone (status, place, name, health, delete with undo; source {A}/areas/raw/05_code_android.md AN-10); Done and Snooze on the reminder itself, and a reminder inside quiet hours moves to their end instead of vanishing (AN-16); a tick on Water records a watering event, with undo ({RB} section 3, R-21: do not ask again). No contract change. Their lines stand after the V1 lines. Risk M.",
          1),
        L("AN2-P01", "opus", "high", "AN1-P05, SC2-P01",
          f"Plan into System_V2_Implementation slices F1-S5 and F2-S3 (phone) of {F}: one rule for the picture of a plant (the chosen photo, else the newest, else the species' reference picture, else a drawn placeholder by growth habit), Room version 4, pictures on the list, Today, Tasks, Add and on the plant page with the credit; the plant page shows growth, safety and the twelve care months, and a fact can be corrected. Proof on the emulator: reinstall, sign in, sync, the picture is there; airplane mode, it is still there. Risk H.",
          3, "the batches of SC2-P01 are built (the regenerated client exists)"),
        L("AN2-P02", "opus", "high", "AN2-P01",
          f"Plan into System_V2_Implementation slices F4-S2 and F4-S3 of {F}: a plant opens from a QR or NFC label through plantlibrary://plant/{{id}}; the photo timeline with the true dates and a then-and-now view. Risk M.",
          4, "the batches of AN2-P01 are built"),
        L("AN2-P03", "opus", "high", "AN1-P05, SC2-P03",
          f"Plan into System_V2_Implementation slices F4-S4 and F4-S6 of {F} against the contract step SC2-P03: own tasks with repeat; one tap for many plants (watered the whole bed), all event types, a harvest with its amount. Risk M.",
          4, "the batches of SC2-P03 are built"),
        L("AN2-P04", "opus", "high", "AN1-P05, SCGP1-P01",
          f"Plan into System_V2_Implementation slice GP2-K of {F} F3: a read-only map of the garden plan on the phone: tap a bed, see its plants, log care for all of them; from a plant, show it on the plan. Two tables, a Compose canvas, the catalogue bundle of SCGP1-P01. Editing stays on desktop and web ({RB} section 3, R-16). Risk M.",
          4, "the batches of SCGP1-P01 are built (the catalogue bundle exists)"),
        L("AN2-P05", "opus", "high", "AN1-P05",
          f"Plan into System_V2_Implementation the findings of priority P2 that no row owns ({A}/areas/raw/05_code_android.md and the AndroidApp lines of {A}/areas/01_unowned_findings.md), {P2}; the libraries of AN-25 as one upkeep batch; .idea/ leaves the index and stays on disk ({A}/areas/03_folders.md FO-09). Risk M.",
          4, "V1 is tagged in this suite"),
    ],
    "Workspace": [
        L("SY1-P03", "opus", "high", "-",
          f"Amend System_V1_Implementation ({F} section 8; {A}/areas/01_process.md PR-01): split the cross-client smoke of SY1-B04 into one scripted leg per client, which needs that client's lock and the stack and is run by a checked-in script, and one joint leg of at most twenty minutes with all four locks that checks only what the three legs cannot: the same record seen on three devices. Keep the row ids; move rows between SY1-B04 and the new batches; correct the requires of AN1-B10 and SY1-B07. The operator's acts (the listen of PY1-O01, the sign-offs) are required by the release readiness batch SY1-B05 only ({RB} section 3, R-1; do not ask again). Risk M.",
          0),
        L("SY1-P04", "opus", "high", "-",
          f"Record the product decisions of the master audit of 2026-12-24 as decision files of System_V1_Implementation, each marked as taken under the operator's standing order to choose the recommended option, for review: {RB} section 3, R-1 to R-21, with their reasons in {A}/PROPOSAL.md. Then create the package implementation/System_V2_Implementation with the prefix SY2 (scripts/gate.toml [records], the hygiene roots): its SCOPE.md is the V2 program, features F1 to F6 with their slices and the suite that owns each ({F}), the standing invariants, and the rule that V1 is released from a tag in each suite while V2 work goes on. It plans no batch. Risk M.",
          0),
    ],
}


def md(suite: str) -> str:
    out = []
    for item in LINES[suite]:
        when = f" Queue when: {item['when']}." if item["when"] else ""
        out.append(f"- **`{item['id']}`** (wave {item['wave']}).{when}\n\n  ```\n  {item['line']}\n  ```")
    return "\n".join(out)


def check() -> int:
    problems = []
    today = {name: suites.packages(ROOT / repo) for name, repo in SUITES.items()}
    queues = {name: (ROOT / repo / suites.QUEUE).read_text(encoding="utf-8") for name, repo in SUITES.items()}
    old = {name: suites.parse_queue(name, queues[name], today[name]) for name in SUITES}
    old_ids = {line.id: name for name, lines in old.items() for line in lines}
    new_ids: dict[str, tuple[str, int]] = {}
    counts = {"already queued": 0, "today's parser": 0, "after their package exists": 0}
    for name, items in LINES.items():
        extended = dict(today[name])
        for prefix, (owner, package, _by) in NEW_PREFIXES.items():
            if owner == name:
                extended[prefix] = f"implementation/{package}"
        for item in items:
            ident = item["id"]
            if "|" in item["line"].split("|", 8)[8].rstrip("|").rstrip().rstrip("|"):
                problems.append(f"{ident}: a | in the note")
            if ident in old_ids:
                counts["already queued"] += 1
                continue
            prefix = ident.rsplit("-", 1)[0]
            table = today[name] if prefix in today[name] else extended
            try:
                parsed = suites.parse_queue(name, queues[name] + "\n" + item["line"] + "\n", table)
            except suites.QueueError as error:
                problems.append(f"{ident}: {error}")
                continue
            line = parsed[-1]
            assert line.id == ident and line.kind == "plan", ident
            counts["today's parser" if prefix in today[name] else "after their package exists"] += 1
            if prefix not in today[name]:
                by = NEW_PREFIXES[prefix][2]
                if by not in new_ids and by not in old_ids:
                    problems.append(f"{ident}: its package is created by {by}, which stands later or nowhere")
            if ident in new_ids:
                problems.append(f"{ident} stands twice")
            new_ids[ident] = (name, item["wave"])
            for req in line.requires:
                if req in old_ids:
                    continue
                if req not in {i["id"] for its in LINES.values() for i in its}:
                    problems.append(f"{ident}: requires {req}, which no queue and no line here has")
    waves = {i["id"]: i["wave"] for its in LINES.values() for i in its}
    for name, items in LINES.items():
        for item in items:
            cells = suites.split_cells(item["line"])
            for req in suites._names(cells[6]):
                if req in waves and waves[req] > item["wave"]:
                    problems.append(f"{item['id']} (wave {item['wave']}) requires {req} of wave {waves[req]}")
            if len(cells[7]) > 1500:
                problems.append(f"{item['id']}: note of {len(cells[7])} characters")
    total = sum(len(v) for v in LINES.values())
    print(f"{total} lines; {counts}; longest note {max(len(suites.split_cells(i['line'])[7]) for v in LINES.values() for i in v)}")
    for name, items in LINES.items():
        print(f"  {name}: " + ", ".join(f"{i['id']}/{i['wave']}" for i in items))
    for p in problems:
        print("PROBLEM", p)
    return 1 if problems else 0


if __name__ == "__main__":
    if sys.argv[1:] == ["emit"]:
        for suite in LINES:
            print(f"### {suite}\n\n{md(suite)}\n")
    else:
        sys.exit(check())
