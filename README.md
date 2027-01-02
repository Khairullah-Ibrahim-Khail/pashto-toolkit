# Pashto Toolkit

[![PyPI](https://img.shields.io/pypi/v/pashto-toolkit)](https://pypi.org/project/pashto-toolkit/)
[![Python](https://img.shields.io/pypi/pyversions/pashto-toolkit)](https://pypi.org/project/pashto-toolkit/)
[![Tests](https://github.com/Khairullah-Ibrahim-Khail/pashto-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/Khairullah-Ibrahim-Khail/pashto-toolkit/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://github.com/Khairullah-Ibrahim-Khail/pashto-toolkit/blob/main/LICENSE)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25658400.svg)](https://doi.org/10.5281/zenodo.25658400)

Realistic Afghan test data, in Pashto script and in Latin script with common Afghan English spellings.

No dependencies. Nothing to configure. Seed it and a run repeats exactly.

```python
from pashto_toolkit import PashtoFaker

fake = PashtoFaker()                  # ps_AF, Pashto script

fake.name()                           # 'ریشتین اشرف'
fake.province()                       # 'پروان'
fake.phone_number()                   # '+93 789 328 792'
fake.afghan_id()                      # '8421-809-679-293'
fake.bank_name()                      # 'د افغانستان بانک'
fake.pricetag()                       # '103 ؋'
```

The same data in Latin script, for systems that cannot store Pashto script:

```python
fake = PashtoFaker("en_AF")

fake.name()                           # 'Sahim Wardaki'
fake.province()                       # 'Samangan'
fake.city()                           # 'Charikar'
```

## Install

```bash
pip install pashto-toolkit
```

Python 3.10 or newer. There are no runtime dependencies — the generator, the
check-digit algorithms and all the data are part of the package.

## Why this exists

Reach for a general-purpose faker and an Afghan record comes out looking
American: a US ZIP code, a dollar price tag, Gregorian month names, a name
drawn from a census of Ohio. That is no use for testing a system that will
hold Afghan data.

Everything here is Afghan: the 34 provinces with their real districts and
capitals, the mobile ranges the networks actually use, the banks that
actually operate, the solar calendar, the afghani, and a 13-digit national ID
number. Its Luhn check digit is this library's own convention: the official
e-Tazkira numbering scheme is not published, so the numbers are not real
Tazkira numbers.

## The two locales

| | `ps_AF` | `en_AF` |
|---|---|---|
| Script | Pashto, Arabic script | Latin script, common Afghan English spellings |
| For | Afghan-facing systems, Pashto UI, right-to-left rendering | systems that cannot store Pashto script, logs, URLs, legacy databases |

`ps` is the ISO 639-1 code for Pashto. Early development versions called
the Pashto locale "pa_AF"; that name still works but warns, because `pa` is
the code for Punjabi. `en_AF` is this library's name for Afghan data written in
the Latin script.

Both locales read the same tables. Places, banks and the calendar are shared,
and every personal name is stored once as a pair, Pashto and Latin, so a
`ps_AF` name and its `en_AF` spelling are the same person: seeded alike, the
two locales produce the same people at the same addresses, in two scripts.
Side by side:

| | `ps_AF` | `en_AF` |
|---|---|---|
| `name()` | روښان وردګي | Roshan Wardaki |
| `province()` | پروان | Parwan |
| `city(province)` | چاریکار | Charikar |
| `district(province)` | شینواري | Shinwari |
| `street_name()` | شهیدانو کوڅه | Martyrs Street |
| `address()` | ۳۱ دویمه کوڅه، ۱۹۰۵۰۱ شبرغان، جوزجان ولایت | 31 Street 2, 190501 Sheberghan, Jowzjan Province |
| `bank_name()` | نوی کابل بانک | New Kabul Bank |
| `job()` | د سفر نماینده | Travel Agent |
| `month_name()` | سلواغه | February |
| `day_of_week()` | دونۍ | Monday |
| `color_name()` | آبي بنفش | Blue Violet |
| `currency_name()` | چینایي یوان | Chinese yuan |
| `word()` | خواړه | matter |
| `pricetag()` | 390,810 ؋ | AFN 390,810 |

Values that are machine-readable in real life stay Latin in both locales,
because that is what they are: email addresses, usernames, domains,
SWIFT/BIC codes, IBANs, licence plates, barcodes, card numbers.

| | both locales |
|---|---|
| `email()` | khalida.wardaki463@mail.com |
| `afghan_id()` | 3879-217-421-803 |
| `phone_number()` | 0796 792 908 |
| `iban()` | AF811003390757938347 |
| `isbn13()` | 978-9936-746-81-7 |
| `license_plate()` | GR 38 401 |
| `postcode()` | 315501 |

## Afghanistan-specific formatters

- **`afghan_id()`** — a synthetic 13-digit national ID number in the style
  of the tazkira. `XXXX-XXX-XXX-XXX`: twelve digits and a Luhn check digit,
  this library's own convention. Also reachable as `ssn()`.
  `afghan_id(separator="")` gives bare digits.
- **`province()`, `city()`, `district()`** — all 34 provinces, each with its
  capital and its districts, following the district list in use since the
  2005 reorganisation. Pass a province and the rest follows it:
  `district("کابل")` returns a district of Kabul, not of somewhere else.
- **`address()`** — one real place, laid out as Afghan Post's addressing
  guide asks: in a provincial capital the house number and street, in the
  countryside the village; then the postcode with the city or district,
  then the province. The postcode is an official Afghan Post code
  of that city or district, and the named streets of Kabul (Maiwand Wat,
  Darulaman Road and others) appear only in Kabul city. `ps_AF` writes the
  address in Pashto, with Pashto digits and the Arabic-script comma.
- **`village()`** — one of 17,775 real villages in all 34 provinces, from
  GeoNames, in Pashto or Latin script. In a rural `address()` the village
  is one that lies inside that address's postcode area.
- **`postcode()`** — an official six-digit postcode from Afghan Post's list
  (in force since 1 October 2024): the province (10 to 43), the city
  district (01-50) or rural district (51-99), then the delivery zone. Four
  districts no source could link to an Afghan Post district (Khulm, Khogyani
  of Ghazni, Kakar, Suri) are left out of addresses rather than given a guessed
  code.
- **`month_name()`, `day_of_week()`** — `ps_AF` gives Pashto names: the
  solar month a date falls in, وری through کب, converted from the Gregorian
  date, and the Pashto days پیلنۍ through جمعه. `en_AF` gives the English
  Gregorian months (January to December) and days. The week starts on
  Saturday.
- **`phone_number()`** — nine-digit national numbers: the mobile ranges in
  use, +93 70x to 79x, and the landline area codes of Kabul, Kandahar,
  Herat, Mazar-e Sharif and Jalalabad. `mobile_number()` never gives a
  landline, `msisdn()` gives the bare E.164 digits and `e164()` adds the plus.
- **`license_plate()`** — Afghan-style plates. Real plates write the
  province name in script; the two-letter province codes here are an
  illustrative ASCII stand-in.
- **`bank_name()`, `iban()`, `swift()`** — banks that operate in
  Afghanistan, the same list in both locales. Afghanistan has not adopted
  IBAN, so `iban()` is IBAN-shaped test data with correct ISO 13616 mod-97
  check digits; a BIC is a valid 8 or 11 characters.
- **`passport_number()`, `passport_dates()`** — numbers beginning with P,
  as issued since 2018, or O, as before. A passport runs for 5 or 10 years,
  a minor's for 5, and is valid on the day it is generated.
- **`isbn13()`, `isbn10()`** — Afghanistan's own ISBN registration group,
  978-9936, split at the registrant ranges the ISBN agency publishes.
- **`pricetag()`** — afghani, with the sign where Afghan prices put it.
- **`local_latlng()`** — a coordinate inside Afghanistan, not just inside
  its bounding box, and at least 7 km inside the outline used. In the east
  and south that outline follows the Durand Line (فرضي کرښه, "the imaginary
  line"), which Afghanistan has never recognised. The outline only keeps
  generated points inside the area Afghanistan administers; it makes no
  claim about where the country ends.

Every value with a check digit has a correct one: Luhn for IDs and card
numbers, GS1 for EAN-8, EAN-13, UPC-A and UPC-E (computed on the expanded
UPC-A, as GS1 specifies), mod-11 for ISBN-10 and SBN, mod-10 for ISBN-13,
mod-97 for IBAN. The tests check them with independent implementations.

## Everything else

Alongside the Afghan data are the general-purpose formatters any test suite
needs, so you should not need a second library: people and addresses,
internet and network values, dates and times, files and MIME types, hashes
and UUIDs and passwords, Python values, browser user agents, whole-person
profiles, and serialised output in JSON, CSV, TSV, XML, ZIP and tar.

Rather than trust a list in a README, ask:

```python
fake = PashtoFaker()

len(fake.formatters())                # how many there are
fake.formatters()                     # every name, sorted
fake.has_formatter("afghan_id")       # True
[n for n in fake.formatters() if "mail" in n]
```

US-specific formatters are deliberately absent — `zipcode`, `state_abbr`,
`ein`, `itin`, `aba`, the military post codes. They describe American postal
and tax systems and have no Afghan meaning.

## Seeding

A seed makes a run repeat, which is what makes generated data usable in a
test you expect to pass twice:

```python
fake = PashtoFaker("ps_AF", seed=4242)
fake.name()                 # the same value on every run, on every machine

fake.seed(4242)             # start the sequence again
```

Formatters that read the clock — `past_datetime()`, `future_datetime()`,
`time_series()` — repeat their offset from now rather than an absolute
moment, since "now" moves between runs.

## Building records

A record should describe one person, so take it from `profile()` rather than
calling the formatters separately. Called separately they are independent,
and a row ends up with one person's name beside another's email.

```python
fake.simple_profile()
# {'username': 'lalzari.wardaki463',        # en_AF
#  'name': 'Lalzari Wardaki',
#  'sex': 'F',
#  'address': '8 District Road, 305701 Karukh District, Herat Province',
#  'mail': 'lalzari.wardaki463@outlook.com',
#  'birthdate': datetime.date(1958, 9, 16)}
#
# {'username': 'lalzari.wardaki463',        # ps_AF, same seed
#  'name': 'لال‌زاري وردګي',
#  'address': '۸ د ولسوالۍ سړک، ۳۰۵۷۰۱ کرخ ولسوالي، هرات ولایت', ...}

fake.profile()                      # the full record
fake.profile(sex="F")               # a woman
fake.profile(fields=["name", "job", "mail"])
fake.profile(safe_mail=True)        # mail at example.com/.net/.org only
```

Generated values are synthetic, but they look real, so a name, phone number
or e-mail address can by chance belong to a real person. Where a test might
send mail, use `safe_mail=True` or `safe_email()`: those addresses use only
the domains reserved for documentation and testing (RFC 2606), which are
intended for non-deliverable test addresses. Names, phone numbers and other
identifiers may still coincide with real-world values.

The record is one person. The username and email are built from the
person's own name in both locales (`ps_AF` looks the Pashto name up in the
shared name table), the name matches the sex, `residence` is the same place
as `address`, and in `profile()`, where everyone has a job, the birth date
gives a working age of 18 to 65.

For a table, the serialisation formatters take the columns you want:

```python
import json

rows = json.loads(fake.json(
    data_columns=[("name", "name"), ("province", "province"),
                  ("phone", "mobile_number"), ("id", "afghan_id")],
    num_rows=50,
))

fake.csv(num_rows=50)               # also tsv, psv, dsv, xml, fixed_width
fake.zip(num_files=3)               # a real archive, as bytes
```

## Using the generator directly

`PashtoFaker()` builds a `Generator` and registers every provider on it. Do
that yourself when you want to mix in providers of your own:

```python
from pashto_toolkit import Generator, add_providers
from pashto_toolkit.fake import BaseProvider

class TicketProvider(BaseProvider):
    def ticket_id(self):
        return self.bothify("TKT-####-??")

gen = Generator("ps_AF", seed=1)
add_providers(gen, "ps_AF")
gen.add_provider(TicketProvider)     # added last, so it wins any name clash

gen.ticket_id()                      # 'TKT-2914-hF'
gen.province()                       # 'کندهار'
gen.parse("{{first_name}} — {{province}}")
```

A generator exposes `formatters()`, `has_formatter(name)`,
`format(name, ...)` to call one by name, `parse(template)` to expand
`{{token}}` placeholders, and `seed(n)`.

## Writing a provider

Subclass `BaseProvider`, keep the data in class attributes, and draw from it
with `self.random_element`. Never use the `random` module directly, or
seeding stops working for your provider.

```python
from pashto_toolkit.fake import BaseProvider

class TeaProvider(BaseProvider):
    teas = ("شین چای", "تور چای", "قیماق چای")

    def tea(self):
        return self.random_element(self.teas)
```

`BaseProvider` gives you `random_element`, `random_elements`, `random_int`,
`random_number`, `random_digit`, `random_letter`, and three template helpers:
`numerify` (`#` a digit, `%` 1-9, `$` 2-9, `!` a digit or nothing), `lexify`
(`?` a letter) and `bothify` (both).

To localise an existing type instead, subclass its provider and replace the
data. Each provider type is a package: the base `Provider` holds the
behaviour that is not language-specific, and each locale subpackage holds the
Afghan data.

```
pashto_toolkit/
└── fake/
    ├── core.py        Generator, BaseProvider, the seeded RNG, {{token}} parsing
    ├── checksums.py   Luhn, GS1, ISBN-10, ISBN-13
    ├── solar.py       Gregorian to Afghan solar calendar
    └── providers/
        ├── person/
        │   ├── __init__.py   the base provider
        │   ├── ps_AF/        Pashto data
        │   └── en_AF/        Latin-script data
        ├── person/names.py     every name as a (Latin, Pashto) pair
        ├── address/
        │   ├── afghanistan.py  provinces, capitals, districts and streets,
        │   │                   each with its Latin and Pashto name
        │   ├── postcodes.py    official Afghan Post postcodes, generated
        │   │                   by tools/build_postcodes.py
        │   └── villages.py     real villages by postcode (GeoNames),
        │                       generated by tools/build_villages.py
        └── …
```

## About the data

Written in standard Afghan Pashto orthography, and tested for it: Pashto
`ی` rather than Arabic `ي` except word-finally where it is grammatical,
Pashto `ک` and `ګ` rather than the Arabic and Persian forms, and `آ`
preserved in the place names that carry it. Women's names in -ay end in
`ۍ` (ملالۍ), men's in `ی` (زلمی), and a tribal surname in -zay ends in `ی`
(احمدزی), and a final -i is `ي` (صافي), following the Afghan orthography of
the Academy of Sciences of Afghanistan. A name that is one word in Latin is
one word in Pashto: امان‌الله, joined by a zero-width non-joiner (U+200C)
where the letters would otherwise connect, and written solid after a letter
that does not join (شیردل). Colours, jobs and day names (پیلنۍ … جمعه) are
Pashto words, and no personal name is Persian or Dari. Village names are the
names the places carry, whatever their language.

The data is checked, not just present. Tests assert the script and shape of
what each formatter returns, verify every check digit, hold the province,
district and capital tables in agreement across both locales, keep the
men's and women's name pools separate, and reject duplicate entries, which
would quietly make some names likelier than others.

Sources:

- **Postcodes**: Afghan Post's published postcode areas
  (postalcode.afghanpost.gov.af), the six-digit system in force since
  1 October 2024, turned into `address/postcodes.py` by
  `tools/build_postcodes.py`.
- **Villages**: [GeoNames](https://www.geonames.org), licensed under
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Each village is
  placed in its postcode area by its coordinates, by `tools/build_villages.py`.
- **Districts**: Wikipedia's *Districts of Afghanistan*, checked against
  Afghan Post's district list.
- **Kabul streets**: each checked against OpenStreetMap.
- Personal names, institutions and the calendar come from public knowledge
  of Afghanistan.

## Scope

`pashto_toolkit.fake` is the first module. The package name leaves room for
the rest of the Pashto tooling to join it, which is why the generator lives
under `.fake` rather than at the top level. Importing `PashtoFaker` from
`pashto_toolkit` will keep working either way.

## Contributing

Corrections to the Pashto data are the most valuable contribution, and you do
not need to write code to make one — an issue naming the wrong value and what
it should be is enough.

```bash
pip install -e ".[dev]"
pytest
ruff check .
```

[CONTRIBUTING.md](https://github.com/Khairullah-Ibrahim-Khail/pashto-toolkit/blob/main/CONTRIBUTING.md) covers the orthography
rules the data follows, which the tests enforce, and how to add a formatter or
a locale.

## Citing

If you use Pashto Faker in research, please cite it. The DOI
[10.5281/zenodo.25658400](https://doi.org/10.5281/zenodo.25658400) covers all
versions, and [CITATION.cff](https://github.com/Khairullah-Ibrahim-Khail/pashto-toolkit/blob/main/CITATION.cff)
gives the full reference; GitHub's "Cite this repository" button reads it.

## License

MIT. See [LICENSE](https://github.com/Khairullah-Ibrahim-Khail/pashto-toolkit/blob/main/LICENSE).
The village names in `address/villages.py` come from GeoNames and remain
under CC BY 4.0, which asks that GeoNames be credited when they are
redistributed.
