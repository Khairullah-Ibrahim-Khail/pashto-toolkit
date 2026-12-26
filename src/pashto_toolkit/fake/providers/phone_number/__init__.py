"""Base phone-number provider."""

from typing import Sequence

from ...core import BaseProvider


class Provider(BaseProvider):
    """Telephone numbers from the locale's dialling formats."""

    formats: Sequence[str] = ()

    def phone_number(self) -> str:
        return self.numerify(self.random_element(self.formats))

    #: Afghanistan's E.164 country calling code.
    calling_code = "93"

    def country_calling_code(self) -> str:
        return f"+{self.calling_code}"

    def basic_phone_number(self) -> str:
        """Digits only, no spaces or punctuation."""
        return "".join(c for c in self.phone_number() if c.isdigit())

    def msisdn(self) -> str:
        """An MSISDN with no plus sign: country code plus the national number.

        Afghan mobile numbers are nine national digits beginning with 7, so a
        full MSISDN is 11 digits: ``93`` followed by ``7XXXXXXXX``.
        """
        return f"{self.calling_code}7{self.numerify('########')}"

    def e164(self) -> str:
        """The number in E.164 form, e.g. ``+93701234567``.

        Built from a formatted number, so landlines are covered too. A number
        written in national form (``0701 234 567``) loses its trunk ``0`` and
        gains the country code; one already in international form keeps it.
        """
        digits = self.basic_phone_number()
        if digits.startswith(self.calling_code):
            national = digits[len(self.calling_code):]
        else:
            national = digits.lstrip("0")
        return f"+{self.calling_code}{national}"
