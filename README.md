# Pashto Toolkit

[![PyPI](https://img.shields.io/pypi/v/pashto-toolkit)](https://pypi.org/project/pashto-toolkit/)
[![Python](https://img.shields.io/pypi/pyversions/pashto-toolkit)](https://pypi.org/project/pashto-toolkit/)
[![Tests](https://github.com/Khairullah-Ibrahim-Khail/pashto-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/Khairullah-Ibrahim-Khail/pashto-toolkit/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://github.com/Khairullah-Ibrahim-Khail/pashto-toolkit/blob/main/LICENSE)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25658400.svg)](https://doi.org/10.5281/zenodo.25658400)

The Pashto language tools in one install.

```bash
pip install pashto-toolkit
```

Each tool is also a library of its own, developed in its own repository, so
you can install just the one you need.

## The tools

| Tool | What it does | Install alone | Import |
|---|---|---|---|
| [Pashto Faker](https://github.com/Khairullah-Ibrahim-Khail/pashto-faker) | Realistic Afghan test data in Pashto script and Latin script | `pip install pashto-faker` | `from pashto_faker import PashtoFaker` |
| [Pashto Stemmer](https://github.com/Khairullah-Ibrahim-Khail/Pashto_Stemmer) | A rule-based stemmer for Pashto, with no machine learning | `pip install pashto-stemmer` | `from pashto_stemmer import PashtoStemmer` |

More Pashto tools will join as they are published.

## Examples

### Pashto Faker: realistic Afghan test data

```python
from pashto_faker import PashtoFaker

fake = PashtoFaker("ps_AF", seed=11)    # Pashto script; a seed repeats the run
fake.name()                             # 'روښان وردګي'
fake.province()                         # 'پروان'
fake.phone_number()                     # '+93 789 328 792'
fake.afghan_id()                        # '8421-809-679-293'

en = PashtoFaker("en_AF", seed=11)      # the same data in Latin script
en.name()                               # 'Roshan Wardaki'
en.province()                           # 'Parwan'
```

A whole record is one person in one real place:

```python
PashtoFaker("ps_AF", seed=11).profile(
    fields=["name", "job", "address", "mail"], safe_mail=True)
# {'name': 'لال‌زاري وردګي',
#  'job': 'سندرغاړی',
#  'address': '۳۱ دویمه کوڅه، ۱۹۰۵۰۱ شبرغان، جوزجان ولایت',
#  'mail': 'lalzari.wardaki463@example.org'}
```

### Pashto Stemmer: rule-based stemming, no machine learning

```python
from pashto_stemmer import PashtoStemmer

st = PashtoStemmer()
st.stem("کورونه")                       # 'کور'
st.stem("د کورونو خبرونه")               # 'د کور خبر'
st.stem(["کورونه", "خبرونه"])            # ['کور', 'خبر']
st.stem("افغانستان")                    # 'افغان'
st.stem("لوبغاړی")                      # 'لوبغاړ'
```

The same classes are also available as `from pashto_toolkit import PashtoFaker, PashtoStemmer`.

## Always the newest tools

The toolkit asks for each tool "at this version or newer", so
`pip install -U pashto-toolkit` always brings the newest release of every
tool. On the 1st and 16th of every month the toolkit also checks PyPI by
itself: when a tool has a new release, it raises its requirement, runs its
tests and publishes a new version of `pashto-toolkit`.

## Code written for pashto-toolkit 0.1

Versions 0.1.0 and 0.1.1 of `pashto-toolkit` were Pashto Faker itself. Code
written for them keeps working, with the same output for every seed:

```python
from pashto_toolkit import PashtoFaker            # still works
from pashto_toolkit.fake import BaseProvider      # still works
```

New code should import from `pashto_faker`.

## Contributing

Changes to a tool belong in that tool's repository; see
[CONTRIBUTING.md](https://github.com/Khairullah-Ibrahim-Khail/pashto-toolkit/blob/main/CONTRIBUTING.md).

## Citing

Please cite the tool you use. Each tool's CITATION.cff gives its reference:
[Pashto Faker](https://github.com/Khairullah-Ibrahim-Khail/pashto-faker/blob/main/CITATION.cff),
[Pashto Stemmer](https://github.com/Khairullah-Ibrahim-Khail/Pashto_Stemmer/blob/main/CITATION.cff).

## License

MIT. See [LICENSE](https://github.com/Khairullah-Ibrahim-Khail/pashto-toolkit/blob/main/LICENSE).
