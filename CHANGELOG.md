# Changelog

## 0.3.2

- The PyPI page is short and written for new users, with a first example of
  each tool; the full documentation stays on GitHub.
- Installs Pashto Faker 0.2.2 and Pashto Stemmer 0.1.3 or newer. Stemmer
  0.1.3 saves CSV files so that Excel shows Pashto letters correctly.

## 0.3.1

- The package page shows examples of both tools, and a test keeps them true.
- Installs Pashto Stemmer 0.1.2 or newer, whose examples now match the stemmer.

## 0.3.0

- Adds [Pashto Stemmer](https://github.com/Khairullah-Ibrahim-Khail/Pashto_Stemmer),
  a rule-based stemmer for Pashto: `pip install pashto-toolkit` now installs it,
  and `from pashto_toolkit import PashtoStemmer` works.
- Installs Pashto Faker 0.2.1 or newer.

## 0.2.0

Pashto Toolkit now gathers the Pashto language tools into one install.
`pip install pashto-toolkit` installs every tool; each tool is also a package
of its own.

- Pashto Faker, the generator that made up versions 0.1.0 and 0.1.1, now has
  its own repository and package, [pashto-faker](https://github.com/Khairullah-Ibrahim-Khail/pashto-faker).
  The toolkit installs it.
- Code written for 0.1 keeps working: `from pashto_toolkit import PashtoFaker`
  and `pashto_toolkit.fake` give the same generator, with the same output for
  every seed.
- On the 1st and 16th of every month the toolkit checks PyPI for new releases
  of its tools and publishes an updated version when there is one.

## Earlier versions

Versions 0.1.0 and 0.1.1 contained Pashto Faker itself. Their history is in
[Pashto Faker's changelog](https://github.com/Khairullah-Ibrahim-Khail/pashto-faker/blob/main/CHANGELOG.md).
