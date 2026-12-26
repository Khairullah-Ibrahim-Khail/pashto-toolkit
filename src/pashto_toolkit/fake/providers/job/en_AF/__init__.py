from ...person.names import column
from .. import Provider as BaseProvider
from ..jobs import JOBS


class Provider(BaseProvider):
    """Occupations in English, paired one to one with the Pashto list."""

    jobs = column(JOBS, "en_AF")
