"""The toolkit must install its tools and keep pashto-toolkit 0.1 code working."""

import importlib
import pathlib
import re

import pashto_faker

import pashto_toolkit

ROOT = pathlib.Path(__file__).resolve().parent.parent
PYPROJECT = (ROOT / "pyproject.toml").read_text(encoding="utf-8")


def _dependencies():
    block = re.search(r"(?ms)^dependencies = \[(.*?)\]", PYPROJECT).group(1)
    return re.findall(r'"([^"]+)"', block)


def test_every_tool_is_importable():
    for module in pashto_toolkit.TOOLS:
        importlib.import_module(module)


def test_every_tool_is_a_dependency():
    """A tool listed in TOOLS must also be installed by pip install pashto-toolkit."""
    names = {re.split(r"[<>=!~ ]", d, maxsplit=1)[0] for d in _dependencies()}
    assert set(pashto_toolkit.TOOLS.values()) == names


def test_version_matches_pyproject():
    version = re.search(r'(?m)^version = "([^"]+)"', PYPROJECT).group(1)
    assert pashto_toolkit.__version__ == version


def test_old_top_level_names_are_pashto_faker():
    assert pashto_toolkit.PashtoFaker is pashto_faker.PashtoFaker
    assert pashto_toolkit.Generator is pashto_faker.Generator


def test_old_fake_module_paths_still_work():
    import pashto_faker.providers.address.afghanistan as real
    from pashto_toolkit.fake import BaseProvider
    from pashto_toolkit.fake.providers import LOCALES
    from pashto_toolkit.fake.providers.address import afghanistan

    assert BaseProvider is pashto_faker.BaseProvider
    assert LOCALES == pashto_faker.LOCALES
    assert afghanistan is real


def test_same_person_through_either_name():
    a = pashto_toolkit.PashtoFaker("ps_AF", seed=11).profile(fields=["name", "job", "address"])
    b = pashto_faker.PashtoFaker("ps_AF", seed=11).profile(fields=["name", "job", "address"])
    assert a == b


def test_stemmer_is_the_same_through_the_toolkit():
    import pashto_stemmer

    assert pashto_toolkit.PashtoStemmer is pashto_stemmer.PashtoStemmer
    assert pashto_toolkit.PashtoStemmer().stem("کورونه") == "کور"


def test_readme_examples_are_true():
    """The README shows these outputs; it is the PyPI page, so they must hold."""
    from pashto_faker import PashtoFaker
    from pashto_stemmer import PashtoStemmer

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    fake = PashtoFaker("ps_AF", seed=11)
    shown = [fake.name(), fake.province(), fake.phone_number(), fake.afghan_id()]
    en = PashtoFaker("en_AF", seed=11)
    shown += [en.name(), en.province()]
    record = PashtoFaker("ps_AF", seed=11).profile(fields=["name", "job", "address", "mail"], safe_mail=True)
    shown += list(record.values())
    st = PashtoStemmer()
    shown += [st.stem(w) for w in ("کورونه", "د کورونو خبرونه", "افغانستان", "لوبغاړی")]
    for value in shown:
        assert f"'{value}'" in readme, value
    assert str(st.stem(["کورونه", "خبرونه"])) in readme


def test_pypi_page_examples_are_true():
    """README-pypi.md is the PyPI page; every output on it must be real."""
    import ast
    import re

    from pashto_faker import PashtoFaker
    from pashto_stemmer import PashtoStemmer

    page = (ROOT / "README-pypi.md").read_text(encoding="utf-8")
    fake, n = None, 0
    st = PashtoStemmer()
    for line in page.splitlines():
        start = re.match(r'fake = PashtoFaker\("(\w+)", seed=(\d+)\)', line)
        if start:
            fake = PashtoFaker(start.group(1), seed=int(start.group(2)))
        call = re.match(r"fake\.(\w+)\(\)\s+# '(.*)'$", line)
        if call:
            assert getattr(fake, call.group(1))() == call.group(2), line
            n += 1
        stem = re.match(r"st\.stem\((.+?)\)\s+# (.+)$", line)
        if stem:
            assert st.stem(ast.literal_eval(stem.group(1))) == ast.literal_eval(stem.group(2)), line
            n += 1
    assert n >= 10
    record = PashtoFaker("ps_AF", seed=11).profile(fields=["name", "job", "address", "mail"], safe_mail=True)
    for key, value in record.items():
        assert f"'{key}': '{value}'" in page, key
    for word, stemmed in re.findall(r"^\| (\S+) \| (\S+) \|$", page, re.M):
        if word != "word" and not word.startswith("-"):
            assert st.stem(word) == stemmed, word
