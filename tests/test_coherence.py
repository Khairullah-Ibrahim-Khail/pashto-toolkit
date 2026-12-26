"""Every generated record describes one real, consistent person or place.

Fake data must not be random parts glued together: a Farah address may not
carry a Kabul street, a postcode must belong to its district, a username
must come from the person's own name, and a person with a job is an adult.
"""

import re
from datetime import date

import pytest

from pashto_toolkit import PashtoFaker
from pashto_toolkit.fake.providers import provider_class
from pashto_toolkit.fake.providers.address.afghanistan import (
    KABUL_STREETS,
    PROVINCES,
    postcode_tables,
)
from pashto_toolkit.fake.providers.address.postcodes import CITY, DISTRICT
from pashto_toolkit.fake.providers.address.villages import by_postcode
from pashto_toolkit.fake.providers.person.names import (
    FAMILY_NAMES,
    FEMALE_FIRST_NAMES,
    MALE_FIRST_NAMES,
)

N = 3000
TO_WESTERN = str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")
LOCALES = ("ps_AF", "en_AF")


def _index(locale):
    return 0 if locale == "en_AF" else 1


VILLAGES = by_postcode()


def _parse(address, locale):
    """``(first line, postcode, locality, province)`` of one address.

    The first line is "house-number street" in a city and the village in
    the countryside.
    """
    provider = provider_class("address", locale)
    first, place_part, province_part = address.split(provider.separator)
    postcode, locality = place_part.split(" ", 1)
    province = province_part[: -len(provider.province_word) - 1]
    return first, postcode.translate(TO_WESTERN), locality, province


# --- the postcode table itself -------------------------------------------
def test_every_province_has_official_city_postcodes():
    assert len(CITY) == 34
    for province, codes in CITY.items():
        assert codes, province
        assert len({code[:2] for code in codes}) == 1, f"{province} has two province prefixes"
        assert all(re.fullmatch(r"\d{6}", c) and 1 <= int(c[2:4]) <= 50 for c in codes), province


def test_district_postcodes_carry_their_provinces_prefix_and_are_not_shared():
    owner = {}
    for (province, district), codes in DISTRICT.items():
        for code in codes:
            assert code[:2] == CITY[province][0][:2], (province, district, code)
            assert 51 <= int(code[2:4]) <= 99, (province, district, code)
            assert owner.setdefault(code, (province, district)) == (province, district), code


def test_districts_without_a_confirmed_postcode_are_few_and_known():
    """Only districts no source could link to an Afghan Post district."""
    missing = {(p[0], d[0]) for p, _, ds in PROVINCES for d in ds[1:]} - set(DISTRICT)
    assert missing == {("Balkh", "Khulm"), ("Ghazni", "Khogyani"), ("Zabul", "Kakar"), ("Zabul", "Suri")}


# --- addresses --------------------------------------------------------------
@pytest.mark.parametrize("locale", LOCALES)
def test_every_address_is_one_real_place(locale):
    fake = PashtoFaker(locale, seed=1)
    provider = provider_class("address", locale)
    city_codes, district_codes = postcode_tables(locale)
    capitals = provider.cities
    kabul_only = {s[_index(locale)] for s in KABUL_STREETS}
    for _ in range(N):
        address = fake.address()
        first, postcode, locality, province = _parse(address, locale)
        assert province in capitals, address
        if locality == capitals[province]:
            assert postcode in city_codes[province], address
            house, street = first.split(" ", 1)
            assert house.translate(TO_WESTERN).isdigit(), address
            if street in kabul_only:
                assert locality == provider.kabul, f"a Kabul street outside Kabul city: {address}"
        else:
            assert locality.endswith(" " + provider.district_word), address
            district = locality[: -len(provider.district_word) - 1]
            assert district in provider.districts[province], address
            assert postcode in district_codes[(province, district)], address
            # a rural address names a real village inside that postcode area
            villages = {pair[_index(locale)] for pair in VILLAGES.get(postcode, [])}
            if villages:
                assert first in villages, f"{first!r} is not a village of {postcode}: {address}"


def test_both_locales_describe_the_same_places():
    """Seeded alike, ps_AF and en_AF give the same place in two scripts."""
    pa, en = PashtoFaker("ps_AF", seed=9), PashtoFaker("en_AF", seed=9)
    for _ in range(300):
        p = _parse(pa.address(), "ps_AF")
        e = _parse(en.address(), "en_AF")
        assert p[1] == e[1], (p, e)
        if p[0][0].translate(TO_WESTERN).isdigit():
            assert p[0].split(" ")[0].translate(TO_WESTERN) == e[0].split(" ")[0], (p, e)
        else:
            assert (e[0], p[0]) in VILLAGES[e[1]], (p, e)


def test_pashto_addresses_use_pashto_digits():
    fake = PashtoFaker("ps_AF", seed=2)
    for _ in range(500):
        assert not re.search(r"[0-9]", fake.address())
        assert re.fullmatch(r"[۰-۹]{6}", fake.postcode())


# --- people -----------------------------------------------------------------
def _slug(latin):
    return ".".join(re.sub(r"[^a-z0-9]+", "", part.lower()) for part in latin)


@pytest.mark.parametrize("locale", LOCALES)
def test_username_is_built_from_the_persons_own_name(locale):
    i = _index(locale)
    male = {pair[i]: pair[0] for pair in MALE_FIRST_NAMES}
    female = {pair[i]: pair[0] for pair in FEMALE_FIRST_NAMES}
    family = {pair[i]: pair[0] for pair in FAMILY_NAMES}
    fake = PashtoFaker(locale, seed=4)
    for _ in range(N):
        record = fake.simple_profile()
        given = male if record["sex"] == "M" else female
        words = record["name"].split()
        expected = None
        # an honorific may come first, so try every start word
        for start in range(len(words)):
            for cut in range(start + 1, len(words)):
                first, last = " ".join(words[start:cut]), " ".join(words[cut:])
                if first in given and last in family:
                    expected = _slug((given[first], family[last]))
                    break
            if expected:
                break
        assert expected, f"name not from the table: {record['name']}"
        assert re.fullmatch(re.escape(expected) + r"\d{1,3}", record["username"]), record
        assert record["mail"].startswith(record["username"] + "@"), record


@pytest.mark.parametrize("locale", LOCALES)
def test_a_profile_lives_at_one_address_and_works_at_working_age(locale):
    fake = PashtoFaker(locale, seed=6)
    today = date.today()
    for _ in range(1000):
        record = fake.profile()
        assert record["residence"] == record["address"], record
        born = record["birthdate"]
        age = today.year - born.year - ((today.month, today.day) < (born.month, born.day))
        assert 18 <= age <= 65, f"{record['job']!r} at age {age}"


@pytest.mark.parametrize("pairs", [MALE_FIRST_NAMES, FEMALE_FIRST_NAMES, FAMILY_NAMES])
def test_each_name_is_listed_once_in_each_script(pairs):
    for column in (0, 1):
        names = [pair[column] for pair in pairs]
        repeated = {n for n in names if names.count(n) > 1}
        assert not repeated, repeated


def test_no_womens_name_is_in_the_mens_list_by_mistake():
    """Regression: 40 women's names (زرشاله, ژالۍ, سحر ګل...) sat in the men's list."""
    male = {p[1] for p in MALE_FIRST_NAMES}
    for name in ("ځالنده", "زرمینه", "ژالۍ", "ګل غوټۍ", "مینا", "سحر ګل", "زرشاله", "بله نشته"):
        assert name not in male, name


@pytest.mark.parametrize("pairs", [MALE_FIRST_NAMES, FEMALE_FIRST_NAMES, FAMILY_NAMES])
def test_a_one_word_name_is_one_word_in_pashto(pairs):
    """Amanullah is امان‌الله: joined by a ZWNJ, not split by a space.

    A ZWNJ is used only after a letter that would otherwise join the next
    one; after ر, د, ا and the like the parts are simply written together.
    """
    joining_breaks = set("اآدذرزژړډږوۍء")
    for latin, pashto in pairs:
        if " " not in latin:
            assert " " not in pashto, (latin, pashto)
        for i, char in enumerate(pashto):
            if char == "\u200c":
                assert pashto[i - 1] not in joining_breaks, f"needless ZWNJ in {pashto!r}"


def test_villages_are_standard_pashto_and_lie_in_linked_postcode_areas():
    """Every village: a linked rural postcode, Pashto letters, matched pair."""
    rural = {code for codes in DISTRICT.values() for code in codes}
    assert len(VILLAGES) > 350
    assert sum(map(len, VILLAGES.values())) > 15000
    for code, pairs in VILLAGES.items():
        assert code in rural, code
        for latin, pashto in pairs:
            assert re.fullmatch(r"[A-Za-z][A-Za-z' \-]+", latin), latin
            assert not set(pashto) & set("كىگہھٹڈڑے"), pashto
            for word in pashto.replace("\u200c", " ").split():
                assert "ي" not in word[:-1], pashto
            if " " not in latin:
                assert " " not in pashto, (latin, pashto)


def test_villages_reach_every_province():
    provinces = {key[0] for key, codes in DISTRICT.items() if any(code in VILLAGES for code in codes)}
    assert len(provinces) == 34, sorted(provinces)


def test_job_is_the_same_in_both_scripts():
    """One seed gives one person: the job must not change with the script."""
    from pashto_toolkit.fake.providers.job.jobs import JOBS

    english = dict((pashto, latin) for latin, pashto in JOBS)
    assert len(english) == len(JOBS) == len({latin for latin, _ in JOBS})
    for seed in range(300):
        pa = PashtoFaker("ps_AF", seed=seed).profile(fields=["job"])["job"]
        en = PashtoFaker("en_AF", seed=seed).profile(fields=["job"])["job"]
        assert english[pa] == en, (seed, pa, en)


@pytest.mark.parametrize("locale", ["ps_AF", "en_AF"])
def test_safe_mail_never_leaves_the_reserved_test_domains(locale):
    """example.com/.net/.org are reserved for testing (RFC 2606); example.af is not."""
    reserved = ("@example.com", "@example.net", "@example.org")
    fake = PashtoFaker(locale, seed=3)
    for _ in range(500):
        assert fake.safe_email().endswith(reserved)
        person = fake.profile(fields=["username", "mail"], safe_mail=True)
        assert person["mail"] == person["username"] + person["mail"][len(person["username"]):]
        assert person["mail"].endswith(reserved)
        assert fake.simple_profile(safe_mail=True)["mail"].endswith(reserved)
