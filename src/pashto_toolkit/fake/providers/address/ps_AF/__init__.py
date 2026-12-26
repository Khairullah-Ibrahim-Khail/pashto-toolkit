from ..afghanistan import CITY_STREETS, KABUL_STREETS, postcode_tables, streets, tables
from ..en_AF import Provider as EnAfAddressProvider

_GENERAL = streets("ps_AF")
_CITY = _GENERAL + streets("ps_AF", CITY_STREETS)
_KABUL = _CITY + streets("ps_AF", KABUL_STREETS)


class Provider(EnAfAddressProvider):
    """Afghan addresses in Pashto.

    Provinces, capitals, districts and postcodes come from the tables
    shared with ``en_AF``, so both locales describe the same places, with
    the same coherence rules.
    """

    provinces, cities, districts = tables("ps_AF")
    city_postcodes, district_postcodes = postcode_tables("ps_AF")
    streets = _GENERAL
    city_streets = _CITY
    kabul_streets = _KABUL
    kabul = "کابل"
    village_script = 1

    district_word = "ولسوالي"
    province_word = "ولایت"
    # The Arabic-script comma, which Pashto text uses.
    separator = "، "

    #: Western digits -> Pashto digits (U+06F0-U+06F9). An address is
    #: Pashto text, so its house number and postcode use Pashto digits.
    pashto_digits = str.maketrans("0123456789", "".join(chr(0x06F0 + d) for d in range(10)))

    def building_number(self) -> str:
        return super().building_number().translate(self.pashto_digits)

    def postalcode(self) -> str:
        return super().postalcode().translate(self.pashto_digits)

    def street_address(self) -> str:
        return super().street_address().translate(self.pashto_digits)

    def address(self) -> str:
        return super().address().translate(self.pashto_digits)
