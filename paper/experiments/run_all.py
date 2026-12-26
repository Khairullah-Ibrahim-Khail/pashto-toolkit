"""Reproduce every number reported in the paper.

Each claim is checked by a tool that is independent of the library:
python-stdnum (check digits), Google's libphonenumber (phone numbers),
jdatetime (solar calendar), Natural Earth's detailed 1:10m outline of
Afghanistan (coordinates), Afghan Post's official postcode list (addresses),
and the installed Faker and Mimesis packages (locale coverage). Experiments
E11 and E12 run the same checks on earlier versions of the library, taken
from its git history, to measure what the validation work changed.

    pip install -r paper/experiments/requirements.txt
    python paper/experiments/run_all.py            # writes results.json, results.md

Seeds are fixed, so every count except the timings repeats exactly.
"""

from __future__ import annotations

import hashlib
import importlib.metadata as md
import json
import os
import platform
import random
import re
import statistics
import subprocess
import sys
import time
import urllib.request
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
N = int(os.environ.get("N_SAMPLES", "100000"))
SEED = 2026
RESULTS: dict = {"meta": {}, "experiments": {}}


def record(name, **values):
    RESULTS["experiments"][name] = values
    print(f"[{name}] " + ", ".join(f"{k}={v}" for k, v in values.items() if not isinstance(v, (list, dict))))


# --------------------------------------------------------------------------- E1
def e1_locale_coverage():
    """No existing general-purpose fake-data library ships Pashto or Afghanistan."""
    import faker.config
    from mimesis.enums import Locale

    def pashto_or_af(codes):
        out = []
        for code in codes:
            c = code.lower().replace("-", "_")
            if c.split("_")[0] in ("ps", "pus", "pbu", "pbt") or c.endswith("_af"):
                out.append(code)
        return out

    faker_codes = list(faker.config.AVAILABLE_LOCALES)
    mimesis_codes = [loc.value for loc in Locale]
    record(
        "E1_locale_coverage",
        faker_version=md.version("faker"), faker_locales=len(faker_codes),
        faker_pashto_or_af=pashto_or_af(faker_codes),
        faker_has_persian=[c for c in faker_codes if c.startswith("fa")],
        mimesis_version=md.version("mimesis"), mimesis_locales=len(mimesis_codes),
        mimesis_pashto_or_af=pashto_or_af(mimesis_codes),
        mimesis_has_persian=[c for c in mimesis_codes if c.startswith("fa")],
    )


# --------------------------------------------------------------------------- E2
def upc_e_to_upc_a(upc_e: str) -> str:
    """GS1 zero-suppression expansion, written here independently of the library."""
    ns, d, check = upc_e[0], upc_e[1:7], upc_e[7]
    last = d[5]
    if last in "012":
        body = d[0:2] + last + "0000" + d[2:5]
    elif last == "3":
        body = d[0:3] + "00000" + d[3:5]
    elif last == "4":
        body = d[0:4] + "00000" + d[4]
    else:
        body = d[0:5] + "0000" + last
    return ns + body + check


def e2_check_digits(locale):
    """Share of generated identifiers that pass an independent validator."""
    from stdnum import bic, ean, isbn, luhn
    from stdnum.iso7064 import mod_97_10

    from pashto_toolkit import PashtoFaker

    f = PashtoFaker(locale, seed=SEED)

    def iban_ok(value):
        # Afghanistan has no entry in the SWIFT IBAN registry, so only the
        # ISO 7064 MOD 97-10 check digits can be verified, not the national format.
        return mod_97_10.is_valid(value[4:] + value[:4])

    checks = {
        "afghan_id (Luhn)": (lambda: f.afghan_id(separator=""), luhn.is_valid),
        "credit_card_number (Luhn)": (f.credit_card_number, luhn.is_valid),
        "ean13": (f.ean13, ean.is_valid),
        "ean8": (f.ean8, ean.is_valid),
        "upc_a": (f.upc_a, lambda v: ean.is_valid("0" + v)),
        "upc_e (via UPC-A expansion)": (f.upc_e, lambda v: ean.is_valid("0" + upc_e_to_upc_a(v))),
        "isbn13": (f.isbn13, isbn.is_valid),
        "isbn10": (f.isbn10, isbn.is_valid),
        "isbn13 hyphenation matches registry": (f.isbn13, lambda v: isbn.format(v) == v),
        "sbn9 (as ISBN-10 with leading 0)": (f.sbn9, lambda v: isbn.is_valid("0" + v.replace("-", ""))),
        "iban (MOD 97-10)": (f.iban, iban_ok),
        "swift / BIC": (f.swift, bic.is_valid),
    }
    out = {}
    for name, (gen, ok) in checks.items():
        bad = [v for v in (gen() for _ in range(N)) if not ok(v)]
        out[name] = {"n": N, "valid": N - len(bad), "rate": (N - len(bad)) / N, "examples_invalid": bad[:3]}
    record(f"E2_check_digits_{locale}", results=out,
           all_valid=all(v["valid"] == v["n"] for v in out.values()))


# --------------------------------------------------------------------------- E3
def e3_phone_numbers(locale):
    import phonenumbers
    from phonenumbers import PhoneNumberType as T

    from pashto_toolkit import PashtoFaker

    f = PashtoFaker(locale, seed=SEED)
    out = {}
    for name, gen in (("phone_number", f.phone_number), ("mobile_number", f.mobile_number),
                      ("e164", f.e164), ("msisdn", lambda: "+" + f.msisdn())):
        valid, types, bad = 0, {}, []
        for _ in range(N):
            v = gen()
            p = phonenumbers.parse(v, "AF")
            if phonenumbers.is_valid_number(p):
                valid += 1
                t = phonenumbers.number_type(p)
                types[T.to_string(t)] = types.get(T.to_string(t), 0) + 1
            elif len(bad) < 3:
                bad.append(v)
        out[name] = {"n": N, "valid": valid, "rate": valid / N, "types": types, "examples_invalid": bad}
    mobile_types = out["mobile_number"]["types"]
    record(f"E3_phone_{locale}", libphonenumber_version=md.version("phonenumbers"), results=out,
           mobile_number_all_mobile=set(mobile_types) <= {"MOBILE"})


# --------------------------------------------------------------------------- E4
def e4_solar_calendar():
    """Every day 1900-01-01..2100-12-31 against jdatetime."""
    import jdatetime

    from pashto_toolkit.fake.solar import to_solar

    day, end, days, mismatches = date(1900, 1, 1), date(2100, 12, 31), 0, []
    while day <= end:
        j = jdatetime.date.fromgregorian(date=day)
        if to_solar(day) != (j.year, j.month, j.day):
            mismatches.append((day.isoformat(), to_solar(day), (j.year, j.month, j.day)))
        days += 1
        day += timedelta(days=1)
    record("E4_solar_calendar", jdatetime_version=jdatetime.__VERSION__, days_checked=days,
           mismatches=len(mismatches), first_mismatches=mismatches[:5])


# --------------------------------------------------------------------------- E5
NE_URL = ("https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/"
          "geojson/ne_10m_admin_0_countries.geojson")


AFGHAN_POST_URL = "https://postalcode.afghanpost.gov.af/client_postal_code"


def afghan_post_geojson():
    """Path of Afghan Post's postcode-area GeoJSON, downloaded on first use."""
    cache = HERE / "data" / "afghan_post_postcodes.geojson"
    if not cache.exists():
        cache.parent.mkdir(exist_ok=True)
        req = urllib.request.Request(AFGHAN_POST_URL, headers={"User-Agent": "research-script/1.0"})
        with urllib.request.urlopen(req, timeout=300) as r:
            cache.write_bytes(r.read())
    return cache


def natural_earth_10m():
    """Path of Natural Earth's 1:10m admin-0 GeoJSON, downloaded on first use."""
    cache = HERE / "data" / "ne_10m_admin_0_countries.geojson"
    if not cache.exists():
        cache.parent.mkdir(exist_ok=True)
        urllib.request.urlretrieve(NE_URL, cache)
    return cache


def _afghanistan_rings():
    cache = natural_earth_10m()
    data = json.loads(cache.read_text(encoding="utf-8"))
    feat = next(x for x in data["features"] if x["properties"].get("ADM0_A3") == "AFG")
    geom = feat["geometry"]
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    return [ring for poly in polys for ring in poly[:1]], hashlib.sha256(cache.read_bytes()).hexdigest()


def _inside(lon, lat, ring):
    inside, j = False, len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i][0], ring[i][1]
        xj, yj = ring[j][0], ring[j][1]
        if (yi > lat) != (yj > lat) and lon < (xj - xi) * (lat - yi) / (yj - yi) + xi:
            inside = not inside
        j = i
    return inside


def e5_coordinates():
    """local_latlng() against the detailed 1:10m outline, which the library does not use."""
    from pashto_toolkit import PashtoFaker

    rings, digest = _afghanistan_rings()
    vertices = sum(len(r) for r in rings)
    f = PashtoFaker("en_AF", seed=SEED)
    n = min(N, 20000)
    inside = sum(any(_inside(float(lon), float(lat), r) for r in rings)
                 for lat, lon in (f.local_latlng() for _ in range(n)))
    record("E5_coordinates", n=n, inside_10m_outline=inside, rate=inside / n,
           reference="Natural Earth 1:10m admin-0", reference_vertices=vertices, reference_sha256=digest)


# --------------------------------------------------------------------------- E6
FORBIDDEN = {
    "\u0643": "Arabic kaf (use ک)",
    "\u06af": "Persian gaf (use ګ)",
    "\u0649": "Arabic alef maksura (use ی)",
    "\u06c1": "Urdu heh goal (use ه)",
    "\u06cc\u0654": "decomposed yeh+hamza",
}


def e6_orthography():
    """Pashto-script output uses Pashto letter forms and no Latin letters."""
    from pashto_toolkit import PashtoFaker

    f = PashtoFaker("ps_AF", seed=SEED)
    fields = ["name", "first_name_male", "first_name_female", "last_name", "province", "city", "district",
              "street_name", "address", "job", "company", "bank_name", "color_name", "month_name",
              "day_of_week", "currency_name", "word", "sentence"]
    n_per = min(N, 20000)
    violations, latin, total_chars = {}, 0, 0
    for field in fields:
        gen = getattr(f, field)
        for _ in range(n_per):
            text = str(gen())
            total_chars += len(text)
            for bad, why in FORBIDDEN.items():
                if bad in text:
                    violations.setdefault(why, []).append(text)
            if any("a" <= c.lower() <= "z" for c in text):
                latin += 1
    record("E6_orthography", fields=len(fields), samples=len(fields) * n_per, characters=total_chars,
           forbidden_letter_hits={k: len(v) for k, v in violations.items()},
           samples_with_latin_letters=latin)


# --------------------------------------------------------------------------- E7
def e7_reproducibility():
    """The same seed gives identical output in fresh processes under different hash seeds.

    Sets are compared by content: a Python set has no defined order, so its
    repr legitimately varies with PYTHONHASHSEED while its value does not.
    """
    code = (
        "import hashlib,sys\n"
        "from pashto_toolkit import PashtoFaker\n"
        "CLOCK={'past_datetime','future_datetime','past_date','future_date','time_series',"
        "'date_this_year','date_this_month','date_this_decade','date_this_century',"
        "'date_time_this_year','date_time_this_month','date_time_this_decade','date_time_this_century',"
        "'unix_time','iso8601','date_time','date','time','date_object','time_object','year','month',"
        "'day_of_month','month_name','day_of_week','century','am_pm','date_of_birth','passport_dates',"
        "'passport_dob','passport_full','profile','simple_profile','credit_card_expire','credit_card_full',"
        "'timezone','pytimezone','zip','tar','image','binary'}\n"
        "def canon(v):\n"
        "    if isinstance(v,(set,frozenset)): return '{'+','.join(sorted(canon(x) for x in v))+'}'\n"
        "    if isinstance(v,dict): return '{'+','.join(canon(k)+':'+canon(x) for k,x in v.items())+'}'\n"
        "    if isinstance(v,(list,tuple)): return '['+','.join(canon(x) for x in v)+']'\n"
        "    return repr(v)\n"
        "h=hashlib.sha256()\n"
        "for loc in ('ps_AF','en_AF'):\n"
        "    f=PashtoFaker(loc,seed=99)\n"
        "    for name in sorted(f.formatters()):\n"
        "        if name in CLOCK: continue\n"
        "        try: v=getattr(f,name)()\n"
        "        except TypeError: continue\n"
        "        h.update(f'{name}={canon(v)}'.encode())\n"
        "print(h.hexdigest())\n"
    )
    digests = []
    for hashseed in ("0", "1", "12345", "random"):
        env = dict(os.environ, PYTHONHASHSEED=hashseed)
        digests.append(subprocess.run([sys.executable, "-c", code], env=env, capture_output=True,
                                      text=True, check=True).stdout.strip())
    record("E7_reproducibility", processes=len(digests), distinct_digests=len(set(digests)), digest=digests[0])


# --------------------------------------------------------------------------- E8
def e8_profiles():
    """A record's given name is drawn from the pool matching its sex."""
    from pashto_toolkit import PashtoFaker
    from pashto_toolkit.fake.providers import provider_class

    out = {}
    for loc in ("ps_AF", "en_AF"):
        person = provider_class("person", loc)
        male, female = set(person.pashto_male_first_names), set(person.pashto_female_first_names)
        f = PashtoFaker(loc, seed=SEED)
        n, wrong = min(N, 20000), 0
        for _ in range(n):
            p = f.profile(fields=["name", "sex"])
            words = p["name"].split()
            own, other = (female, male) if p["sex"] == "F" else (male, female)
            stems = {" ".join(words[i:j]) for i in range(len(words)) for j in range(i + 1, len(words) + 1)}
            if not stems & own and stems & (other - own):
                wrong += 1
        out[loc] = {"n": n, "sex_mismatches": wrong}
    record("E8_profiles", results=out)


# --------------------------------------------------------------------------- E9
def _bench(fn, n=20000, repeats=5):
    for _ in range(n):  # warm-up run, not timed: loads lazy tables and fills caches
        fn()
    times = []
    for _ in range(repeats):
        t0 = time.perf_counter()
        for _ in range(n):
            fn()
        times.append(time.perf_counter() - t0)
    return round(n / statistics.median(times))


def e9_performance():
    """Throughput, calls per second (median of 5 runs). Hardware-dependent."""
    from faker import Faker

    from pashto_toolkit import PashtoFaker

    rows = {}
    for label, f in (("Pashto Faker ps_AF", PashtoFaker("ps_AF", seed=1)),
                     ("Pashto Faker en_AF", PashtoFaker("en_AF", seed=1)),
                     ("Faker en_US", Faker("en_US")), ("Faker fa_IR", Faker("fa_IR"))):
        rows[label] = {m: _bench(getattr(f, m)) for m in ("name", "address", "phone_number")}
    imports = {}
    for mod in ("pashto_toolkit", "faker"):
        t = []
        for _ in range(5):
            t0 = time.perf_counter()
            subprocess.run([sys.executable, "-c", f"import {mod}"], check=True)
            t.append(time.perf_counter() - t0)
        imports[mod] = round(statistics.median(t), 3)
    record("E9_performance", calls_per_second=rows, process_start_plus_import_seconds=imports)


# --------------------------------------------------------------------------- E10
def e10_inventory():
    """Size of the library and its data."""
    import pashto_toolkit
    from pashto_toolkit import PashtoFaker
    from pashto_toolkit.fake.providers import provider_class
    from pashto_toolkit.fake.providers.address.afghanistan import PROVINCES

    pa, en = provider_class("person", "ps_AF"), provider_class("person", "en_AF")
    root = Path(pashto_toolkit.__file__).parent
    py = list(root.rglob("*.py"))
    tests = subprocess.run([sys.executable, "-m", "pytest", "--collect-only", "-q", str(HERE.parents[1] / "tests")],
                           capture_output=True, text=True).stdout
    n_tests = next((int(line.split()[0]) for line in tests.splitlines() if line.endswith(("tests collected",
                    "test collected")) or " tests collected" in line), None)
    record(
        "E10_inventory",
        version=md.version("pashto-toolkit"),
        runtime_dependencies=[r for r in (md.requires("pashto-toolkit") or []) if "extra ==" not in r],
        formatters_per_locale={loc: len(PashtoFaker(loc).formatters()) for loc in ("ps_AF", "en_AF")},
        python_files=len(py), lines_of_code=sum(len(p.read_text(encoding="utf-8").splitlines()) for p in py),
        # the two generated data modules (postcodes, villages) are data, not code
        hand_written_lines=sum(len(p.read_text(encoding="utf-8").splitlines()) for p in py
                               if p.name not in ("postcodes.py", "villages.py")),
        tests=n_tests,
        provinces=len(PROVINCES), districts=sum(len(p[2]) for p in PROVINCES),
        pashto_male_given=len(pa.pashto_male_first_names), pashto_female_given=len(pa.pashto_female_first_names),
        pashto_family=len(pa.last_names), latin_male_given=len(en.pashto_male_first_names),
        latin_female_given=len(en.pashto_female_first_names), latin_family=len(en.last_names),
        jobs_pa=len(provider_class("job", "ps_AF").jobs),
        colours_pa=len(provider_class("color", "ps_AF").all_colors),
        banks=len(provider_class("bank", "ps_AF").banks),
    )


# --------------------------------------------------------------- E11, E12, E13
REPO = HERE.parents[1]
#: Versions compared: before the validation audit, before the coherence work,
#: and the version being measured (the working tree).
VERSIONS = {"before audit": "63d0c79", "before coherence work": "bc722e2", "current": None}


def _version_src(commit):
    """The ``src`` folder of ``commit`` (exported once into data/), or the working tree's."""
    if commit is None:
        return REPO / "src"
    target = HERE / "data" / f"src_{commit}"
    if not target.exists():
        target.mkdir(parents=True)
        archive = subprocess.run(["git", "archive", commit, "src"], cwd=REPO, capture_output=True, check=True).stdout
        subprocess.run(["tar", "-x", "-C", str(target)], input=archive, check=True)
    return target / "src"


def _probe(kind, commit, *args):
    env = dict(os.environ, PYTHONPATH=str(_version_src(commit)), PYTHONDONTWRITEBYTECODE="1")
    out = subprocess.run([sys.executable, str(HERE / "probes.py"), kind, *map(str, args)], env=env,
                         capture_output=True, text=True, check=True, cwd=HERE)
    return json.loads(out.stdout)


def _reference():
    """Official tables from the current tree, written for the probe processes."""
    sys.path.insert(0, str(REPO / "src"))
    from pashto_toolkit.fake.providers.address.afghanistan import KABUL_STREETS, PROVINCES
    from pashto_toolkit.fake.providers.address.postcodes import CITY, DISTRICT
    from pashto_toolkit.fake.providers.person.names import FAMILY_NAMES, FEMALE_FIRST_NAMES, MALE_FIRST_NAMES

    capital = {p[0]: c[0] for p, c, _ in PROVINCES}
    owner = {code: (prov, capital[prov]) for prov, codes in CITY.items() for code in codes}
    owner.update({code: key for key, codes in DISTRICT.items() for code in codes})
    male = {pa for _, pa in MALE_FIRST_NAMES}
    female = {pa for _, pa in FEMALE_FIRST_NAMES}
    # every Kabul street name any version has used, in full, so earlier versions
    # are judged too ("Maiwand" alone would also match Maiwand District, Kandahar)
    kabul = sorted({en for en, _ in KABUL_STREETS} | {
        "Maiwand Avenue", "Wazir Akbar Khan Street", "Macrorayan Street", "Karte Char Road",
        "Pul-e Mahmud Khan Road", "Khushal Khan Road", "Nader Khan Road", "Nadir Khan Road",
        "Shir Shah Suri Road", "Sher Shah Suri Road"})
    # Afghan Post's own file, read directly: the generator's tables play no part
    # in these two rules. Province spellings are mapped to the library's with the
    # six-entry spelling table of tools/build_postcodes.py; the eight Kabul rows
    # with no province take the province of their two-digit prefix.
    spelling = {"Paktya": "Paktia", "Hilmand": "Helmand", "Wardak": "Maidan Wardak",
                "Sar-e-Pul": "Sar-e Pol", "Panjsher": "Panjshir", "Jawzjan": "Jowzjan"}
    feats = [f["properties"] for f in json.loads(afghan_post_geojson().read_text(encoding="utf-8"))["features"]]
    by_prefix: dict = {}
    for f in feats:
        if f.get("province"):
            by_prefix.setdefault(str(f["postal_code"])[:2], []).append(spelling.get(f["province"], f["province"]))
    prefix_province = {k: max(set(v), key=v.count) for k, v in by_prefix.items()}
    ap_province = {}
    for f in feats:
        code = str(f["postal_code"])
        prov = f.get("province")
        ap_province[code] = spelling.get(prov, prov) if prov else prefix_province.get(code[:2])
    ref = {
        "afghan_post_province": ap_province,
        "postcode_owner": owner, "kabul_streets": kabul,
        "latin_male": {pa: en for en, pa in MALE_FIRST_NAMES},
        "latin_female": {pa: en for en, pa in FEMALE_FIRST_NAMES},
        "latin_family": {pa: en for en, pa in FAMILY_NAMES},
        "female_only_pa": sorted(female - male), "male_only_pa": sorted(male - female),
    }
    path = HERE / "data" / "reference.json"
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(ref, ensure_ascii=False), encoding="utf-8")
    return path


def e11_coherence():
    """Coherence rules, per version: share of records that pass each one."""
    ref = _reference()
    n = min(N, 20000)
    record("E11_coherence", n=n, versions={label: commit or "working tree" for label, commit in VERSIONS.items()},
           results={label: _probe("coherence", commit, n, ref) for label, commit in VERSIONS.items()})


def e12_validation_over_versions():
    """Independent validators, per version: share of values they accept."""
    n = min(N, 20000)
    record("E12_validation_over_versions", n=n,
           results={label: _probe("validate", commit, n) for label, commit in VERSIONS.items()})


def e13_coverage():
    """How much of Afghanistan the address data covers, per province."""
    from pashto_toolkit.fake.providers.address.afghanistan import PROVINCES
    from pashto_toolkit.fake.providers.address.postcodes import CITY, DISTRICT
    from pashto_toolkit.fake.providers.address.villages import by_postcode

    villages = by_postcode()
    per_province = {}
    for (province, _), _, districts in PROVINCES:
        linked = [d for d, _ in districts[1:] if (province, d) in DISTRICT]
        codes = [c for d in linked for c in DISTRICT[(province, d)]]
        per_province[province] = {
            "districts": len(districts), "districts_with_postcode": len(linked) + 1,  # + the capital
            "city_postcodes": len(CITY[province]),
            "villages": sum(len(villages.get(c, [])) for c in codes),
        }
    record("E13_coverage", provinces=len(per_province),
           districts=sum(v["districts"] for v in per_province.values()),
           districts_with_postcode=sum(v["districts_with_postcode"] for v in per_province.values()),
           postcodes=sum(map(len, CITY.values())) + sum(map(len, DISTRICT.values())),
           villages=sum(v["villages"] for v in per_province.values()),
           provinces_with_villages=sum(1 for v in per_province.values() if v["villages"]),
           per_province=per_province)


def e14_faker_coherence():
    """The same coherence questions asked of Faker, judged by Faker's own tables."""
    from faker import Faker
    from faker.providers.address.en_US import Provider as UsAddress

    out = {"faker_version": md.version("faker")}
    n = min(N, 20000)
    for loc in ("en_US", "fa_IR"):
        fake = Faker(loc)
        fake.seed_instance(SEED)
        same = own = 0
        for _ in range(n):
            p = fake.profile()
            same += p["residence"] == p["address"]
            parts = [w.lower() for w in p["name"].replace(".", " ").split() if len(w) > 2]
            own += any(w in p["username"].lower() for w in parts)
        out[loc] = {"n": n, "residence_equals_address": same / n, "username_from_own_name": own / n}
    fake = Faker("en_US")
    fake.seed_instance(SEED)
    ranges = UsAddress.states_postcode
    checked = inside = 0
    for _ in range(n):
        m = re.search(r", ([A-Z]{2}) (\d{5})$", fake.address())
        if m and m.group(1) in ranges:
            lo, hi = ranges[m.group(1)]
            checked += 1
            inside += lo <= int(m.group(2)) <= hi
    out["en_US_zip_in_state"] = {"addresses_checked": checked, "rate": inside / checked}
    record("E14_faker_coherence", **out)


#: Index of the E15 record shown in the paper's form figure.
FIGURE_RECORD = 145


def e15_rendering():
    """Render generated ps_AF records in a real browser form and measure what a tester would check.

    Headless Chrome fills one form per record and reports, from the DOM:
    whether each value reads back unchanged (ZWNJ and Pashto digits included),
    which direction ``dir="auto"`` resolves to, and how many values overflow a
    fixed-width field. A screenshot of one record becomes a figure.
    """
    import html
    import shutil

    from pashto_toolkit import PashtoFaker

    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    if not chrome:
        record("E15_rendering", skipped="no Chrome or Chromium found")
        return
    n = min(N, 500)
    fake = PashtoFaker("ps_AF", seed=SEED)
    rows = []
    for _ in range(n):
        p = fake.profile(fields=["name", "address", "mail", "job"], safe_mail=True)
        p["phone"] = fake.mobile_number()
        rows.append(p)
    fields = ("name", "job", "address", "phone", "mail")
    labels = {"name": "نوم", "job": "دنده", "address": "پته", "phone": "ټلیفون", "mail": "برېښنالیک"}

    def form(i, row):
        inputs = "".join(
            f'<label>{labels[k]}<input dir="auto" data-k="{k}" value="{html.escape(row[k], quote=True)}"></label>'
            for k in fields)
        return f'<form dir="rtl" lang="ps" data-i="{i}">{inputs}</form>'

    data = json.dumps(rows, ensure_ascii=False)
    page = f"""<!DOCTYPE html><html lang="ps" dir="rtl"><head><meta charset="utf-8">
<style>
body{{font-family:"Noto Naskh Arabic",serif;margin:16px;background:#fff;color:#191919}}
form{{display:grid;grid-template-columns:auto;gap:6px;width:420px;padding:12px;border:1px solid #ccc;margin-bottom:8px}}
label{{display:grid;grid-template-columns:90px 300px;align-items:center;gap:8px;font-size:15px}}
input{{width:300px;box-sizing:border-box;font:inherit;font-size:15px;padding:3px 6px}}
</style></head><body>
{"".join(form(i, r) for i, r in enumerate(rows))}
<pre id="out" dir="ltr"></pre>
<script>
const rows = {data};
const keys = {json.dumps(fields)};
const res = {{n: rows.length, roundtrip_ok: 0, rtl: {{}}, ltr: {{}}, overflow: {{}}, max_chars: {{}}}};
for (const k of keys) {{ res.rtl[k] = 0; res.ltr[k] = 0; res.overflow[k] = 0; res.max_chars[k] = 0; }}
document.querySelectorAll("form").forEach(f => {{
  const row = rows[+f.dataset.i]; let ok = true;
  f.querySelectorAll("input").forEach(el => {{
    const k = el.dataset.k;
    if (el.value !== row[k]) ok = false;
    if (el.matches(":dir(rtl)")) res.rtl[k]++; else res.ltr[k]++;
    if (el.scrollWidth > el.clientWidth) res.overflow[k]++;
    res.max_chars[k] = Math.max(res.max_chars[k], [...row[k]].length);
  }});
  if (ok) res.roundtrip_ok++;
}});
document.getElementById("out").textContent = JSON.stringify(res);
</script></body></html>"""
    work = HERE / "data" / "e15"
    work.mkdir(parents=True, exist_ok=True)
    (work / "forms.html").write_text(page, encoding="utf-8")
    common = [chrome, "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
              f"--user-data-dir={work / 'profile'}"]
    dom = subprocess.run(common + ["--virtual-time-budget=5000", "--dump-dom", (work / "forms.html").as_uri()],
                         capture_output=True, text=True, timeout=180).stdout
    m = re.search(r'<pre id="out" dir="ltr">(.*?)</pre>', dom, re.S)
    res = json.loads(html.unescape(m.group(1))) if m else {"error": "no result in DOM"}
    # one record, alone, as the figure: record 146 of 500 (index 145), a rural
    # Paktika address chosen by the author from the generated records
    shown = FIGURE_RECORD
    (work / "one.html").write_text(page.replace("".join(form(i, r) for i, r in enumerate(rows)),
                                                form(shown, rows[shown]))
                                   .replace('<pre id="out" dir="ltr"></pre>', ""), encoding="utf-8")
    fig = HERE.parent / "latex" / "figures" / "form.png"
    subprocess.run(common + ["--force-device-scale-factor=2", "--window-size=470,250",
                             f"--screenshot={fig}", (work / "one.html").as_uri()],
                   capture_output=True, text=True, timeout=180)
    res["records_with_zwnj"] = sum(any("\u200c" in row[k] for k in fields) for row in rows)
    res["records_with_pashto_digits"] = sum(any(c in "۰۱۲۳۴۵۶۷۸۹" for c in row["address"]) for row in rows)
    res["chrome"] = subprocess.run([chrome, "--version"], capture_output=True, text=True).stdout.strip()
    res["field_width_px"] = 300
    res["example"] = rows[0]
    record("E15_rendering", **res)


def _cpu_model():
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def _ram_gb():
    try:
        kb = int(Path("/proc/meminfo").read_text().split()[1])
        return round(kb / 1024 ** 2, 1)
    except (OSError, ValueError, IndexError):
        return None


def main():
    random.seed(SEED)
    RESULTS["meta"] = {
        "date": date.today().isoformat(), "python": platform.python_version(),
        "platform": platform.platform(), "machine": platform.machine(), "n_samples": N, "seed": SEED,
        "pashto_toolkit": md.version("pashto-toolkit"),
        "cpu": _cpu_model(), "ram_gb": _ram_gb(),
        "validators": {m: md.version(m) for m in ("faker", "mimesis", "python-stdnum", "phonenumbers", "jdatetime")},
        "git_commit": subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=HERE, capture_output=True,
                                     text=True).stdout.strip(),
    }
    e1_locale_coverage()
    for loc in ("ps_AF", "en_AF"):
        e2_check_digits(loc)
        e3_phone_numbers(loc)
    e4_solar_calendar()
    e5_coordinates()
    e6_orthography()
    e7_reproducibility()
    e8_profiles()
    e9_performance()
    e10_inventory()
    e11_coherence()
    e12_validation_over_versions()
    e13_coverage()
    e14_faker_coherence()
    e15_rendering()
    (HERE / "results.json").write_text(json.dumps(RESULTS, indent=2, ensure_ascii=False, default=str),
                                       encoding="utf-8")
    print("wrote", HERE / "results.json")


if __name__ == "__main__":
    main()
