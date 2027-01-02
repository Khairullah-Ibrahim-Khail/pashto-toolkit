# Changelog

## 0.1.1

First release on PyPI. No change to the generated data: every seed gives the same output as 0.1.0.

- Removed the classifier `Natural Language :: Pashto`, which PyPI rejected because Pashto is not yet on the official classifier list. It will return once Pashto is added to that list.

- New test: every Pashto-script data entry is NFC Unicode, with no unassigned code points, no control or format characters other than the zero-width non-joiner, and no Arabic presentation forms. The 0.1.0 data pass it unchanged.
- Documentation describes `en_AF` as Latin script with common Afghan English spellings, not a transliteration scheme.

## 0.1.0

First release: Afghan test data in Pashto script (`ps_AF`) and Latin script with common Afghan English spellings (`en_AF`), with **no runtime dependencies**.

- 25 provider types (18 with Afghan data per locale, 7 language-independent) and 288 formatters per locale.
- Own generator core: seeded RNG, provider registration and dispatch, `{{token}}` template expansion, and `numerify`/`lexify`/`bothify` placeholder expansion.
- Own check-digit implementations, all verified against reference values: Luhn (national ID, card numbers), GS1 (EAN-13, EAN-8, UPC-A, UPC-E), ISBN-10, ISBN-13, SBN, and ISO 13616 mod-97 (IBAN).
- Afghan solar calendar conversion (`pashto_toolkit.fake.solar`), so `ps_AF.month_name()` is the Pashto solar month of the date (وری … کب). `en_AF` uses the English Gregorian months and days (January … December, Saturday … Friday).
- Seeding reproduces a run exactly.

### Corrected before release (audit, December 2026)

A full audit called every formatter thousands of times in both locales, re-checked every check digit with an independent library, and compared the district tables with the published list. Each defect below now has a regression test in `tests/test_audit_regressions.py`, and each of those tests fails on the code as it was.

Code:

- The Pashto-script locale was called `pa_AF`, but `pa` is the ISO 639-1 code for Punjabi; Pashto is `ps`. It is now `ps_AF`. `pa_AF` still works and gives a `DeprecationWarning`.
- `en_AF` `safe_email()` could return `@example.af`, which is not reserved and could be a real domain; it now uses only `example.com`, `.net` and `.org` (RFC 2606). `profile()` and `simple_profile()` take `safe_mail=True` to put the person's mail at one of these domains.
- `e164()` dropped the country code from numbers written in national form (`+776031372`). It now always gives `+93` and nine digits.
- Landlines had eight national digits (`020 ### ###`); every Afghan number has nine. Area codes for Kandahar (30) and Jalalabad (60) were added, and `mobile_number()` no longer returns landlines.
- `upc_a()` produced a wrong check digit every time: the `en_AF` override built an EAN-13 with prefix `622`, which GS1 assigns to Egypt, then cut off its first digit. The override is gone; Afghanistan has no GS1 prefix of its own.
- `upc_e()` computed its check digit over its own seven digits instead of the UPC-A it expands to, so 43% were wrong.
- `passport_dates()` and `passport_full()` raised `ValueError` when the issue date was 29 February (about one call in 1,600).
- Passport validity came from a US rule and ran 1 to 9 years. Afghan passports run 5 or 10 years, a minor's 5. Numbers now begin with P (since 2018) or O (before). The passport provider's private copy of the name lists was removed; holders come from the person provider.
- `passport_gender(seed=...)` reseeded the whole generator; it now uses a private generator for that call.
- `local_latlng()` drew from a rectangle, about half of which lay outside Afghanistan. It now samples inside Afghanistan's outline (simplified from Natural Earth, public domain) and at least 7 km from its edge. The outline follows Natural Earth's de facto lines; in the east and south that is the Durand Line (فرضي کرښه, "the imaginary line"), which Afghanistan has never recognised.
- ISBNs used groups 0 and 969 (Pakistan) and 979-0, which is reserved for printed music. They now use Afghanistan's group, 978-9936, split at the published registrant ranges. `sbn9()` had the wrong check character.
- `month_name()` looked the solar month up by Gregorian month number, so January came out as Hamal. It now converts the date.
- Postcodes were five random digits. They are now official six-digit Afghan Post codes (the system in force since 1 October 2024), taken from Afghan Post's published list by `tools/build_postcodes.py`.
- Name generation could stack a two-word title (`بي بي`) in front of a name that already began with it.

Coherence (each record is now one real person or place):

- An address mixed parts from anywhere: a Farah district with Khushal Khan Road, which is in Kabul, and a postcode of another province. Now the district lies in the province, the postcode is an official code of that district or of the provincial capital, and named Kabul streets appear only in Kabul city. Streets that could not be found in Kabul (Khushal Khan Road, Sher Shah Suri Road, Pul-e Mahmud Khan Road, Karte Char Road, Ahmad Shah Baba Road) were removed; the rest were checked against OpenStreetMap. Addresses follow Afghan Post's layout: house number first.
- `ps_AF` addresses are Pashto text, so they now use Pashto digits (۰-۹).
- Rural addresses name a real village (17,775 from GeoNames, CC BY 4.0, in all 34 provinces) that lies inside the address's postcode area; `village()` is new.
- Names that are one word in Latin are one word in Pashto: امان‌الله with a zero-width non-joiner where the letters would join, شیردل written solid where they would not.
- The `ps_AF` username came from a random Latin name, so زرشاله داور got `tasneem.sahil`. Every name is now stored once as a (Latin, Pashto) pair in `person/names.py`, and the username is built from the person's own name in both locales.
- About 40 women's names (زرشاله, ژالۍ, سحر ګل, مینا…) were in the `ps_AF` men's list; duplicate spellings of one name (زرمنه/زرمینه, لخته/لښته, کشمله/کشماله) were removed; ختور, missing its first letter, is بختور.
- `profile()` gave a person two different addresses (`residence` and `address`) and could give a dentist a birth date from last year. The residence is now the address, and a person with a job is 18 to 65.
- Jobs did not match across scripts: one seed gave اوبدونکی (weaver) in `ps_AF` and Firefighter in `en_AF`, and the English list was offset from the Pashto one (رئیس beside President, سلاکار beside Lawyer). Jobs are now one table of (English, Pashto) pairs in `job/jobs.py`, 135 in all, with ولسوال, ولسمشر, لومړی وزیر and سندرغاړی added.
- Gizab is in Daykundi, as both Afghan Post and the district's own record give it, not Uruzgan.
- The default serialisation row paired a province with any landline, so Takhar came with Herat's 040; it now uses a mobile number.

Data:

- Districts were rebuilt from the published list into one table shared by both locales. At least ten were under the wrong province (Chisht-e Sharif under Kabul, Saydabad under Bamyan, Arghistan under Paktika, Nawur under Daykundi, Kama under Kunar and others), five were listed twice under different spellings, and major districts such as Shindand, Maiwand, Daman, Chahar Asyab and Marjah were missing. The Pashto and English tables also disagreed on the number of districts.
- Pashto addresses spelled ولسوالي as ولسوالی, used the Latin comma, and named a district together with a different district's city.
- `en_AF` surnames included Iranian names (Khomeini, Pahlavi, Shirazi, Tehrani and dozens more), place and language names (Jalalabad, Nangarhar, Dari, Farsi).
- `en_AF` female honorifics included kinship words — Mor (mother), Khor (sister), Nia (grandmother), Tror (aunt) — so names read as "Grandmother Kalsoom".
- Titles were listed as given names (ښاغلې, پوهاند, حاجی, ملا, Haji, Mullah), alongside fragments (عبدال, ذبی, Abdul), an English name (Grant) and men's names in the women's pool (امید, پیمان, کاوش).
- Women's names were spelled up to four ways (ملالي, ملالئ, ملالۍ); they now use the standard ۍ. Men's names in -ay used ې; they now use ی. Tribal surnames in -zay now end in ی (احمدزی).
- Seven Pashto colour names were defined twice, so the second silently replaced the first, and most colour words were Dari (سبز, آبی, تیره, روشن). The `en_AF` table defined Dark Cyan twice.
- The Pashto job list held words that are not occupations (تخم, رنګ, حلوا, کتابتون), a plural and a duplicate spelling.
- The bank list held Kabul Bank, which collapsed in 2010, and Standard Chartered, which has left; the two locales listed different banks. Company names now match the bank names.
- Persian and Dari names removed: Iranian epic names (Rustam, Sohrab, Jamshid, Bahram, Faridun), names built on Persian words (-naz, -ara, mah-, bano, pari), Persian spellings where Pashto has its own (روشان for روښان), Iranian-style surnames (Hosseini, Kazemi, Rostami) and the `-zada` suffix. The separate Tajik name pools are gone; both locales now hold Pashto names only.
- Names whose final sound is -i are written with ي (سامي, زکي), following the Afghan orthography.

### Origin

The locale data began as [joke2k/faker#2293](https://github.com/joke2k/faker/pull/2293). That pull request went unreviewed for nine months, so this is a standalone library with its own generator rather than a Faker plugin.

### Defects fixed relative to that branch

- `afghan_id()` generated 14 base digits instead of 12, so the Luhn check digit was computed and then discarded by the grouping slice. No generated ID validated; now all do.
- Every provider used the global `random` module, which seeding does not control, so runs were not reproducible.
- The `lorem` providers were inverted: the English locale carried the Pashto word list. `ps_AF` now holds the Pashto corpus and `en_AF` has its own English one.
- The `address` providers subclassed a generic base rather than an address provider, so `postcode()`, `state()`, `street_name()`, `street_address()`, `building_number()` and `country()` raised `AttributeError`.
- `en_AF.month_names` had two leading empty entries, so `month_name()` returned `""` for one month in twelve and never produced `Hut`.
- `ps_AF.name()` returned a trailing space; `en_AF.name()` appended a lowercase tribal ending as a separate word even though the family names already carry those endings. An honorific was also applied to every name, and now appears on about a quarter.
- Honorific lists included plain given names (`نجيب`, `غلام`, `ظاهر`, `Aziz`, `Karim`, `Dost`), so `prefix()` returned first names. `Jan`, described in its own comment as a suffix, was listed as a prefix.
- `username()` compared an internal name table against a Pashto string, so its `gender` argument was silently ignored, and `user_name()` was missing entirely.
- Two-word names such as "Bakht Awar" left a space inside generated email addresses.
- Four `ps_AF` given-name entries were two spelling variants joined by a double space (`'روشان  روښان'`), emitted verbatim by `name()`. Split into separate entries, keeping both spellings.
- The `بدغيس` districts key was spelled differently from the provinces entry, so `district("بدغيس")` returned the province name.
- `ps_AF.bank_name()` returned English bank names, `company_suffix()` returned `Inc`, and `currency_name()` returned English names in the Pashto locale.
- `passport_dates()` took `birthday: date = date.today()`, freezing the default at import time, and `passport_gender(seed=...)` seeded the global RNG.
- Stray whitespace in several data entries, and a Latin-acronym company name in the Pashto list.
