from .. import Provider as AddressProvider
from ..afghanistan import CITY_STREETS, KABUL_STREETS, postcode_tables, streets, tables

_GENERAL = streets("en_AF")
_CITY = _GENERAL + streets("en_AF", CITY_STREETS)
_KABUL = _CITY + streets("en_AF", KABUL_STREETS)


class Provider(AddressProvider):
    """Afghan addresses in Latin transliteration.

    Provinces, capitals and districts come from the table shared with
    ``ps_AF``, so both locales describe the same places. Every address is
    one coherent place: the district lies in the province, the postcode is
    an official Afghan Post code of that district, and a named Kabul street
    appears only in Kabul city.

    The layout follows Afghan Post's addressing guide (UPU, 2025). A city
    address gives the house number and street, then the postcode with the
    city, then the province. A rural address gives the village, then the
    postcode with the district, then the province; the village is a real
    one (GeoNames) that lies inside that postcode area.
    """

    provinces, cities, districts = tables("en_AF")
    city_postcodes, district_postcodes = postcode_tables("en_AF")
    streets = _GENERAL
    city_streets = _CITY
    kabul_streets = _KABUL
    kabul = "Kabul"

    building_number_formats = ("%", "%#", "%##")

    #: Words the address uses, which ps_AF writes in Pashto.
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
        return self._place()[3]

    #: Index of this locale's spelling in a (Latin, Pashto) village pair.
    village_script = 0
    _villages = None

    @classmethod
    def _village_table(cls):
        """``postcode -> [(Latin, Pashto), ...]``, loaded on first use."""
        if Provider._villages is None:
            from ..villages import by_postcode

            Provider._villages = by_postcode()
        return Provider._villages

    def village(self) -> str:
        """A real village, in this locale's script."""
        table = self._village_table()
        return self.random_element(table[self.random_element(sorted(table))])[self.village_script]

    # --- one coherent place ---------------------------------------------
    def _place(self):
        """``(province, locality, is_city, postcode, village)`` for one real place.

        The locality is the province's capital or one of its districts that
        has an official postcode. A rural place also names a real village
        inside that postcode area, when one is known.
        """
        province = self.province()
        districts = [d for d in self.districts[province][1:]
                     if (province, d) in self.district_postcodes]
        # roughly one address in three is in the provincial capital
        if not districts or self.generator.random.random() < 1 / 3:
            return province, self.cities[province], True, self.random_element(self.city_postcodes[province]), None
        district = self.random_element(districts)
        codes = self.district_postcodes[(province, district)]
        table = self._village_table()
        with_villages = [code for code in codes if code in table]
        if with_villages:
            code = self.random_element(with_villages)
            village = self.random_element(table[code])[self.village_script]
            return province, district, False, code, village
        return province, district, False, self.random_element(codes), None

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
        province, locality, is_city, postcode, village = self._place()
        first = village or f"{self.building_number()} {self._street_for(locality, is_city)}"
        where = locality if is_city else f"{locality} {self.district_word}"
        return self.separator.join((first, f"{postcode} {where}", f"{province} {self.province_word}"))
