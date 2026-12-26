"""Counts behind the geographic data: postcodes, villages and districts.

Writes ``geo_processing.json`` next to this file. It explains

* how the 1,408 postcode areas of the Afghan Post file become the 1,354
  postcodes the library ships (``tools/build_postcodes.py``);
* how many GeoNames entries each filter of ``tools/build_villages.py`` keeps;
* how many of the library's districts match a district name in the OCHA/AGCHO
  administrative boundary dataset (COD-AB) of the same province.

The reference files are downloaded into ``data/`` on first use. Run with the
packages of ``requirements.txt`` (openpyxl reads the COD-AB table).
"""

from __future__ import annotations

import csv
import difflib
import io
import json
import re
import sys
import urllib.request
import zipfile
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(HERE))

import build_villages as V  # noqa: E402
from build_postcodes import norm  # noqa: E402
from run_all import afghan_post_geojson  # noqa: E402

from pashto_toolkit.fake.providers.address.afghanistan import PROVINCES  # noqa: E402
from pashto_toolkit.fake.providers.address.postcodes import CITY, DISTRICT  # noqa: E402
from pashto_toolkit.fake.providers.address.villages import by_postcode  # noqa: E402

GEONAMES_URL = "https://download.geonames.org/export/dump/AF.zip"
CODAB_URL = ("https://data.humdata.org/dataset/4c303d7b-8eae-4a5a-a3aa-b2331fa39d74/resource/"
             "aedd2960-cff6-45c4-843a-89c5bb8be337/download/afg_admin_boundaries.xlsx")


def download(url, name):
    cache = HERE / "data" / name
    if not cache.exists():
        cache.parent.mkdir(exist_ok=True)
        req = urllib.request.Request(url, headers={"User-Agent": "research-script/1.0"})
        with urllib.request.urlopen(req, timeout=300) as r:
            cache.write_bytes(r.read())
    return cache


def postcodes():
    """Follow tools/build_postcodes.py over the Afghan Post file."""
    features = json.load(open(afghan_post_geojson(), encoding="utf-8"))["features"]
    codes = [str(f["properties"]["postal_code"]) for f in features]
    blank = city = rural = skipped = 0
    rural_names = set()
    for f in features:
        p = f["properties"]
        code = str(p["postal_code"])
        if not p["province"]:
            blank += 1
        if int(code[2:4]) <= 50:
            if p["rural_dist"]:
                skipped += 1
            else:
                city += 1
        else:
            rural += 1
            rural_names.add((p["province"], p["rural_dist"]))
    shipped_rural = {c for cs in DISTRICT.values() for c in cs}
    return {
        "features": len(features),
        "distinct_codes": len(set(codes)),
        "features_without_province_assigned_to_kabul": blank,
        "city_codes": city,
        "city_code_with_rural_district_skipped": skipped,
        "rural_codes": rural,
        "rural_district_names_in_file": len(rural_names),
        "shipped_city_codes": sum(map(len, CITY.values())),
        "shipped_rural_codes": len(shipped_rural),
        "shipped_total": sum(map(len, CITY.values())) + len(shipped_rural),
        "rural_codes_not_linked_to_a_library_district": rural - len(shipped_rural),
        "linked_library_districts": len(DISTRICT),
    }


def villages():
    """Count what each filter of tools/build_villages.py keeps."""
    owner = {code: key for key, codes in DISTRICT.items() for code in codes}
    areas = []
    for f in json.load(open(afghan_post_geojson(), encoding="utf-8"))["features"]:
        code = str(f["properties"]["postal_code"])
        if code not in owner:
            continue
        g = f["geometry"]
        for poly in g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]:
            xs = [q[0] for q in poly[0]]
            ys = [q[1] for q in poly[0]]
            areas.append((min(xs), max(xs), min(ys), max(ys), poly, code))
    with zipfile.ZipFile(download(GEONAMES_URL, "geonames_AF.zip")) as z:
        text = z.read("AF.txt").decode("utf-8")
    csv.field_size_limit(10**8)
    n = dict(geonames_entries=0, populated_places=0, ordinary_village_codes=0,
             plain_latin_name=0, standard_pashto_spelling=0, consonants_match=0,
             inside_a_linked_rural_area=0)
    kept = set()
    for row in csv.reader(io.StringIO(text), delimiter="\t"):
        n["geonames_entries"] += 1
        if row[6] != "P":
            continue
        n["populated_places"] += 1
        if row[7] not in V.VILLAGE_CODES:
            continue
        n["ordinary_village_codes"] += 1
        latin = row[2].strip()
        if not re.fullmatch(r"[A-Za-z][A-Za-z' \-]+", latin):
            continue
        n["plain_latin_name"] += 1
        spellings = [a.strip() for a in row[3].split(",") if V.is_standard_pashto(a.strip())]
        if not spellings:
            continue
        n["standard_pashto_spelling"] += 1
        best = min(spellings, key=lambda a: (-V.match(a, latin), not (V.PASHTO_LETTERS & set(a)), a))
        if V.match(best, latin) < V.MIN_MATCH:
            continue
        n["consonants_match"] += 1
        x, y = float(row[5]), float(row[4])
        for x0, x1, y0, y1, poly, code in areas:
            if (x0 <= x <= x1 and y0 <= y <= y1 and V.inside(x, y, poly[0])
                    and not any(V.inside(x, y, h) for h in poly[1:])):
                n["inside_a_linked_rural_area"] += 1
                kept.add((code, latin))
                break
    n["unmatched_outside_linked_areas"] = n["consonants_match"] - n["inside_a_linked_rural_area"]
    n["distinct_after_removing_repeats_in_one_area"] = len(kept)
    table = by_postcode()
    n["shipped_villages"] = sum(map(len, table.values()))
    n["rural_areas_with_a_village"] = len(table)
    n["linked_rural_areas"] = len({c for cs in DISTRICT.values() for c in cs})
    return n


def districts():
    """Match each library district to a COD-AB district name of its province."""
    import openpyxl

    wb = openpyxl.load_workbook(download(CODAB_URL, "afg_admin_boundaries.xlsx"), read_only=True)
    rows = list(wb["afg_admin2"].iter_rows(values_only=True))[1:]
    cod = defaultdict(list)
    for r in rows:
        cod[r[8]].append(r[1])
    sim = lambda a, b: difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()  # noqa: E731
    total = matched = 0
    unmatched = []
    for (province, _), _, ds in PROVINCES:
        cp = max(cod, key=lambda c: sim(province, c))
        for d, _ in ds:
            total += 1
            best = max(cod[cp], key=lambda o: sim(d, o))
            if sim(d, best) >= 0.8:
                matched += 1
            else:
                unmatched.append([province, d])
    return {"codab_provinces": len(cod), "codab_districts": len(rows),
            "library_districts": total, "matched_by_spelling": matched,
            "threshold": 0.8, "not_matched_automatically": unmatched}


if __name__ == "__main__":
    out = {"postcodes": postcodes(), "villages": villages(), "districts_vs_codab": districts()}
    (HERE / "geo_processing.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n",
                                             encoding="utf-8")
    print(json.dumps({k: {a: b for a, b in v.items() if not isinstance(b, list)}
                      for k, v in out.items()}, indent=1))
