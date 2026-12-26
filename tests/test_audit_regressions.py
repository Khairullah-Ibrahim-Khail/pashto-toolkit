"""Regressions for the defects found in the December 2026 audit.

Every test here failed before its fix. The check-digit tests compute the
expected digit with their own code rather than the package's, so an error in
pashto_toolkit.fake.checksums cannot hide itself.
"""

import re
from datetime import date

import pytest

from pashto_toolkit import PashtoFaker
from pashto_toolkit.fake.providers import LOCALES, provider_class
from pashto_toolkit.fake.providers.address.afghanistan import PROVINCES
from pashto_toolkit.fake.providers.barcode import upc_e_to_upc_a_body
from pashto_toolkit.fake.providers.geo.en_AF import inside
from pashto_toolkit.fake.providers.passport.en_AF import add_years
from pashto_toolkit.fake.solar import to_solar

N = 3000


@pytest.fixture(params=LOCALES)
def fake(request):
    return PashtoFaker(request.param, seed=2026)


# --- independent check-digit implementations --------------------------------
def gs1_ok(code: str) -> bool:
    """GS1 mod-10 over EAN-8, UPC-A (12) and EAN-13: weights 3,1 from the right."""
    digits = [int(c) for c in code]
    body, check = digits[:-1], digits[-1]
    total = sum(d * (3 if i % 2 == 0 else 1) for i, d in enumerate(reversed(body)))
    return (10 - total % 10) % 10 == check


def isbn13_ok(code: str) -> bool:
    digits = [int(c) for c in code.replace("-", "")]
    return len(digits) == 13 and sum(d * (1 if i % 2 == 0 else 3) for i, d in enumerate(digits)) % 10 == 0


def isbn10_ok(code: str) -> bool:
    chars = code.replace("-", "")
    values = [10 if c == "X" else int(c) for c in chars]
    return len(values) == 10 and sum((10 - i) * v for i, v in enumerate(values)) % 11 == 0


# --- phone numbers ---------------------------------------------------------------
def test_e164_always_carries_the_afghan_country_code(fake):
    """It once stripped the trunk 0 and forgot the +93: '+776031372'."""
    for _ in range(N):
        value = fake.e164()
        assert re.fullmatch(r"\+93\d{9}", value), value


def test_every_phone_number_has_nine_national_digits(fake):
    """Landlines were generated one digit short: '020 ### ###'."""
    for _ in range(N):
        number = fake.phone_number()
        digits = re.sub(r"\D", "", number)
        national = digits[2:] if number.startswith("+93") else digits[1:]
        assert len(national) == 9, number


def test_mobile_number_is_never_a_landline(fake):
    for _ in range(N):
        assert re.fullmatch(r"(\+93 |0)7\d\d \d{3} \d{3}", fake.mobile_number())


# --- barcodes ----------------------------------------------------------------------
@pytest.mark.parametrize("formatter", ["ean", "ean8", "ean13", "upc_a", "localized_ean",
                                       "localized_ean8", "localized_ean13"])
def test_gs1_codes_have_a_correct_check_digit(fake, formatter):
    """upc_a() sliced the first digit off an EAN-13 and kept its check digit."""
    for _ in range(N):
        code = fake.format(formatter)
        assert code.isdigit() and gs1_ok(code), code


def test_upc_a_is_twelve_digits(fake):
    assert all(len(fake.upc_a()) == 12 for _ in range(200))


def test_no_egyptian_gs1_prefix():
    """en_AF hardcoded 622, which GS1 assigns to Egypt."""
    fake = PashtoFaker("en_AF", seed=1)
    assert sum(fake.ean13().startswith("622") for _ in range(2000)) < 20


def test_upc_e_expansion_matches_the_gs1_reference():
    """UPC-E 04252614 is the zero-suppressed form of UPC-A 042100005264."""
    assert upc_e_to_upc_a_body("0425261") + "4" == "042100005264"


def test_upc_e_check_digit_is_that_of_its_upc_a(fake):
    """It was computed over the seven UPC-E digits, wrong 43% of the time."""
    for _ in range(N):
        code = fake.upc_e()
        assert len(code) == 8
        assert gs1_ok(upc_e_to_upc_a_body(code[:7]) + code[7]), code


# --- ISBN --------------------------------------------------------------------------
def test_isbns_are_in_afghanistans_registration_group(fake):
    """They used groups 0 and 969 (Pakistan), and 979-0, which is music."""
    for _ in range(N):
        assert fake.isbn13().startswith("978-9936-")
        assert fake.isbn10().startswith("9936-")


def test_isbn_check_digits(fake):
    for _ in range(N):
        assert isbn13_ok(fake.isbn13())
        assert isbn10_ok(fake.isbn10())


def test_sbn9_is_a_group_zero_isbn10_without_its_zero(fake):
    """Its check character used ISBN-10 weights over eight digits."""
    for _ in range(N):
        assert isbn10_ok("0" + fake.sbn9(separator=""))


# --- passports ---------------------------------------------------------------------
def test_add_years_handles_29_february():
    assert add_years(date(2024, 2, 29), 10) == date(2034, 2, 28)
    assert add_years(date(2024, 2, 29), 4) == date(2028, 2, 29)


def test_passport_issued_on_29_february_does_not_crash(fake, monkeypatch):
    """issue_date.replace(year=...) raised ValueError for a leap-day issue."""
    monkeypatch.setitem(fake._formatters, "date_between_dates", lambda start, end: date(2024, 2, 29))
    issued, expires = fake.passport_dates(date(1980, 1, 1))
    assert issued == date(2024, 2, 29)
    assert expires in (date(2029, 2, 28), date(2034, 2, 28))


def test_passport_full_never_raises(fake):
    for _ in range(20000):
        fake.passport_full()


def test_passport_validity_is_five_or_ten_years(fake):
    """The US rule left a validity of 26 minus the holder's age: 1-9 years."""
    today = date.today()
    for _ in range(N):
        birthday = fake.date_of_birth()
        issued, expires = fake.passport_dates(birthday)
        assert expires == add_years(issued, 5) or expires == add_years(issued, 10)
        assert birthday <= issued <= today < expires
        if (today - birthday).days < 18 * 365:
            assert expires == add_years(issued, 5), "a minor's passport runs for five years"


def test_passport_numbers_start_with_p_or_o(fake):
    for _ in range(N):
        assert re.fullmatch(r"[PO]\d{8}", fake.passport_number())


def test_passport_gender_seed_does_not_reset_the_generator():
    a, b = PashtoFaker(seed=5), PashtoFaker(seed=5)
    a.name()
    b.name()
    b.passport_gender(seed=99)
    assert a.name() == b.name()
    assert PashtoFaker().passport_gender(seed=99) == PashtoFaker().passport_gender(seed=99)


# --- coordinates -------------------------------------------------------------------
@pytest.mark.parametrize("place, lat, lon, expected", [
    ("Kabul", 34.53, 69.17, True), ("Kandahar", 31.61, 65.71, True), ("Herat", 34.35, 62.20, True),
    ("Mazar-e Sharif", 36.71, 67.11, True), ("Wakhan", 37.0, 73.5, True), ("Zaranj", 30.96, 61.86, True),
    ("Peshawar", 34.01, 71.58, False), ("Quetta", 30.18, 67.00, False), ("Mashhad", 36.30, 59.60, False),
    ("Dushanbe", 38.56, 68.79, False), ("Termez", 37.22, 67.28, False),
])
def test_the_outline_polygon(place, lat, lon, expected):
    """The outline follows Natural Earth's de facto lines (the Durand Line, فرضي کرښه, in the east and south)."""
    assert inside(lat, lon, provider_class("geo", "en_AF").outline) is expected, place


def test_local_latlng_is_inside_afghanistan(fake):
    """It drew from a rectangle, about half of which is in neighbouring countries."""
    outline = provider_class("geo", "en_AF").outline
    for _ in range(N):
        lat, lon = fake.local_latlng()
        assert inside(float(lat), float(lon), outline), (lat, lon)


# --- calendar ----------------------------------------------------------------------
@pytest.mark.parametrize("gregorian, solar", [
    (date(2024, 3, 20), (1403, 1, 1)), (date(2024, 3, 19), (1402, 12, 29)),
    (date(2025, 3, 20), (1403, 12, 30)), (date(2025, 3, 21), (1404, 1, 1)),
    (date(2021, 8, 15), (1400, 5, 24)), (date(2001, 9, 11), (1380, 6, 20)),
    (date(1970, 1, 1), (1348, 10, 11)),
])
def test_solar_calendar_conversion(gregorian, solar):
    assert to_solar(gregorian) == solar


def test_month_name_follows_the_locale_calendar(fake, monkeypatch):
    """pa_AF gives the Pashto solar month; en_AF gives the Gregorian month."""
    names = provider_class("date_time", fake.current_locale).month_names
    monkeypatch.setitem(fake._formatters, "date_object", lambda: date(2026, 1, 15))
    for provider in fake.providers:
        if hasattr(provider, "month_names") and provider.month_names:
            monkeypatch.setattr(provider, "date_object", lambda: date(2026, 1, 15))
    expected = "January" if fake.current_locale == "en_AF" else "مرغومی"  # 15 Jan is in مرغومی
    assert fake.month_name() == expected
    assert names[1] == ("January" if fake.current_locale == "en_AF" else "وری")


# --- districts -----------------------------------------------------------------------
def _where(name_en):
    return {province[0] for province, _, ds in PROVINCES for d in ds if d[0] == name_en}


@pytest.mark.parametrize("district, province", [
    ("Chisht-e Sharif", "Herat"), ("Saydabad", "Maidan Wardak"), ("Arghistan", "Kandahar"),
    ("Nawur", "Ghazni"), ("Shirin Tagab", "Faryab"), ("Balkhab", "Sar-e Pol"), ("Kama", "Nangarhar"),
    ("Kahmard", "Bamyan"), ("Wama", "Nuristan"), ("Fayzabad", "Badakhshan"),
])
def test_districts_misfiled_before_are_in_their_own_province(district, province):
    assert province in _where(district), district
    if district not in ("Fayzabad",):          # Fayzabad is also a Jowzjan district
        assert _where(district) == {province}, f"{district} is listed under {_where(district)}"


@pytest.mark.parametrize("district", ["Shindand", "Kohsan", "Maiwand", "Daman", "Chahar Asyab",
                                      "Khak-e Jabbar", "Marjah", "Feroz Nakhchir", "Dara-e Nur"])
def test_districts_missing_before_are_present(district):
    assert _where(district), district


def test_both_locales_describe_the_same_districts():
    pa = provider_class("address", "pa_AF")
    en = provider_class("address", "en_AF")
    assert len(pa.provinces) == len(en.provinces) == 34
    for p_pa, p_en in zip(pa.provinces, en.provinces, strict=True):
        assert len(pa.districts[p_pa]) == len(en.districts[p_en]), p_en


def test_no_district_is_listed_twice_in_a_province():
    for province, capital, districts in PROVINCES:
        for i in (0, 1):
            names = [d[i] for d in districts]
            assert len(names) == len(set(names)), province[0]
        assert districts[0] == capital, f"{province[0]}: the centre district comes first"


def test_pashto_addresses_use_the_arabic_comma_and_say_ولسوالي():
    fake = PashtoFaker("pa_AF", seed=3)
    for _ in range(500):
        value = fake.address()
        assert "," not in value and "،" in value, value
        assert "ولسوالی" not in value, value


# --- names ---------------------------------------------------------------------------
def test_kinship_words_are_not_honorifics():
    """'Nia Kalsoom' read as 'Grandmother Kalsoom'."""
    titles = set(provider_class("person", "en_AF").prefixes_female)
    assert not titles & {"Nia", "Mor", "Khor", "Tror", "Peghla"}


def test_no_iranian_or_place_name_surnames():
    surnames = set(provider_class("person", "en_AF").last_names)
    assert not surnames & {"Khomeini", "Pahlavi", "Shirazi", "Tehrani", "Qazvini", "Isfahani",
                           "Tabatabaei", "Jalalabad", "Nangarhar", "Dari", "Farsi", "Nimruz"}


def test_titles_are_not_given_names():
    pa = provider_class("person", "pa_AF")
    en = provider_class("person", "en_AF")
    assert not set(pa.pashto_male_first_names) & {"ښاغلې", "پوهاند", "حاجی", "ملا", "خان"}
    assert not set(en.pashto_male_first_names) & {"Haji", "Mullah", "Khan", "Grant", "Abdul"}


def test_feminine_names_end_in_the_standard_letter():
    """ملالي / ملالئ / ملالۍ were all listed; the standard ending is ۍ."""
    for name in provider_class("person", "pa_AF").pashto_female_first_names:
        assert not re.search(r"(ئ|یي|ئي)$", name), name


def test_masculine_names_do_not_end_in_a_feminine_letter():
    for name in provider_class("person", "pa_AF").pashto_male_first_names:
        assert not re.search(r"[ېۍئ]$", name), name


def test_names_never_stack_two_word_titles():
    fake = PashtoFaker("pa_AF", seed=4)
    for _ in range(5000):
        assert "بي بي بي بي" not in fake.name()


# --- other data ----------------------------------------------------------------------
def test_both_locales_list_the_same_banks():
    assert len(provider_class("bank", "pa_AF").banks) == len(provider_class("bank", "en_AF").banks)


def _colour_keys(locale):
    import inspect
    source = inspect.getsource(provider_class("color", locale))
    return re.findall(r'\("([^"]+)", "#[0-9A-Fa-f]{6}"\)', source)


@pytest.mark.parametrize("locale", LOCALES)
def test_no_colour_name_is_defined_twice(locale):
    """A repeated key in the OrderedDict silently replaced the earlier colour."""
    keys = _colour_keys(locale)
    assert len(keys) == len(set(keys)), sorted(k for k in set(keys) if keys.count(k) > 1)


def test_pashto_colours_use_pashto_colour_words():
    for name in _colour_keys("pa_AF"):
        assert not re.search(r"سبز|آبی|تیره|روشن", name), name


def test_pashto_jobs_hold_no_known_non_occupations():
    jobs = set(provider_class("job", "pa_AF").jobs)
    assert not jobs & {"تخم", "رنګ", "حلوا", "کتابتون", "مینځل", "اوبدل", "زیور", "عطر", "پوسته",
                       "کارګران", "پیلوټ", "ده ژوند محافظ"}


# --- Pashto only: day names, no Persian/Dari names, Afghan orthography ---------------
def test_day_names_pashto_in_pa_af_english_in_en_af():
    assert provider_class("date_time", "pa_AF").day_names == (
        "پیلنۍ", "یونۍ", "دونۍ", "منځنۍ", "څلورنۍ", "پینځنۍ", "جمعه")
    assert provider_class("date_time", "en_AF").day_names == (
        "Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday")


def test_there_are_no_tajik_name_pools():
    person = provider_class("person", "en_AF")
    assert not hasattr(person, "tajik_male_first_names")
    assert not hasattr(person, "tajik_female_first_names")


PERSIAN_NAMES_PA = {
    "فرهاد", "فریدون", "بهرام", "جمشید", "بابک", "پرویز", "رستم", "سهراب", "اسفندیار", "جهانګیر",
    "روشان", "پروین", "فرشته", "فرحناز", "مهناز", "جهان آرا", "ماه جبین", "ماه نور", "مهوش", "بانو",
    "نازنینه", "پری زاد", "شېرین", "نسرین", "بنفشه", "احمدزاده", "شیرزاد", "زند",
}
PERSIAN_NAMES_EN = {
    "Farhad", "Farihund", "Bahram", "Jamshed", "Babak", "Parwiz", "Rustam", "Sohrab", "Asfandyar",
    "Jahangir", "Parwin", "Fereshta", "Farahnaz", "Mahnaz", "Jahanara", "Mahjabin", "Mahnur", "Mahwish",
    "Bano", "Nazanina", "Parizad", "Nasreen", "Banafsha", "Hosseini", "Kazemi", "Rostami", "Khorasani",
    "Jafari", "Hashemi", "Nadiri", "Zand",
}


@pytest.mark.parametrize("locale,banned", [("pa_AF", PERSIAN_NAMES_PA), ("en_AF", PERSIAN_NAMES_EN)])
def test_no_persian_or_dari_names(locale, banned):
    person = provider_class("person", locale)
    pools = ("pashto_male_first_names", "pashto_female_first_names", "last_names",
             "male_first_names", "female_first_names", "last_names_email")
    names = set().union(*(set(getattr(person, p, ())) for p in pools))
    assert not names & banned, sorted(names & banned)


def test_no_persian_zada_suffix():
    assert "زاده" not in provider_class("person", "pa_AF").suffixes
    assert "zada" not in provider_class("person", "en_AF").suffixes


def test_final_i_is_written_with_ye_with_dots():
    names = set(provider_class("person", "pa_AF").pashto_male_first_names)
    assert {"سامي", "زکي", "صافي", "ولي"} <= names
    assert not names & {"سامی", "زکی", "صافی", "ولی"}


# --- found by the paper experiments (independent validators) -------------------------
def test_landline_subscriber_number_never_starts_with_0_or_1(fake):
    """libphonenumber's Afghan fixed-line pattern requires a first subscriber digit of 2-9."""
    for _ in range(3000):
        digits = re.sub(r"\D", "", fake.phone_number())
        national = digits[2:] if digits.startswith("93") else digits[1:]
        if not national.startswith("7"):
            assert national[2] in "23456789", national


def test_local_points_keep_a_margin_from_the_outline_edge():
    from pashto_toolkit.fake.providers.geo.en_AF import Provider as Geo
    from pashto_toolkit.fake.providers.geo.en_AF import distance_to_edge_km

    fake = PashtoFaker("en_AF", seed=5)
    for _ in range(500):
        lat, lon = map(float, fake.local_latlng())
        assert distance_to_edge_km(lat, lon, Geo.outline) >= Geo.edge_margin_km
