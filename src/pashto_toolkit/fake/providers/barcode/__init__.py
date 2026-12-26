"""Base barcode provider."""

from typing import Sequence, Tuple

from ...checksums import ean_check_digit
from ...core import BaseProvider


def upc_e_to_upc_a_body(upc_e: str) -> str:
    """Expand a UPC-E number system digit and six digits to the 11-digit
    UPC-A body they stand for, following the GS1 zero-suppression rules."""
    if len(upc_e) != 7 or not upc_e.isdigit():
        raise ValueError("expected the number system digit and six UPC-E digits")
    system, d = upc_e[0], upc_e[1:]
    last = d[5]
    if last in "012":
        return f"{system}{d[0:2]}{last}0000{d[2:5]}"
    if last == "3":
        return f"{system}{d[0:3]}00000{d[3:5]}"
    if last == "4":
        return f"{system}{d[0:4]}00000{d[4]}"
    return f"{system}{d[0:5]}0000{last}"


class Provider(BaseProvider):
    """EAN-8, EAN-13, UPC-A and UPC-E codes with correct GS1 check digits."""

    #: (prefix, length) pairs this locale may use for localized codes.
    local_prefixes: Sequence[Tuple[int, int]] = ()

    def _ean(self, length: int = 13, prefix: str = "") -> str:
        if length not in (8, 13):
            raise ValueError("An EAN is either 8 or 13 digits long.")
        if prefix and not prefix.isdigit():
            raise ValueError("prefix must contain only digits")
        body = prefix + self.numerify("#" * (length - 1 - len(prefix)))
        return f"{body}{ean_check_digit(body)}"

    def ean(self, length: int = 13, prefix: str = "") -> str:
        return self._ean(length, prefix)

    def ean8(self, prefix: str = "") -> str:
        return self._ean(8, prefix)

    def ean13(self, prefix: str = "") -> str:
        return self._ean(13, prefix)

    def upc_a(self, prefix: str = "") -> str:
        """UPC-A is an EAN-13 whose leading digit is zero, written as 12 digits."""
        return self._ean(13, prefix="0" + prefix)[1:]

    def localized_ean(self, length: int = 13) -> str:
        """An EAN carrying one of this locale's own GS1 prefixes."""
        if not self.local_prefixes:
            return self._ean(length)
        prefix = self.random_element([str(p[0]) for p in self.local_prefixes])
        return self._ean(length, prefix=prefix)

    def localized_ean8(self) -> str:
        return self.localized_ean(8)

    def localized_ean13(self) -> str:
        return self.localized_ean(13)

    def upc_e(self) -> str:
        """An 8-digit UPC-E: number system 0, six digits and a check digit.

        UPC-E is a zero-suppressed UPC-A, and its check digit is the check
        digit of the UPC-A it expands to, not of its own seven digits.
        """
        body = "0" + self.numerify("######")
        return f"{body}{ean_check_digit(upc_e_to_upc_a_body(body))}"
