"""The public surface: PashtoFaker, Generator and provider access."""

import pytest

import pashto_toolkit
from pashto_toolkit import Generator, PashtoFaker, UnknownFormatter
from pashto_toolkit.fake.providers import ALL_PROVIDER_TYPES, LOCALES, PROVIDER_TYPES, provider_class
from pashto_toolkit.fake.providers.misc import Provider


@pytest.mark.parametrize("locale", LOCALES)
def test_every_locale_builds(locale):
    fake = PashtoFaker(locale)
    assert isinstance(fake, Generator)
    assert fake.current_locale == locale
    assert fake.locale() in Provider.language_locale_codes


def test_unknown_locale_is_rejected():
    with pytest.raises(ValueError, match="Unknown locale"):
        PashtoFaker("xx_XX")


@pytest.mark.parametrize("locale", LOCALES)
def test_every_provider_type_is_registered(locale):
    fake = PashtoFaker(locale)
    registered = {type(provider) for provider in fake.providers}
    for provider_type in PROVIDER_TYPES:
        assert provider_class(provider_type, locale) in registered, f"{provider_type} not registered"


@pytest.mark.parametrize("locale", LOCALES)
def test_the_locale_provider_wins_over_its_base(locale):
    """A base provider must never shadow the locale's own data."""
    fake = PashtoFaker(locale)
    assert fake.province() is not None
    # person/ps_AF overrides name(); the base version would raise on empty tables.
    assert fake.name()


def test_unknown_formatter_raises_a_clear_error():
    fake = PashtoFaker()
    with pytest.raises(UnknownFormatter, match="no_such_thing"):
        fake.no_such_thing()
    with pytest.raises(UnknownFormatter):
        fake.format("no_such_thing")


def test_formatters_are_discoverable():
    fake = PashtoFaker()
    names = fake.formatters()
    for expected in ("name", "province", "afghan_id", "bank_name", "ean13", "month_name"):
        assert expected in names
        assert fake.has_formatter(expected)
    assert "name" in dir(fake)


def test_add_providers_onto_a_bare_generator():
    generator = Generator("ps_AF", seed=1)
    added = pashto_toolkit.add_providers(generator, "ps_AF")
    # Both the locale providers and the language-independent ones.
    assert set(added) == set(ALL_PROVIDER_TYPES)
    assert generator.province()
    assert generator.afghan_id()


def test_parse_expands_tokens():
    fake = PashtoFaker("en_AF", seed=3)
    out = fake.parse("{{first_name}} of {{province}}")
    assert " of " in out
    assert "{{" not in out


def test_available_locales_and_version():
    assert pashto_toolkit.available_locales() == sorted(LOCALES)
    assert pashto_toolkit.__version__


def test_unknown_provider_names_are_rejected():
    with pytest.raises(ValueError):
        provider_class("nope", "ps_AF")
    with pytest.raises(ValueError):
        provider_class("person", "xx_XX")


def test_the_random_helpers_are_available_on_the_generator():
    """numerify, random_element and friends are useful directly, as in Faker."""
    fake = PashtoFaker(seed=1)
    assert len(fake.numerify("###")) == 3
    assert fake.random_element(("a", "b")) in ("a", "b")
    assert 1 <= fake.random_int(1, 5) <= 5
    assert len(str(fake.random_number(digits=4, fix_len=True))) == 4
    assert len(fake.random_letters(8)) == 8
    assert len(fake.random_sample(list(range(10)), 4)) == 4
    assert len(set(fake.random_sample(list(range(10)), 10))) == 10


@pytest.mark.parametrize("locale", LOCALES)
def test_iban_has_correct_check_digits(locale):
    """Regression: the BBAN repeated the country code, giving 'AF19AF8495...'."""
    fake = PashtoFaker(locale, seed=3)
    for _ in range(500):
        iban = fake.iban()
        assert iban.startswith("AF"), iban
        assert not iban[4:].startswith("AF"), f"country code repeated inside the BBAN: {iban}"
        rearranged = iban[4:] + iban[:4]
        numeric = "".join(str(ord(c) - 55) if c.isalpha() else c for c in rearranged)
        assert int(numeric) % 97 == 1, f"bad IBAN check digits: {iban}"


def test_old_locale_name_still_works_with_a_warning():
    """'pa' is Punjabi; the Pashto locale is ps_AF. The old name must not break."""
    import warnings

    from pashto_toolkit import PashtoFaker

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        old = PashtoFaker("pa_AF", seed=5)
    assert any(issubclass(w.category, DeprecationWarning) for w in caught)
    assert old.current_locale == "ps_AF"
    assert old.name() == PashtoFaker("ps_AF", seed=5).name()
