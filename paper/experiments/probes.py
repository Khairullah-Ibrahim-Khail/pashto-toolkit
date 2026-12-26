"""Checks that run against any version of the library, for before/after tables.

run_all.py starts this script in a fresh process whose PYTHONPATH points at
the ``src`` folder of the version being measured, so earlier versions are
measured with exactly the same code as the current one.

    python probes.py validate  <n>
    python probes.py coherence <n> <reference.json>

Prints one JSON object.
"""

import json
import re
import sys
from datetime import date

SEED = 2026


def _upc_e_to_upc_a(upc_e):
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


def validate(n):
    """Share of identifiers and phone numbers that independent validators accept."""
    import phonenumbers
    from stdnum import bic, ean, isbn, luhn
    from stdnum.iso7064 import mod_97_10

    from pashto_toolkit import PashtoFaker

    f = PashtoFaker("en_AF", seed=SEED)

    def phone_ok(v):
        try:
            return phonenumbers.is_valid_number(phonenumbers.parse(v, "AF"))
        except phonenumbers.NumberParseException:
            return False

    def isbn13_ok(v):
        # valid check digit, in Afghanistan's registration group
        return isbn.is_valid(v) and v.replace("-", "").startswith("9789936")

    checks = {
        "National ID (Luhn)": (lambda: f.afghan_id(separator=""), luhn.is_valid),
        "Card number (Luhn)": (f.credit_card_number, luhn.is_valid),
        "EAN-13": (f.ean13, ean.is_valid),
        "EAN-8": (f.ean8, ean.is_valid),
        "UPC-A": (f.upc_a, lambda v: ean.is_valid("0" + v)),
        "UPC-E": (f.upc_e, lambda v: ean.is_valid("0" + _upc_e_to_upc_a(v))),
        "ISBN-13, Afghan group": (f.isbn13, isbn13_ok),
        "ISBN-10": (f.isbn10, isbn.is_valid),
        "IBAN (MOD 97-10)": (f.iban, lambda v: mod_97_10.is_valid(v[4:] + v[:4])),
        "SWIFT/BIC": (f.swift, bic.is_valid),
        "Phone number": (f.phone_number, phone_ok),
        "E.164 number": (f.e164, phone_ok),
    }
    out = {}
    for name, (gen, ok) in checks.items():
        good = 0
        for _ in range(n):
            try:
                good += bool(ok(gen()))
            except Exception:  # an exception counts as an invalid value
                pass
        out[name] = good / n
    return out


def _slug(text):
    return re.sub(r"[^a-z0-9]+", "", text.lower())


def coherence(n, reference_path):
    """Share of records that pass each coherence rule, against official tables."""
    from pashto_toolkit import PashtoFaker

    ref = json.load(open(reference_path, encoding="utf-8"))
    owner = {code: tuple(place) for code, place in ref["postcode_owner"].items()}
    ap_province = ref["afghan_post_province"]
    kabul_streets = ref["kabul_streets"]
    latin_family = ref["latin_family"]
    female_only = set(ref["female_only_pa"])
    male_only = set(ref["male_only_pa"])

    en = PashtoFaker("en_AF", seed=SEED)
    official = in_province = in_place = kabul_ok = 0
    for _ in range(n):
        address = en.address()
        found = re.findall(r"\b\d{4,6}\b", address)
        code = next((c for c in found if c in ap_province), None)
        if code:
            official += 1
            in_province += f"{ap_province[code]} Province" in address
        if code in owner:
            province, locality = owner[code]
            in_place += province in address and locality in address
        street = next((s for s in kabul_streets if s in address), None)
        kabul_ok += street is None or "Kabul" in address

    from pashto_toolkit import LOCALES

    # versions before the rename called the Pashto-script locale pa_AF
    pa = PashtoFaker("ps_AF" if "ps_AF" in LOCALES else "pa_AF", seed=SEED)
    today = date.today()
    same_home = working_age = own_username = sex_ok = 0
    for _ in range(n):
        p = pa.profile()
        same_home += p["residence"] == p["address"]
        b = p["birthdate"]
        age = today.year - b.year - ((today.month, today.day) < (b.month, b.day))  # calendar age
        working_age += 18 <= age <= 65
        words = p["name"].split()
        # a name in both lists is spelled by the person's sex (لمر: Lmar, Lamar)
        own, other = ("latin_female", "latin_male") if p["sex"] == "F" else ("latin_male", "latin_female")
        latin_first = {**ref[other], **ref[own]}
        derived = None
        for start in range(len(words)):
            for cut in range(start + 1, len(words)):
                first, last = " ".join(words[start:cut]), " ".join(words[cut:])
                if first in latin_first and last in latin_family:
                    derived = _slug(latin_first[first]) + "." + _slug(latin_family[last])
                    break
            if derived:
                break
        own_username += bool(derived) and p["username"].startswith(derived)
        # the given name runs up to the family name (the last word), after an
        # optional title; a family name such as قاسم is also a man's given name,
        # and a part of a two-word name (سپین of سپین ګل) is not a name on its own
        given = {" ".join(words[i:-1]) for i in range(len(words) - 1)}
        wrong = given & (male_only if p["sex"] == "F" else female_only)
        sex_ok += not wrong
    return {
        "n": n,
        "Postcode is an official Afghan Post code": official / n,
        "Postcode lies in the address's province (Afghan Post)": in_province / n,
        "Postcode belongs to the address's district (link table)": in_place / n,
        "Kabul street appears only in Kabul": kabul_ok / n,
        "Username built from the person's own name": own_username / n,
        "Given name matches the recorded sex": sex_ok / n,
        "Residence and address are one place": same_home / n,
        "Person with a job is of working age (18-65)": working_age / n,
    }


if __name__ == "__main__":
    kind, count = sys.argv[1], int(sys.argv[2])
    result = validate(count) if kind == "validate" else coherence(count, sys.argv[3])
    print(json.dumps(result))
