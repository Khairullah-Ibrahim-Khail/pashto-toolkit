"""Build ``address/villages.py``: real villages, each in its official postcode.

Sources:

* GeoNames, https://download.geonames.org/export/dump/AF.zip (CC BY 4.0):
  Afghan populated places with coordinates, a Latin name and the spellings
  in Arabic script that GeoNames records for them.
* Afghan Post, https://postalcode.afghanpost.gov.af/client_postal_code: the
  outline of every six-digit postcode area.

Usage::

    python tools/build_villages.py AF.txt pcodes.json

A village is kept only if GeoNames already records a spelling of it in
standard Pashto letters, that spelling matches the Latin name, and its
coordinates fall inside a rural postcode area of a district the library
links (``address/postcodes.py``). The district, province and postcode of a
village therefore come from where it is, never from a guess. No spelling is
invented or rewritten: among the spellings GeoNames gives, the one in
standard Pashto letters is chosen. The only change is spacing: a name that
is one word in Latin is one word in Pashto, joined by a ZWNJ where the
letters would otherwise connect.
"""

import csv
import difflib
import json
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from pashto_toolkit.fake.providers.address.postcodes import DISTRICT  # noqa: E402

ZWNJ = "\u200c"
#: Letters found only in Pashto; a spelling that has them is preferred.
PASHTO_LETTERS = set("ټښړځڅډږګڼېۍ")
#: Arabic, Persian and Urdu look-alikes that standard Pashto does not use.
FOREIGN_LETTERS = set("كىگہھٹڈڑےۃۀ")
#: Letters that never join the next letter, so no ZWNJ is needed after them.
NON_JOINING = set("اآأإدذرزژړډږوؤۍء")
#: Administrative words: such an entry names an office, not a village.
ADMIN_WORDS = ("ولسوال", "ولایت", "علاقه", "مرکز", "ناحیه", "ښاروال")
#: GeoNames feature codes for an ordinary populated place.
VILLAGE_CODES = ("PPL", "PPLL", "PPLF")
#: Pashto letter -> rough Latin consonant, to check a spelling against the
#: Latin name (vowels are dropped on both sides).
SKELETON = {
    "ا": "", "آ": "", "ب": "b", "پ": "p", "ت": "t", "ټ": "t", "ث": "s", "ج": "j", "ځ": "z",
    "چ": "c", "څ": "s", "ح": "", "خ": "x", "د": "d", "ډ": "d", "ذ": "z", "ر": "r", "ړ": "r",
    "ز": "z", "ژ": "j", "ږ": "g", "س": "s", "ش": "s", "ښ": "x", "ص": "s", "ض": "z", "ط": "t",
    "ظ": "z", "ع": "", "غ": "g", "ف": "f", "ق": "k", "ک": "k", "ګ": "g", "ل": "l", "م": "m",
    "ن": "n", "ڼ": "n", "و": "", "ه": "", "ی": "", "ي": "", "ې": "", "ۍ": "", "ئ": "",
}
MIN_MATCH = 0.7


def pashto_skeleton(text):
    return re.sub(r"(.)\1+", r"\1", "".join(SKELETON.get(c, "") for c in text))


def latin_skeleton(text):
    text = text.lower()
    for a, b in [("kh", "x"), ("gh", "g"), ("sh", "s"), ("ch", "c"), ("zh", "j"), ("ts", "s"),
                 ("dz", "z"), ("q", "k"), ("th", "t")]:
        text = text.replace(a, b)
    text = re.sub("[^bcdfgjklmnprstxz]", "", text.replace("h", ""))
    return re.sub(r"(.)\1+", r"\1", text)


def match(pashto, latin):
    return difflib.SequenceMatcher(None, pashto_skeleton(pashto), latin_skeleton(latin)).ratio()


def is_standard_pashto(text):
    """Standard Pashto letters only, in Unicode NFC, ي only word-finally."""
    if not re.fullmatch(r"[\u0621-\u064A\u067E-\u06D3 ]+", text) or FOREIGN_LETTERS & set(text):
        return False
    if unicodedata.normalize("NFC", text) != text or any(w in text for w in ADMIN_WORDS):
        return False
    return all("ي" not in word[:-1] for word in text.split())


def one_word(pashto):
    """Join the parts of a name with a ZWNJ, or directly after a non-joining letter."""
    parts = pashto.split(" ")
    out = parts[0]
    for part in parts[1:]:
        out += ("" if out[-1] in NON_JOINING else ZWNJ) + part
    return out


def inside(x, y, ring):
    hit = False
    j = len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i]
        xj, yj = ring[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            hit = not hit
        j = i
    return hit


def main(geonames_path, postcodes_path):
    owner = {code: key for key, codes in DISTRICT.items() for code in codes}
    areas = []
    for feature in json.load(open(postcodes_path, encoding="utf-8"))["features"]:
        code = str(feature["properties"]["postal_code"])
        if code not in owner:
            continue
        geometry = feature["geometry"]
        polygons = geometry["coordinates"] if geometry["type"] == "MultiPolygon" else [geometry["coordinates"]]
        for polygon in polygons:
            xs = [p[0] for p in polygon[0]]
            ys = [p[1] for p in polygon[0]]
            areas.append((min(xs), max(xs), min(ys), max(ys), polygon, code))

    csv.field_size_limit(10**8)
    villages = defaultdict(dict)  # postcode -> {Latin: Pashto}
    for row in csv.reader(open(geonames_path, encoding="utf-8"), delimiter="\t"):
        if row[6] != "P" or row[7] not in VILLAGE_CODES:
            continue
        latin = row[2].strip()
        if not re.fullmatch(r"[A-Za-z][A-Za-z' \-]+", latin):
            continue
        spellings = [a.strip() for a in row[3].split(",") if is_standard_pashto(a.strip())]
        if not spellings:
            continue
        best = min(spellings, key=lambda a: (-match(a, latin), not (PASHTO_LETTERS & set(a)), a))
        if match(best, latin) < MIN_MATCH:
            continue
        if " " not in latin:
            best = one_word(best)
        x, y = float(row[5]), float(row[4])
        for x0, x1, y0, y1, polygon, code in areas:
            if (x0 <= x <= x1 and y0 <= y <= y1 and inside(x, y, polygon[0])
                    and not any(inside(x, y, hole) for hole in polygon[1:])):
                villages[code].setdefault(latin, best)
                break

    lines = []
    for code in sorted(villages):
        for latin, pashto in sorted(villages[code].items()):
            lines.append(f"{code}\t{latin}\t{pashto}")
    out = ROOT / "src/pashto_toolkit/fake/providers/address/villages.py"
    out.write_text(
        '"""Real villages by official postcode, generated by tools/build_villages.py.\n\n'
        "Village names and coordinates: GeoNames (https://www.geonames.org), licensed\n"
        "under CC BY 4.0. Postcode areas: Afghan Post. Do not edit by hand.\n\n"
        "Each line is: postcode, Latin name, Pashto name, separated by tabs.\n"
        '"""\n\n'
        "from typing import Dict, List, Tuple\n\n"
        'DATA = """\\\n' + "\n".join(lines) + '\n"""\n\n\n'
        "def by_postcode() -> Dict[str, List[Tuple[str, str]]]:\n"
        '    """``postcode -> [(Latin, Pashto), ...]``."""\n'
        "    table: Dict[str, List[Tuple[str, str]]] = {}\n"
        "    for line in DATA.splitlines():\n"
        '        code, latin, pashto = line.split("\\t")\n'
        "        table.setdefault(code, []).append((latin, pashto))\n"
        "    return table\n",
        encoding="utf-8",
    )
    districts = {owner[code] for code in villages}
    print(f"wrote {out.relative_to(ROOT)}: {len(lines)} villages in {len(villages)} postcode areas, "
          f"{len(districts)} of {len(DISTRICT)} districts")
    print("districts without a village:", sorted(set(DISTRICT) - districts))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
