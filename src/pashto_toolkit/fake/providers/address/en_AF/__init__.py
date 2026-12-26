from .. import Provider as AddressProvider
from ..afghanistan import CITY_STREETS, KABUL_STREETS, postcode_tables, streets, tables

_GENERAL = streets("en_AF")
_CITY = _GENERAL + streets("en_AF", CITY_STREETS)
_KABUL = _CITY + streets("en_AF", KABUL_STREETS)


class Provider(AddressProvider):
    """Afghan addresses in Latin transliteration.

    Provinces, capitals and districts come from the table shared with
    ``pa_AF``, so both locales describe the same places. Every address is
    one coherent place: the district lies in the province, the postcode is
    an official Afghan Post code of that district, and a named Kabul street
    appears only in Kabul city.

    The layout follows Afghan Post's addressing guide (UPU, 2025): the
    house number before the street, then the postcode with the city or
    district, then the province.
    """

    provinces, cities, districts = tables("en_AF")
    city_postcodes, district_postcodes = postcode_tables("en_AF")
    streets = _GENERAL
    city_streets = _CITY
    kabul_streets = _KABUL
    kabul = "Kabul"

    building_number_formats = ("%", "%#", "%##")

    #: Words the address uses, which pa_AF writes in Pashto.
    district_word = "District"
    province_word = "Province"
    separator = ", "

    # --- Afghan places --------------------------------------------------
    def province(self) -> str:
        return self.random_element(self.provinces)

    def city(self, province=None) -> str:
        """The capital of ``province``, or of a random province."""
        if province is None:
            province = self.province()
        return self.cities.get(province, province)

    def district(self, province=None) -> str:
        """A district of ``province``, or of a random province."""
        if province is None:
            province = self.province()
        return self.random_element(self.districts.get(province, [province]))

    def street(self) -> str:
        return self.random_element(self.streets)

    def postalcode(self) -> str:
        """An official six-digit Afghan postcode.

        The first two digits, 10 to 43, are the province, the next two the
        city district (01-50) or rural district (51-99), the last two the
        delivery zone. Codes come from Afghan Post's published list.
        """
        place = self._place()
        return place[3]

    # --- one coherent place ---------------------------------------------
    def _place(self):
        """``(province, locality, is_city, postcode)`` for one real place.

        The locality is the province's capital or one of its districts that
        has an official postcode.
        """
        province = self.province()
        districts = [d for d in self.districts[province][1:]
                     if (province, d) in self.district_postcodes]
        # roughly one address in three is in the provincial capital
        if not districts or self.generator.random.random() < 1 / 3:
            return province, self.cities[province], True, self.random_element(self.city_postcodes[province])
        district = self.random_element(districts)
        return province, district, False, self.random_element(self.district_postcodes[(province, district)])

    def _street_for(self, locality: str, is_city: bool) -> str:
        if is_city and locality == self.kabul:
            return self.random_element(self.kabul_streets)
        return self.random_element(self.city_streets if is_city else self.streets)

    # --- standard address contract -------------------------------------
    def street_name(self) -> str:
        return self.street()

    def street_address(self) -> str:
        return f"{self.building_number()} {self.street()}"

    def postcode(self) -> str:
        return self.postalcode()

    def state(self) -> str:
        """Afghanistan's first-level divisions are provinces."""
        return self.province()

    def administrative_unit(self) -> str:
        return self.province()

    def current_country_code(self) -> str:
        return "AF"

    def address(self) -> str:
        province, locality, is_city, postcode = self._place()
        street = f"{self.building_number()} {self._street_for(locality, is_city)}"
        where = locality if is_city else f"{locality} {self.district_word}"
        return self.separator.join((street, f"{postcode} {where}", f"{province} {self.province_word}"))
