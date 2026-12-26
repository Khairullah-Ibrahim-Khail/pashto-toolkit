from ..afghanistan import streets, tables
from ..en_AF import Provider as EnAfAddressProvider


class Provider(EnAfAddressProvider):
    """Afghan addresses in Pashto.

    Provinces, capitals and districts come from the table shared with
    ``en_AF``, so both locales describe the same places.
    """

    provinces, cities, districts = tables("pa_AF")
    streets = streets("pa_AF")

    district_word = "ولسوالي"
    province_word = "ولایت"
    # The Arabic-script comma, which Pashto text uses.
    separator = "، "
