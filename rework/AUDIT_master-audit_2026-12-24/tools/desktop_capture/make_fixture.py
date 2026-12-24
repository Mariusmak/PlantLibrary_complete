"""Build the 'representative' and 'empty' libraries through the app's own repositories.

usage: python -B make_fixture.py representative|empty
"""
from __future__ import annotations

import json
import shutil
import sys
from datetime import UTC, date, datetime, timedelta

from _common import SCRATCH, isolate

KIND = sys.argv[1]
DATA = SCRATCH / "data" / KIND
if DATA.exists():
    shutil.rmtree(DATA)
isolate(DATA)

from sqlalchemy import select

from app.db.migration_runner import run_migrations
from app.db.seed import seed_reference_data
from app.db.session import get_session, init_engine

run_migrations()
init_engine()
seed_reference_data()
from app.services.settings_service import SettingsService

SettingsService().set("theme", "light")
if KIND == "empty":
    print("empty library ready")
    raise SystemExit

from app.db.models.garden import GardenLocation, PlantInstance
from app.db.models.meta import Tags
from app.db.models.provenance import DataSource
from app.db.models.sync import SyncConflict
from app.db.repositories import (
    ImageRepo,
    InstanceRepo,
    LocationRepo,
    ProfileRepo,
    SourceRepo,
    TaskRepo,
)
from app.db.repositories.plan_repo import RecordChange, Ref
from app.dto.providers import *  # noqa: F403
from app.services.care_schedule_generation_service import CareScheduleGenerationService
from app.services.confidence_service import ConfidenceEngine
from app.services.garden_plan_service import GardenPlanService
from app.services.image_service import ImageService
from app.services.plant_creation_service import PlantCreationService
from app.services.tag_service import TagService

TODAY = date.today()
NOW = datetime.now(UTC).replace(tzinfo=None)
D = timedelta
profiles, instances, locations = ProfileRepo(), InstanceRepo(), LocationRepo()
tasks, sources, images = TaskRepo(), SourceRepo(), ImageRepo()

# ---- tags -----------------------------------------------------------------------------
tag_service = TagService()
for name, colour in (("Heirloom", "#B45309"), ("From grandmother", "#7C3AED"),
                     ("Propagate next spring", "#0E7490")):
    tag_service.create_tag(name, color=colour, category="custom")
with get_session() as s:
    TAG = {t.tag_name: t.id for t in s.scalars(select(Tags))}
    SRC = {d.source_code: d.id for d in s.scalars(select(DataSource))}
print("sources", sorted(SRC))

LONG_NAME = "Beefsteak tomato in the big blue container next to the rain barrel"
LONG_TEXT = (
    "Bought as a small plug plant at the autumn plant fair and moved twice since. It sulked "
    "for the whole first season, then put on almost a metre of growth in six weeks once it "
    "was out of the wind. Keep the root run cool with a flat stone, water at the base only, "
    "and never prune into old wood after the end of August. The label from the nursery says "
    "one thing about hardiness and two books say another, so fleece is ready in the shed from "
    "the first forecast below minus five. "
)
RICH = dict(
    watering_notes="Water deeply once a week in dry spells; let the top 3 cm dry out first.",
    pruning_notes="Cut back by a third directly after flowering, never into old wood.",
    fertilizer_notes="One light feed in April. Too much nitrogen gives soft growth.",
    overwintering_notes="Hardy in the open ground; wrap containers from December.",
    sun_notes="At least six hours of direct sun for good flowering.",
)
# name, scientific, family, habit, cycle, sun, water, ph, textures, bloom, height, spread, zones, conf, level
P = [
 ("Lavender", "Lavandula angustifolia", "Lamiaceae", "shrub", "perennial", "full_sun", "low", "neutral", ["sandy", "well_drained"], [6, 7, 8], (40, 60), (45, 60), ("5", "9"), "high", 3),
 ("Rosemary", "Salvia rosmarinus", "Lamiaceae", "shrub", "perennial", "full_sun", "low", "neutral", ["sandy", "well_drained"], [3, 4, 5], (60, 150), (60, 120), ("7", "10"), "high", 3),
 (LONG_NAME, "Solanum lycopersicum var. grandifolium 'Coeur de Boeuf Ameliore'", "Solanaceae", "annual", "annual", "full_sun", "high", "slightly_acidic", ["loamy"], [6, 7, 8, 9], (120, 200), (45, 60), ("10", "11"), "medium", 3),
 ("Christmas rose", "Helleborus niger", "Ranunculaceae", "perennial", "perennial", "part_shade", "medium", "slightly_alkaline", ["loamy", "chalky"], [12, 1, 2, 3], (25, 30), (30, 45), ("3", "8"), "high", 3),
 ("Winter jasmine", "Jasminum nudiflorum", "Oleaceae", "climber", "perennial", "part_sun", "medium", "broad_range", ["loamy"], [12, 1, 2], (200, 300), (150, 250), ("6", "9"), "medium", 2),
 ("Witch hazel", "Hamamelis x intermedia 'Pallida'", "Hamamelidaceae", "shrub", "perennial", "part_sun", "medium", "slightly_acidic", ["moist_but_well_drained"], [12, 1, 2], (250, 400), (250, 400), ("5", "9"), "medium", 2),
 ("Hosta 'Halcyon'", "Hosta 'Halcyon'", "Asparagaceae", "perennial", "perennial", "full_shade", "high", "slightly_acidic", ["loamy", "moist_but_well_drained"], [7, 8], (35, 45), (60, 90), ("3", "9"), "high", 2),
 ("Tulip 'Queen of Night'", "Tulipa gesneriana 'Queen of Night'", "Liliaceae", "bulb", "perennial", "full_sun", "low", "neutral", ["well_drained"], [5], (50, 60), (10, 15), ("3", "8"), "high", 2),
 ("Climbing rose 'New Dawn'", "Rosa 'New Dawn'", "Rosaceae", "climber", "perennial", "full_sun", "medium", "slightly_acidic", ["loamy", "clay"], [6, 7, 8, 9], (300, 500), (200, 300), ("5", "9"), "verified_by_user", 3),
 ("Basil", "Ocimum basilicum", "Lamiaceae", "annual", "annual", "full_sun", "medium", "neutral", ["loamy"], [7, 8], (20, 60), (20, 30), ("10", "11"), "high", 2),
 ("Chives", "Allium schoenoprasum", "Amaryllidaceae", "perennial", "perennial", "full_sun", "medium", "neutral", ["loamy"], [5, 6], (25, 40), (20, 30), ("3", "9"), "medium", 2),
 ("Common sage", "Salvia officinalis", "Lamiaceae", "shrub", "perennial", "full_sun", "low", "neutral", ["sandy"], [6, 7], (40, 70), (60, 90), ("5", "8"), "medium", 2),
 ("Courgette 'Black Beauty'", "Cucurbita pepo 'Black Beauty'", "Cucurbitaceae", "annual", "annual", "full_sun", "high", "neutral", ["loamy"], [6, 7, 8], (50, 70), (90, 120), ("9", "11"), "medium", 2),
 ("Runner bean 'Scarlet Emperor'", "Phaseolus coccineus 'Scarlet Emperor'", "Fabaceae", "climber", "annual", "full_sun", "high", "neutral", ["loamy"], [6, 7, 8], (200, 300), (25, 30), ("9", "11"), "medium", 2),
 ("Strawberry 'Mara des Bois'", "Fragaria x ananassa 'Mara des Bois'", "Rosaceae", "perennial", "perennial", "full_sun", "medium", "slightly_acidic", ["loamy"], [5, 6, 7, 8, 9], (15, 20), (30, 40), ("4", "8"), "high", 2),
 ("Apple 'Boskoop'", "Malus domestica 'Boskoop'", "Rosaceae", "tree", "perennial", "full_sun", "medium", "neutral", ["loamy", "clay"], [4, 5], (400, 700), (400, 600), ("4", "8"), "high", 2),
 ("Japanese maple", "Acer palmatum", "Sapindaceae", "tree", "perennial", "part_shade", "medium", "slightly_acidic", ["moist_but_well_drained"], [4], (300, 600), (300, 500), ("5", "8"), "medium", 1),
 ("Hydrangea 'Annabelle'", "Hydrangea arborescens 'Annabelle'", "Hydrangeaceae", "shrub", "perennial", "part_shade", "high", "slightly_acidic", ["moist_but_well_drained"], [7, 8, 9], (100, 150), (120, 150), ("3", "9"), "high", 2),
 ("Purple coneflower", "Echinacea purpurea", "Asteraceae", "perennial", "perennial", "full_sun", "low", "neutral", ["loamy"], [7, 8, 9], (60, 100), (40, 50), ("3", "9"), "high", 2),
 ("Feather reed grass", "Calamagrostis x acutiflora 'Karl Foerster'", "Poaceae", "grass", "perennial", "full_sun", "medium", "broad_range", ["clay", "loamy"], [6, 7, 8], (120, 180), (45, 60), ("4", "9"), "medium", 1),
 ("Male fern", "Dryopteris filix-mas", "Dryopteridaceae", "fern", "perennial", "full_shade", "medium", "slightly_acidic", ["loamy"], [], (60, 120), (60, 100), ("4", "8"), "medium", 1),
 ("White water lily", "Nymphaea alba", "Nymphaeaceae", "aquatic", "perennial", "full_sun", "aquatic", "neutral", ["clay"], [6, 7, 8, 9], (10, 20), (100, 170), ("4", "10"), "medium", 1),
 ("Houseleek", "Sempervivum tectorum", "Crassulaceae", "succulent", "perennial", "full_sun", "very_low", "neutral", ["sandy"], [6, 7], (5, 15), (15, 30), ("3", "8"), "low", 1),
 ("Foxglove", "Digitalis purpurea", "Plantaginaceae", "biennial", "biennial", "part_shade", "medium", "slightly_acidic", ["loamy"], [5, 6, 7], (100, 180), (30, 45), ("4", "9"), "medium", 1),
 ("Snowdrop", "Galanthus nivalis", "Amaryllidaceae", "bulb", "perennial", "part_shade", "medium", "neutral", ["loamy"], [1, 2, 3], (8, 15), (5, 8), ("3", "8"), "medium", 1),
 # sparse on purpose
 ("Unknown sedum from the market", None, None, None, None, "unknown", "unknown", "unknown", [], [], None, None, None, "low", 0),
 ("Pink thing by the gate", None, None, None, None, "unknown", "unknown", "unknown", [], [6], None, None, None, "low", 0),
 ("Mint", "Mentha", "Lamiaceae", "perennial", None, "part_sun", "high", "unknown", [], [], None, None, None, "low", 0),
 ("Donaudampfschifffahrtsgesellschaftsrosenstrauch vom Nachbarn", "Rosa sp.", "Rosaceae", "shrub", None, "unknown", "unknown", "unknown", [], [], None, None, None, "low", 0),
 ("Fig", "Ficus carica", "Moraceae", "tree", "perennial", "full_sun", "low", "neutral", ["loamy"], [], (300, 600), (300, 500), ("7", "11"), "low", 1),
 ("Bleeding heart", "Lamprocapnos spectabilis", "Papaveraceae", "perennial", "perennial", "part_shade", "medium", "neutral", ["loamy"], [4, 5, 6], (60, 80), (45, 60), ("3", "9"), "medium", 1),
 ("Box ball", "Buxus sempervirens", "Buxaceae", "shrub", "perennial", "part_shade", "medium", "slightly_alkaline", ["chalky"], [4], (60, 100), (60, 100), ("5", "9"), "medium", 1),
]
PID: dict[str, int] = {}
TAG_CHOICE = {"Lavender": ["Fragrant", "Bee-friendly", "Drought-tolerant", "Low-maintenance", "Propagate next spring"],
              "Rosemary": ["Edible", "Fragrant", "Drought-tolerant"], LONG_NAME: ["Edible", "Heirloom", "Container suitable"],
              "Christmas rose": ["From grandmother"], "Basil": ["Edible", "Container suitable"],
              "Unknown sedum from the market": ["Needs review"], "Climbing rose 'New Dawn'": ["Fragrant", "Favourite", "From grandmother"]}
for (name, sci, family, habit, cycle, sun, water, ph, textures, bloom, height, spread, zones, conf, level) in P:
    taxon = profiles.create_taxon(
        scientific_name=sci, canonical_name=sci, family=family,
        identification_status="verified" if level > 1 else "matched" if sci else "user_entered",
        names=[{"name": name, "name_type": "common", "language_code": "en", "is_preferred": True}],
    )
    f: dict = {}
    if habit: f["growth_habit"] = habit
    if cycle: f["life_cycle"] = cycle
    if height: f |= {"mature_height_min_cm": height[0], "mature_height_max_cm": height[1]}
    if spread: f |= {"mature_spread_min_cm": spread[0], "mature_spread_max_cm": spread[1]}
    if zones: f |= {"hardiness_zone_min": zones[0], "hardiness_zone_max": zones[1]}
    if bloom: f |= {"bloom_start_month": bloom[0], "bloom_end_month": bloom[-1]}
    if level >= 2:
        f |= dict(care_difficulty="easy" if water in ("low", "very_low") else "moderate", growth_rate="moderate",
                  native_region="Mediterranean basin" if family == "Lamiaceae" else "Europe and western Asia",
                  profile_summary=f"{name} is a dependable garden plant grown for its flowers, foliage or crop. It settles in quickly in the right soil and rewards one good cut a year.",
                  is_edible=name in (LONG_NAME, "Rosemary", "Basil", "Chives", "Common sage") or "bean" in name or "Apple" in name or "Straw" in name or "Courg" in name,
                  is_evergreen=habit == "shrub", toxicity="toxic" if name in ("Christmas rose",) or "Tulip" in name else "non_toxic",
                  attracts_pollinators=True, watering_frequency_days=14 if water == "low" else 4, soil_drainage="well drained",
                  soil_ph_min=6.0, soil_ph_max=7.5, spacing_cm=(spread or (30, 30))[0], sun_hours_min=6, sun_hours_max=10)
    if level >= 3:
        f |= RICH | dict(fragrance="strong", fragrance_description="Sweet and resinous, strongest on warm evenings",
                  flower_colors="violet, blue", foliage_color="grey-green", drought_tolerant=water == "low", waterlogging_tolerant=False,
                  attracts_butterflies=True, attracts_birds=False, container_suitable=True, indoor_suitable=False,
                  fertilizer_needs="low", fertilizer_npk="5-10-10", temperature_min_c=-20.0, humidity_preference="low to average",
                  wildlife_value="High: long nectar season", active_growth_period="spring to autumn", is_medicinal=True, is_invasive=False,
                  special_requirements="Sharp drainage in winter matters more than cold.",
                  toxicity_notes="Safe for people; large amounts can upset cats and dogs.")
    if name == LONG_NAME:
        f |= dict(profile_summary=LONG_TEXT * 2, watering_notes=LONG_TEXT, native_region="Western South America (Peru, Ecuador), domesticated in Mexico and Central America")
    if conf in ("high", "medium") and level > 1:
        f["last_enriched_at"] = NOW - D(days=3 if conf == "high" else 75)
    pid = profiles.create_profile(taxon_id=taxon, display_name=name, sun_requirement=sun, water_requirement=water,
        soil_ph_category=ph, data_confidence=conf, soil_textures=textures or None, bloom_months=bloom or None,
        propagation_method_codes=["seed", "stem_cutting", "division"][: level] or None,
        tag_ids=[TAG[t] for t in TAG_CHOICE.get(name, [])] or None, **f)
    PID[name] = pid

creation = PlantCreationService()
creation.apply_pest_disease_suggestion(PID["Lavender"], PestDiseaseSuggestion(source_code="perenual", source_record_id=None, items=[  # noqa: F405
    {"name": "Rosemary beetle", "type": "pest", "severity": "minor", "symptoms": "Chewed leaf tips, metallic striped beetles", "treatment": "Pick off by hand", "prevention": "Check in late summer", "organic_solution": "Shake onto a sheet"},
    {"name": "Root rot (Phytophthora)", "type": "disease", "severity": "serious", "symptoms": "Whole stems wilt and turn brown from the base in wet soil", "treatment": "Remove and discard the plant", "prevention": "Sharp drainage"}]))
creation.apply_companion_suggestions(PID["Lavender"], CompanionSuggestion(source_code="openfarm", source_record_id=None, beneficial_names=["Climbing rose 'New Dawn'", "Common sage", "Thyme"], harmful_names=["Mint"]))  # noqa: F405
creation.apply_harvest_suggestion(PID[LONG_NAME], HarvestInfoSuggestion(source_code="openfarm", source_record_id=None, harvestable_parts=["fruit"], harvest_start_month=7, harvest_end_month=10, days_to_maturity=85))  # noqa: F405
for name in ("Lavender", "Rosemary", LONG_NAME, "Christmas rose", "Climbing rose 'New Dawn'", "Basil", "Apple 'Boskoop'"):
    CareScheduleGenerationService().generate_for_profile(PID[name])

# ---- locations and the garden plan --------------------------------------------------
service = GardenPlanService()
def go(*changes): return service.apply_gesture(list(changes), reload=False).created
PLAN = go(RecordChange("garden_plan", "create", fields={"name": "Home garden", "width_m": 20.0, "depth_m": 12.0, "grid_step_m": 0.5}, key="plan"))["plan"]
L: dict[str, int] = {}
def loc(name, kind, parent=None, **f):
    L[name] = locations.create_location(name=name, location_type=kind, parent_location_id=L.get(parent), **f)
loc("Home garden", "garden", sort_order=1, description="Everything behind the house")
def area(name, centre, size, kind, z=0, parent="Home garden", rot=None, **f):
    shape = {"garden_plan_id": PLAN, "kind": "area", "geometry": "rect", "x_m": centre[0], "y_m": centre[1], "width_m": size[0], "depth_m": size[1], "surface_kind": kind, "z_index": z, "garden_location_id": Ref("loc")}
    if rot: shape["rotation_deg"] = rot
    L[name] = go(RecordChange("garden_location", "create", fields={"name": name, "location_type": {"lawn": "lawn"}.get(kind, "bed"), "parent_location_id": L[parent], **f}, key="loc"),
                 RecordChange("plan_shape", "create", fields=shape))["loc"]
area("South border", (5, 10.4), (9, 2.4), "bed", sun_exposure="full_sun", soil_texture="loamy", soil_ph="neutral", notes="Warm wall behind, dries out fast in July.")
area("Herb corner", (2.2, 10.4), (2.6, 1.6), "raised_bed", 1, parent="South border", sun_exposure="full_sun", soil_texture="sandy")
area("Lawn", (9.5, 5.6), (9, 5), "lawn")
area("Vegetable patch", (17, 8.6), (4.4, 5), "soil", sun_exposure="full_sun")
area("Shade bed under the old apple tree", (3, 3.2), (4.4, 4), "mulch", sun_exposure="full_shade")
area("Pond", (15.6, 2.4), (4, 2.6), "water")
loc("Terrace", "patio", "Home garden", sun_exposure="part_sun")
loc("Balcony", "balcony", None, sort_order=2, sun_exposure="part_sun")
def shape(**f): go(RecordChange("plan_shape", "create", fields={"garden_plan_id": PLAN, **f}))
shape(kind="surface", geometry="rect", surface_kind="paving", x_m=10, y_m=1.4, width_m=6, depth_m=2.2, z_index=2)
shape(kind="surface", geometry="rect", surface_kind="gravel", x_m=12.0, y_m=10.4, width_m=3.4, depth_m=2.4, z_index=2)
shape(kind="line", geometry="polyline", line_kind="fence", x_m=0.2, y_m=0.2, points=[[0, 0], [19.6, 0]], z_index=7)
shape(kind="line", geometry="polyline", line_kind="hedge", x_m=0.4, y_m=11.8, points=[[0, 0], [10, 0]], z_index=7)
shape(kind="line", geometry="polyline", line_kind="path", x_m=10, y_m=2.6, points=[[0, 0], [0.4, 2.5], [2.5, 4.5], [4, 6]], z_index=6)
for sid, x, y, w, d in (("shed", 18.4, 5.0, 2.4, 1.6), ("bench", 9.0, 1.0, 1.6, 0.6), ("table-chairs", 11.4, 1.5, 1.6, 1.4), ("rain-barrel", 14.4, 11.3, 0.6, 0.6),
                        ("compost-bin", 19.2, 11.4, 1.0, 1.0), ("bird-bath", 7.0, 4.6, 0.6, 0.6), ("boulder", 13.4, 3.6, 1.0, 0.8), ("greenhouse", 12.4, 10.4, 2.6, 1.8)):
    shape(kind="symbol", geometry="rect", symbol_id=sid, x_m=x, y_m=y, width_m=w, depth_m=d, z_index=8)
shape(kind="label", geometry="point", text="Garden gate", x_m=1.6, y_m=0.8, z_index=9)

# ---- plants --------------------------------------------------------------------------
I: dict[str, int] = {}
def plant(key, profile, location, at=None, status="planted", custom=None, qty=1, days=240, **f):
    fields = {"plant_profile_id": PID[profile], "garden_location_id": L.get(location), "quantity": qty, "current_status": status,
              "custom_name": custom, "planting_date": TODAY - D(days=days) if days else None}
    if "health_status" in f: fields["health_status"] = f.pop("health_status")
    if at: fields |= {"garden_plan_id": PLAN, "position_x": at[0], "position_y": at[1]}
    I[key] = go(RecordChange("plant_instance", "create", fields=fields, key="p"))["p"]
    if f: instances.update_instance(I[key], **f)
plant("lav1", "Lavender", "South border", (4.6, 10.6), "established", days=980, health_status="good", source_supplier="Nursery at the mill", purchase_price=6.5, currency="EUR", is_favorite=True, personal_notes=LONG_TEXT)
plant("lav2", "Lavender", "South border", (5.4, 10.6), "established", days=980, health_status="fair")
plant("lav3", "Lavender", "South border", (6.2, 10.7), "planned", days=None)
plant("rose", "Climbing rose 'New Dawn'", "South border", (8.6, 11.0), "established", days=2100, health_status="excellent", custom="Grandmother's rose")
plant("cone", "Purple coneflower", "South border", (7.2, 10.2), qty=3)
plant("reed", "Feather reed grass", "South border", (7.9, 10.0))
plant("tulip", "Tulip 'Queen of Night'", "South border", (6.7, 11.1), "dormant", qty=25, days=60)
plant("rosem", "Rosemary", "Herb corner", (1.6, 10.6), "established", days=700, custom="Kitchen rosemary", health_status="good")
plant("basil", "Basil", "Herb corner", (2.2, 10.0), "dead", days=200)
plant("chives", "Chives", "Herb corner", (2.9, 10.7), qty=4)
plant("sage", "Common sage", "Herb corner", (2.2, 10.9), days=500)
plant("hosta", "Hosta 'Halcyon'", "Shade bed under the old apple tree", (1.8, 2.6), "dormant", qty=2, days=900)
plant("fern", "Male fern", "Shade bed under the old apple tree", (4.4, 2.4), days=900)
plant("apple", "Apple 'Boskoop'", "Shade bed under the old apple tree", (3.0, 3.6), "established", days=9000)
plant("hell", "Christmas rose", "Shade bed under the old apple tree", (3.6, 1.8), "established", days=1200, health_status="excellent", custom="Christmas rose from the churchyard sale, white with pink edges")
plant("snow", "Snowdrop", "Shade bed under the old apple tree", (2.4, 1.8), "dormant", qty=60, days=1500)
plant("tom", LONG_NAME, "Vegetable patch", (15.8, 7.0), "planned", days=None, custom="Beefsteak tomato in the big blue container next to the rain barrel, second sowing")
plant("cour", "Courgette 'Black Beauty'", "Vegetable patch", (17.6, 7.4), "removed", days=220)
plant("bean", "Runner bean 'Scarlet Emperor'", "Vegetable patch", (16.0, 9.6), qty=12, days=210)
plant("straw", "Strawberry 'Mara des Bois'", "Vegetable patch", (18.2, 9.8), qty=18, days=600)
plant("lily", "White water lily", "Pond", (15.4, 2.4), days=800)
plant("maple", "Japanese maple", "Lawn", (6.4, 6.8), days=1800)
plant("hyd", "Hydrangea 'Annabelle'", "Terrace", None, days=400)
plant("fig", "Fig", "Terrace", None, custom="Fig in the terracotta pot", days=300)
plant("jas", "Winter jasmine", "Balcony", None, days=700, health_status="good")
plant("house", "Houseleek", "Balcony", None, qty=6)
plant("sedum", "Unknown sedum from the market", "Balcony", None, days=None)
plant("pink", "Pink thing by the gate", None, None, days=None)
plant("mint", "Mint", None, None)
plant("dampf", "Donaudampfschifffahrtsgesellschaftsrosenstrauch vom Nachbarn", None, None)
instances.update_instance(I["lav1"], tag_ids=[TAG["Favourite"], TAG["Propagate next spring"]])

# ---- tasks, events, notes -------------------------------------------------------------
def task(key, kind, title, offset, prio="normal", status="open", **f):
    return tasks.create_task(plant_instance_id=I[key], task_type=kind, title=title, due_date=TODAY + D(days=offset), priority=prio, status=status, created_from_profile=False, **f)
first = 1 - TODAY.day
task("jas", "water", "Water the winter jasmine in its pot", -9, "high")
task("fig", "winter_protection", "Wrap the fig pot in fleece", -5, "urgent", description="Two layers, and lift the pot off the cold slabs.")
task("rose", "prune", "Tie in the long shoots of grandmother's rose before the next storm", -3)
task("apple", "inspect_pests", "Check the grease band on the apple", -2)
task("rosem", "water", "Water the rosemary", -1, "low")
for k, kind, t in (("hell", "inspect_pests", "Remove spotted leaves from the Christmas rose"), ("house", "custom", "Move the houseleeks under the roof"), ("hyd", "water", "Water the hydrangea"), ("tulip", "custom", "Cover the tulip bed against voles"), ("lav1", "custom", "Order gravel for the lavender")):
    task(k, kind, t, 0, "high" if k == "hell" else "normal")
for i, (k, kind, t) in enumerate((("lav1", "prune", "Shape the lavender"), ("apple", "prune", "Winter prune of the apple"), ("tom", "sow", "Sow the beefsteak tomatoes on the windowsill"), ("straw", "fertilize", "Feed the strawberries"), ("bean", "sow", "Sow runner beans"), ("rose", "prune", "Main prune of the rose"), ("hyd", "prune", "Cut the hydrangea back"))):
    task(k, kind, t, (2, 5, 40, 80, 130, 65, 70)[i])
for off, k, kind, t in ((-20, "jas", "water", "Water the jasmine"), (-14, "rosem", "water", "Water the rosemary"), (-12, "snow", "custom", "Mulch the snowdrops")):
    tid = task(k, kind, t, off)
    tasks.complete_task(tid)
tasks.snooze_task(task("chives", "harvest", "Pot up chives for the kitchen", -4), TODAY + D(days=6))
tasks.cancel_task(task("cour", "harvest", "Harvest courgettes", -90))
for off, kind, title, body in ((-980, "planted", "Planted out", "Three plants, 40 cm apart."), (-500, "pruned", "Cut back after flowering", None), (-190, "bloom_observed", "First flowers open", "Earlier than last year"),
                               (-160, "harvested", "Cut two bunches for drying", None), (-150, "pruned", "Cut back by a third", None), (-60, "mulched", "Fresh gravel mulch", "About 2 cm"), (-8, "watered", "Watered", None)):
    tasks.create_event(plant_instance_id=I["lav1"], event_type=kind, event_date=NOW + D(days=off), title=title, description=body, **({"quantity": 2.0, "unit": "bunches"} if kind == "harvested" else {}))
tasks.create_event(plant_instance_id=I["straw"], event_type="harvested", event_date=NOW - D(days=170), title="First bowl", quantity=1.2, unit="kg")
tasks.create_note(plant_instance_id=I["lav1"], note_date=NOW - D(days=30), title="Winter wet", body=LONG_TEXT)
tasks.create_note(plant_instance_id=I["lav1"], note_date=NOW - D(days=400), title=None, body="Bees all over it from the first week of June.")
tasks.create_note(plant_instance_id=I["tom"], note_date=NOW - D(days=100), title="Seed saved from the three largest fruits of the plant that stood next to the rain barrel all summer", body=LONG_TEXT * 3)

# ---- images (local placeholders through ImageService) -------------------------------
from PIL import Image, ImageDraw
PNG = SCRATCH / "placeholders"
PNG.mkdir(exist_ok=True)
service_img = ImageService()
COLOURS = {"Lavender": ("#8E7CC3", "#5B7F4E"), "Rosemary": ("#6D8BC9", "#4C6B45"), LONG_NAME: ("#C93A2B", "#4F7D3A"), "Christmas rose": ("#F2EDE4", "#3E6B4B"), "Winter jasmine": ("#F2C230", "#5A7A3A"),
           "Climbing rose 'New Dawn'": ("#EDB6C1", "#416B3E"), "Tulip 'Queen of Night'": ("#4B1F3F", "#6D8F5A"), "Hosta 'Halcyon'": ("#7F9FA8", "#53777F"), "Basil": ("#5E9E3E", "#3F7A2B"),
           "Apple 'Boskoop'": ("#B5532A", "#6B8F3E"), "Purple coneflower": ("#C25B94", "#5D7F3F"), "Strawberry 'Mara des Bois'": ("#D32F3B", "#4F8A3A"), "Snowdrop": ("#F7F9F5", "#6E9A5B"), "White water lily": ("#F4F0EA", "#2F6E63"),
           "Hydrangea 'Annabelle'": ("#E6EBD9", "#5E8A4C"), "Japanese maple": ("#A3301F", "#6B2A1C")}
import random
random.seed(7)
def picture(name, colours, n, size):
    im = Image.new("RGB", size, colours[1])
    draw = ImageDraw.Draw(im)
    for _ in range(70):
        x, y, r = random.randrange(size[0]), random.randrange(size[1]), random.randrange(18, 90)
        draw.ellipse((x - r, y - r, x + r, y + r), fill=colours[random.randrange(4) == 0])
    path = PNG / f"{''.join(c for c in name if c.isalnum())[:24]}_{n}.png"
    im.save(path)
    return path
attached = 0
for name, colours in COLOURS.items():
    for n in range(4 if name == "Lavender" else 1):
        service_img.add_profile_photo(picture(name, colours, n, (1200, 900) if n % 2 == 0 else (800, 1100)), PID[name])
        attached += 1
service_img.add_user_photo(picture("LavenderMine", ("#9A86D0", "#4B6B3F"), 9, (1000, 1000)), I["lav1"])
images.create_image(plant_profile_id=PID["Lavender"], image_type="flower", remote_url="https://example.invalid/lavender.jpg", caption="Remote record that is broken", photographer="A. Example", license_name="CC BY-SA 4.0",
                    license_url="https://creativecommons.org/licenses/by-sa/4.0/", attribution_text="A. Example, CC BY-SA 4.0", download_status="failed", is_broken=True, is_preview_candidate=False)
print("images attached:", attached)

# ---- provenance, conflicts, jobs, sync conflicts --------------------------------------
def source(profile, code, field, value, score, selected=False, outcome="success"):
    rec = sources.create_source_record(data_source_id=SRC[code], external_id=f"{code}-{PID[profile]}-{field}", retrieved_at=NOW - D(days=4), confidence_score=score, is_selected=selected, outcome=outcome,
        response_json=json.dumps({"field": field, "value": value}), response_summary=f"{field}: {value}", license_name="CC BY-SA 4.0", attribution_text=code)
    sources.create_or_update_profile_source(plant_profile_id=PID[profile], field_name=field, source_record_id=rec, source_value=value.replace("_", " ").capitalize(), normalized_value=value, confidence_score=score)
have = [c for c in ("perenual", "openfarm", "trefle", "wikidata", "gbif", "usda_plants") if c in SRC]
a, b = have[0], have[1]
source("Lavender", a, "sun_requirement", "full_sun", 0.85, True); source("Lavender", b, "sun_requirement", "part_shade", 0.6)
source("Lavender", a, "water_requirement", "low", 0.8, True); source("Lavender", b, "water_requirement", "medium", 0.7)
source("Lavender", a, "soil_ph_category", "neutral", 0.8, True); source("Lavender", a, "toxicity", "non_toxic", 0.7, True)
source(LONG_NAME, a, "water_requirement", "high", 0.6, True); source(LONG_NAME, b, "water_requirement", "medium", 0.55)
source("Mint", a, "sun_requirement", "part_sun", 0.3, True); source("Fig", b, "water_requirement", "low", 0.25, True)
source("Houseleek", b, "sun_requirement", "full_sun", 0.35, True)
source("Climbing rose 'New Dawn'", a, "sun_requirement", "full_sun", 0.9, True)
for pid in PID.values():
    ConfidenceEngine().calculate_for_profile(pid)
def job(profile, status, days, kind="profile_enrichment", **f):
    sources.create_job(job_type=kind, plant_profile_id=PID[profile], input_query=profile, status=status, started_at=NOW - D(days=days, minutes=2), finished_at=None if status in ("queued", "running") else NOW - D(days=days), **f)
job("Lavender", "completed", 3, progress_percent=100, duration_ms=41000, sources_attempted=json.dumps(have), sources_succeeded=json.dumps(have[:2]), fields_updated=json.dumps(["sun_requirement", "water_requirement"]), images_downloaded=2, message="2 sources returned data")
job("Mint", "failed", 2, message="All providers failed: connection timed out after 3 attempts (perenual, openfarm, trefle)", target_provider_code=a)
job(LONG_NAME, "failed", 6, message="Provider answered with HTTP 429 (rate limited)", target_provider_code=b)
job("Donaudampfschifffahrtsgesellschaftsrosenstrauch vom Nachbarn", "needs_user_choice", 1, message="4 possible matches")
job("Christmas rose", "completed", 12, kind="refresh_profile", progress_percent=100, duration_ms=9000)
job("Fig", "cancelled", 20)
with get_session() as s:
    inst = s.get(PlantInstance, I["lav1"])
    border, herb = s.get(GardenLocation, L["South border"]), s.get(GardenLocation, L["Herb corner"])
    s.add(SyncConflict(entity_table="plant_instance", entity_sync_id=inst.sync_id, base_server_version=3, server_version=5, detected_at=datetime.now(UTC),
        local_value_json=json.dumps({"quantity": 1, "current_status": "established", "personal_notes": "Keep dry in winter.", "garden_location_id": border.sync_id}),
        server_value_json=json.dumps({"quantity": 3, "current_status": "dormant", "personal_notes": "Moved to the herb corner in October.", "garden_location_id": herb.sync_id})))
    s.add(SyncConflict(entity_table="garden_location", entity_sync_id=border.sync_id, base_server_version=1, server_version=2, detected_at=datetime.now(UTC),
        local_value_json=json.dumps({"name": "South border", "notes": "Warm wall behind"}), server_value_json=json.dumps({"name": "Sunny border", "notes": "Warm wall behind"})))
profiles.rebuild_fts_full()
(DATA / "ids.json").write_text(json.dumps({"profiles": PID, "instances": I, "locations": L, "plan": PLAN, "long": LONG_NAME}, indent=1), encoding="utf-8")
print("profiles", len(PID), "instances", len(I), "locations", len(L))
