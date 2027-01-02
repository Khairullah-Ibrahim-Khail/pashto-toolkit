# Pashto Toolkit

All the Pashto language tools in one install.

```bash
pip install pashto-toolkit
```

Python 3.10 or newer. This one command installs every tool below. You can
also install a single tool on its own; both ways give you the same code.

| Tool | What it does | Install alone |
|---|---|---|
| [Pashto Faker](https://pypi.org/project/pashto-faker/) | Makes realistic fake Afghan data for testing: names, addresses, phone numbers, IDs | `pip install pashto-faker` |
| [Pashto Stemmer](https://pypi.org/project/pashto-stemmer/) | Finds the stem of Pashto words: `کورونه` → `کور` | `pip install pashto-stemmer` |

More Pashto tools will join as they are published.

## Pashto Faker: your first fake name

```python
from pashto_faker import PashtoFaker

fake = PashtoFaker("ps_AF", seed=11)    # Pashto script; seed 11 repeats the same data

fake.name()                             # 'روښان وردګي'
fake.province()                         # 'پروان'
fake.phone_number()                     # '+93 789 328 792'
fake.afghan_id()                        # '8421-809-679-293'
```

The same data in Latin script:

```python
fake = PashtoFaker("en_AF", seed=11)

fake.name()                             # 'Roshan Wardaki'
fake.province()                         # 'Parwan'
```

One whole person, whose name, job, address and e-mail belong together:

```python
fake = PashtoFaker("ps_AF", seed=11)
fake.profile(fields=["name", "job", "address", "mail"], safe_mail=True)
# {'name': 'لال‌زاري وردګي',
#  'job': 'سندرغاړی',
#  'address': '۳۱ دویمه کوڅه، ۱۹۰۵۰۱ شبرغان، جوزجان ولایت',
#  'mail': 'lalzari.wardaki463@example.org'}
```

More examples, including saving people to CSV and Excel:
[pashto-faker](https://pypi.org/project/pashto-faker/).

## Pashto Stemmer: your first stem

```python
from pashto_stemmer import PashtoStemmer

st = PashtoStemmer()

st.stem("کورونه")                        # 'کور'
st.stem("د کورونو خبرونه")                # 'د کور خبر'
st.stem(["کورونه", "خبرونه"])             # ['کور', 'خبر']
st.stem("افغانستان")                     # 'افغان'
```

Stem a whole CSV or Excel column in one line:

```python
st.stem_file("words.csv", out="stemmed.csv")
```

| word | word_stemmed |
|---|---|
| کورونه | کور |
| خبرونه | خبر |
| افغانستان | افغان |

More examples: [pashto-stemmer](https://pypi.org/project/pashto-stemmer/).

## Good to know

- You can also import both from one place:
  `from pashto_toolkit import PashtoFaker, PashtoStemmer`.
- `pip install -U pashto-toolkit` brings the newest version of every tool.
- Code written for the first versions of `pashto-toolkit`
  (`from pashto_toolkit import PashtoFaker`) still works, with the same output.

## Links

- [GitHub](https://github.com/Khairullah-Ibrahim-Khail/pashto-toolkit)
- [Pashto Faker on GitHub](https://github.com/Khairullah-Ibrahim-Khail/pashto-faker)
- [Pashto Stemmer on GitHub](https://github.com/Khairullah-Ibrahim-Khail/Pashto_Stemmer)

MIT License.
