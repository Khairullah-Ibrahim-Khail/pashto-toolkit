"""Build ``address/postcodes.py`` from Afghan Post's official postcode data.

Afghan Post publishes the six-digit postcode areas that came into force on
1 October 2024 at https://postalcode.afghanpost.gov.af/client_postal_code
(GeoJSON). A postcode is PPDDZZ: PP the province (10-43), DD the city
district (01-50) or rural district (51-99), ZZ the delivery zone.

Usage::

    curl -o pcodes.json https://postalcode.afghanpost.gov.af/client_postal_code
    python tools/build_postcodes.py pcodes.json

The script links each official rural district to a district of the
library's table (``address/afghanistan.py``) by name. Names spelled close
enough are linked automatically; the rest are linked by hand below, each
with the reason. A district that cannot be linked is left without a
postcode rather than given one by guesswork, and is reported.
"""

import difflib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from pashto_toolkit.fake.providers.address.afghanistan import PROVINCES  # noqa: E402

#: Province names as Afghan Post writes them -> as the library writes them.
PROVINCE_NAMES = {
    "Paktya": "Paktia", "Hilmand": "Helmand", "Wardak": "Maidan Wardak",
    "Sar-e-Pul": "Sar-e Pol", "Panjsher": "Panjshir", "Jawzjan": "Jowzjan",
}

#: (province, library district) -> Afghan Post district name, linked by hand.
MANUAL = {
    ("Kandahar", "Zhari"): "Zheray",            # Wikipedia: "Zheray, also written Zhari"
    ("Paktia", "Gerda Serai"): "gadi-e-seray",  # Wikipedia: "Gerda Seray"
    ("Paktia", "Zazi"): "Alikhel (Jaji)",       # Wikipedia: Jaji District = Zazi District
    ("Paktia", "Ahmad Khel"): "Lija Ahmad Khel",  # Wikipedia: "Ahmadkhel or Lazha Ahmadkhel"
    ("Kunduz", "Archi"): "Dasht-e-Archi",       # Wikipedia: "Archi, also Dasht-i-Archi"
    ("Takhar", "Ishkamish"): "Eshkashem",       # the only Ishk- district of Takhar
    ("Badakhshan", "Ishkashim"): "Eshkmesh",    # the only Ishk- district of Badakhshan
    ("Badakhshan", "Maimay"): "Darwaz",         # Wikipedia: "Maimay, also Darwaz"
    ("Badakhshan", "Nusay"): "Darwaz-e-Balla",  # Wikipedia: "Darwaz-e Bala, also Nusay"
    ("Badakhshan", "Shiki"): "Shaki",
    ("Paktika", "Barmal"): "Bermel",
    ("Paktika", "Nika"): "Naka",
    ("Kunar", "Narang wa Badil"): "Narang",
    ("Kunar", "Shigal"): "Shigal Wa sheltan",
}

#: Automatic links that are close in spelling but not confirmed by a source.
REJECT = {("Zabul", "Suri")}


def norm(s):
    s = re.sub(r"\(.*?\)", "", s.lower())
    s = re.sub(r"[^a-z]", "", s)
    for a, b in [("ee", "i"), ("oo", "u"), ("ou", "u"), ("w", "u"), ("y", "i"), ("e", "i"),
                 ("o", "u"), ("q", "k"), ("dh", "d"), ("kh", "k"), ("gh", "g"), ("sh", "s")]:
        s = s.replace(a, b)
    return re.sub(r"(.)\1+", r"\1", s)


def main(path):
    features = [f["properties"] for f in json.load(open(path, encoding="utf-8"))["features"]]
    urban = defaultdict(set)
    rural = defaultdict(lambda: defaultdict(set))
    notes = []
    for p in features:
        code = str(p["postal_code"])
        province = p["province"]
        if not province:
            # eight Kabul "District 2" rows carry no province; the prefix 10
            # is Kabul's, so they are Kabul city codes
            if code.startswith("10") and p["city"] == "Kabul":
                province = "Kabul"
            else:
                notes.append(f"skipped {code}: no province")
                continue
        province = PROVINCE_NAMES.get(province, province)
        if int(code[2:4]) <= 50:
            if p["rural_dist"]:
                notes.append(f"skipped {code}: city code with rural district {p['rural_dist']!r}")
                continue
            urban[province].add(code)
        else:
            rural[province][p["rural_dist"]].add(code)

    by_district = {}
    unlinked = []
    for (province, _), _, districts in PROVINCES:
        names = rural[province]
        for district, _ in districts[1:]:  # districts[0] is the capital
            key = (province, district)
            if key in REJECT:
                unlinked.append(key)
                continue
            if key in MANUAL:
                official = MANUAL[key]
            else:
                official = max(names, key=lambda o: difflib.SequenceMatcher(
                    None, norm(district), norm(o)).ratio(), default=None)
                if official is None or difflib.SequenceMatcher(
                        None, norm(district), norm(official)).ratio() < 0.8:
                    unlinked.append(key)
                    continue
            by_district[key] = sorted(names[official])

    capitals = {province: sorted(codes) for province, codes in urban.items()}
    for province, codes in capitals.items():
        assert all(code[:2] == codes[0][:2] for code in codes), province

    out = ROOT / "src/pashto_toolkit/fake/providers/address/postcodes.py"
    lines = [
        '"""Official Afghan postcodes, generated by tools/build_postcodes.py.',
        "",
        "Source: Afghan Post, https://postalcode.afghanpost.gov.af (the six-digit",
        "system in force since 1 October 2024). Do not edit by hand.",
        '"""',
        "",
        "from typing import Dict, Tuple",
        "",
        "#: Province -> postcodes of its capital city (district digits 01-50).",
        "CITY: Dict[str, Tuple[str, ...]] = {",
    ]
    for province in sorted(capitals):
        lines.append(f"    {province!r}: {tuple(capitals[province])!r},")
    lines += ["}", "", "#: (province, district) -> postcodes of that rural district (51-99).",
              "DISTRICT: Dict[Tuple[str, str], Tuple[str, ...]] = {"]
    for key in sorted(by_district):
        lines.append(f"    {key!r}: {tuple(by_district[key])!r},")
    lines += ["}", ""]
    out.write_text("\n".join(lines), encoding="utf-8")

    print(f"wrote {out.relative_to(ROOT)}: {len(capitals)} capitals, "
          f"{sum(map(len, capitals.values()))} city codes, {len(by_district)} districts, "
          f"{sum(map(len, by_district.values()))} district codes")
    for note in notes:
        print("note:", note)
    for key in unlinked:
        print("no official postcode linked:", key)


if __name__ == "__main__":
    main(sys.argv[1])
