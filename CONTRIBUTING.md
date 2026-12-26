# Contributing

Corrections to the Pashto data are the most valuable kind of contribution. The
code was written by someone who can read Pashto but is not a linguist, and a
native speaker will spot things the tests cannot.

## Getting set up

```bash
git clone https://github.com/Khairullah-Ibrahim-Khail/pashto-toolkit
cd pashto-toolkit
python -m venv .venv
.venv/bin/pip install -e ".[dev]"
.venv/bin/pytest
.venv/bin/ruff check .
```

There are no runtime dependencies and there is nothing to configure. If the
tests pass, you are ready.

## Correcting the data

This is the part that needs outside eyes. If a name is misspelled, a district
is in the wrong province, a surname is really a given name, or a word is not
how Afghans actually write it, please say so — an issue is enough, a pull
request is better.

The data lives in one file per provider type and locale:

```
src/pashto_toolkit/fake/providers/person/names.py              every name as a (Latin, Pashto) pair
src/pashto_toolkit/fake/providers/person/ps_AF/__init__.py     Pashto titles and e-mail domains
src/pashto_toolkit/fake/providers/address/afghanistan.py       provinces, capitals, districts, streets
src/pashto_toolkit/fake/providers/address/postcodes.py         generated: run tools/build_postcodes.py
src/pashto_toolkit/fake/providers/address/villages.py          generated: run tools/build_villages.py
```

**Add a name as a pair.** A name goes into `names.py` once, with its Latin
and its Pashto spelling side by side, so both locales describe the same person
and a username can be built from a Pashto name. A name that is both a man's
and a woman's goes into both lists.

**Keep records coherent.** A street that names a real place belongs only to
that place (Kabul streets are in `KABUL_STREETS`). Postcodes are never typed
by hand: they come from Afghan Post's list through the build script.

### The rules the data follows

These are enforced by the tests, so a change that breaks one will fail CI.

**Letter forms.** Standard Afghan Pashto orthography:

| use | not | note |
|---|---|---|
| `ی` U+06CC | `ي` U+064A | `ي` only word-finally, where it is grammatical: غزني, اسلامي |
| `ک` U+06A9 | `ك` U+0643 | the Arabic kaf is never correct here |
| `ګ` U+06AB | `گ` U+06AF | the Persian gaf is never correct here |
| `ه` U+0647 | `ہ` U+06C1 | the Urdu heh is never correct here |

**Name endings.** A woman's name in -ay ends in `ۍ` (ملالۍ, سپوږمۍ), not
`ي` or `ئ`. A man's name in -ay ends in `ی` (زلمی, توریالی), never `ې`. A
tribal surname in -zay is singular and ends in `ی` (احمدزی, پوپلزی); `ي`
there would make it the plural, the tribe. A final -i sound is `ي` (صافي, ولي).
These follow the Afghan orthography regulated by the Academy of Sciences of
Afghanistan (summarised at https://en.wikipedia.org/wiki/Pashto_alphabet):
`ی` after a consonant marks a masculine -ay, `ۍ` at the end of a word is
always feminine, and `ي` writes -i.

**Pashto names only.** This library is for Pashto. Do not add Persian or Dari
names: no Iranian epic names (Rustam, Sohrab, Jamshid), no names built on
Persian words (-naz, -ara, mah-, bano, pari), no Persian spelling where
Pashto has its own (روشان for روښان), and no Persian surname endings such as
-zada. Arabic and Islamic names that Pashtuns use (احمد, فاطمه) are fine.

**Day names** are the Pashto ones: پیلنۍ، یونۍ، دونۍ، منځنۍ، څلورنۍ، پینځنۍ، جمعه.

`آ` is preserved, never folded to `ا`. Place names carry it: فيض آباد,
اسدآباد, دوآب, آقچه.

**Name pools are separated by gender.** A women's name does not belong in the
male list. Words Afghans genuinely use for either sex stay in both, and that
list is pinned in the tests — add to it deliberately, with a note, rather than
to make a failure go away.

**Surnames are surnames.** Not female given names, not place names in the
wrong form (`قندهاري`, not `قندهار`), not common nouns.

**No duplicates.** The same entry twice makes that value twice as likely. If
two spellings are both current, keep both as separate entries, not merged into
one string.

**No stray whitespace**, and no double spaces inside an entry.

**Provinces, capitals and districts agree.** They live in one table,
`address/afghanistan.py`, where every place carries its Latin and its Pashto
name side by side, so the two locales cannot drift apart. A province's first
district is its centre and has the capital's name.

### If a test blocks a change you believe is right

Say so in the pull request. The tests encode one person's judgement about
Pashto, and that judgement can be wrong. Change the test and explain why,
rather than working around it.

## Adding a formatter

Put it on the base provider for its type if the behaviour is not
language-specific, and on the locale provider if it is. Draw randomness from
`self.random_element`, `self.random_int` and the other `BaseProvider` helpers.
Never use the `random` module directly — seeding stops working for your
provider, and a test will catch it.

Anything with a check digit gets a correct one. The algorithms are in
`src/pashto_toolkit/fake/checksums.py`.

## Adding a locale

This package is Afghan Pashto: Afghan data, written in the Afghan
orthography. A locale is a subpackage per provider type holding the data;
the base providers supply the behaviour.

## Pull requests

- One change per pull request.
- `pytest` and `ruff check .` pass. CI runs them on every Python version the
  package supports.
- New behaviour comes with a test. A data correction comes with a sentence on
  why the old value was wrong.
- No runtime dependencies. A test walks every module and fails on any
  non-standard-library import.

## Reporting something without fixing it

An issue naming the wrong value and what it should be is genuinely useful. You
do not need to write code.
