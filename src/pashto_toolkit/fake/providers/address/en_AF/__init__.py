from .. import Provider as AddressProvider
from ..afghanistan import streets, tables


class Provider(AddressProvider):
    """Afghan addresses in Latin transliteration.

    Provinces, capitals and districts come from the table shared with
    ``pa_AF``, so both locales describe the same places.
    """

    provinces, cities, districts = tables("en_AF")
    streets = streets("en_AF")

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
        """A four-digit Afghan postcode.

        The first two digits, 10 to 43, identify the province and the last
        two the city or delivery zone (01-50) or the district (51-99).
        """
        return f"{self.random_int(10, 43)}{self.random_int(1, 99):02d}"

    # --- standard address contract -------------------------------------
    def street_name(self) -> str:
        return self.street()

    def street_address(self) -> str:
        return f"{self.street()} {self.building_number()}"

    def postcode(self) -> str:
        return self.postalcode()

    def state(self) -> str:
        """Afghanistan's first-level divisions are provinces."""
        return self.province()

    def administrative_unit(self) -> str:
        return self.province()

    def current_country_code(self) -> str:
        return "AF"

    def _place(self, province: str) -> str:
        """The district part of an address.

        A province's centre district carries the capital's name and is the
        city itself, so an address there names the city; elsewhere it names
        the district.
        """
        district = self.district(province)
        if district == self.cities[province]:
            return district
        return f"{district} {self.district_word}"

    def address(self) -> str:
        province = self.province()
        parts = (
            self.street_address(),
            self._place(province),
            f"{province} {self.province_word}",
            self.postcode(),
        )
        return self.separator.join(parts)
