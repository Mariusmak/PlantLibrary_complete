"""Ask each source of plant data that the PyApp reads for one common plant, through the PyApp's own providers.

    python -B ask.py            from the PyApp's folder, by its interpreter, with PLANT_LIBRARY_APP_DATA on an
                                empty folder (``nightly_watch.py`` starts it so)

Real requests, the app's real addresses and its real reading of the answers: a source that moved gives no
answer, one that answers in another form gives nothing the app can use. One JSON line a question on
standard output: ``{"ask": "gbif search", "why": ""}``, ``why`` empty when the answer names the plant.

What it does not touch: a source that wants a key is left out and said (``"why": null``), the key store is
never opened. The requests name a neutral client and nobody's address, and nothing of a library is read.
"""

from __future__ import annotations

import json
import sys
import time
from collections.abc import Callable, Iterator
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))

import requests
from app.constants import USDA_PLANTS_CHARACTERISTICS_URL
from app.providers import provider_registry  # noqa: F401  every provider of the app is a subclass now
from app.providers.base_provider import PlantDataProvider
from app.services import request_identity

PLANT = "Lavandula angustifolia"
CLIENT = "plant-source-check/1.0"
AGAIN_S = 20.0  # before the second look, without which no source counts as gone; the first argument names another


def search(provider: PlantDataProvider) -> str:
    found = [match.canonical_name or match.scientific_name or "" for match in provider.search_taxa(PLANT)]
    return "" if any(PLANT.lower() in name.lower() for name in found) else f"{len(found)} answers, none names {PLANT}"


def images(provider: PlantDataProvider) -> str:
    return "" if provider.search_images(PLANT) else "no picture"


def care(provider: PlantDataProvider) -> str:
    provider.fetch_care_profile(PLANT)
    return ""


def table(_: PlantDataProvider) -> str:
    """USDA's is one large file, which the app loads whole: its first line is enough here."""
    with requests.get(USDA_PLANTS_CHARACTERISTICS_URL, headers={"User-Agent": CLIENT}, stream=True, timeout=30) as answer:
        answer.raise_for_status()
        first = next(answer.iter_lines(decode_unicode=True), "") or ""
    return "" if "scientific" in str(first).lower() and "," in str(first) else f"no table: {str(first)[:80]}"


def questions(kind: type[PlantDataProvider]) -> Iterator[tuple[str, Callable[[PlantDataProvider], str]]]:
    if kind.provider_code == "usda_plants":
        yield "table", table
        return
    if kind.supports_taxon_search:
        yield "search", search
    if kind.supports_images:
        yield "images", images
    if kind.supports_care_profile:
        yield "care", care


def ask(kind: type[PlantDataProvider], again_s: float) -> list[dict[str, str | None]]:
    if kind.requires_api_key:
        return [{"ask": kind.provider_code, "why": None}]
    told = []
    for name, question in questions(kind):
        why = ""
        for wait in (0.0, again_s):
            time.sleep(wait)
            try:
                why = question(kind())
            except Exception as error:  # whatever it is, the app has no answer
                why = f"{type(error).__name__}: {' '.join(str(error).split())}"[:200]
            if not why:
                break
        told.append({"ask": f"{kind.provider_code} {name}", "why": why})
    return told


def main() -> int:
    again_s = float(sys.argv[1]) if len(sys.argv) > 1 else AGAIN_S
    request_identity.build_user_agent = lambda **_: CLIENT  # else the app adds the user's address
    kinds = sorted(PlantDataProvider.__subclasses__(), key=lambda kind: kind.provider_code)
    with ThreadPoolExecutor(max_workers=6) as pool:
        for told in pool.map(lambda kind: ask(kind, again_s), kinds):
            for each in told:
                print(json.dumps(each), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
