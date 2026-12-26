from .. import Provider as PhoneNumberProvider

#: Mobile network prefixes in use: 70-79 after the trunk 0.
_MOBILE_PREFIXES = ("70", "71", "72", "73", "74", "75", "76", "77", "78", "79")

#: Landline area codes of the main cities: Kabul, Kandahar, Herat,
#: Mazar-e Sharif and Jalalabad.
_AREA_CODES = ("20", "30", "40", "50", "60")


def _mobile_formats():
    out = []
    for prefix in _MOBILE_PREFIXES:
        out.append(f"+93 {prefix}# ### ###")
        out.append(f"0{prefix}# ### ###")
    return tuple(out)


def _landline_formats():
    out = []
    for code in _AREA_CODES:
        out.append(f"+93 {code} $## ####")
        out.append(f"0{code} $## ####")
    return tuple(out)


# Every Afghan national significant number is nine digits, mobile or landline:
# a two-digit network or area code and seven more digits. A landline
# subscriber number never starts with 0 or 1 (the 0 is the trunk prefix), so
# its first digit is 2-9, as in libphonenumber's fixed-line pattern. Each number appears
# in national (0...) and international (+93 ...) form.


class Provider(PhoneNumberProvider):
    """Afghan mobile and landline numbers."""

    mobile_formats = _mobile_formats()
    landline_formats = _landline_formats()
    formats = mobile_formats + landline_formats

    def mobile_number(self) -> str:
        """A mobile number, never a landline."""
        return self.numerify(self.random_element(self.mobile_formats))
