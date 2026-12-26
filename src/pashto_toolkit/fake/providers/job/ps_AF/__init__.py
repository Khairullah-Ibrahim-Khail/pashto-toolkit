from ...person.names import column
from .. import Provider as BaseProvider
from ..jobs import JOBS


class Provider(BaseProvider):
    """Occupations in Pashto, paired one to one with the English list."""

    jobs = column(JOBS, "ps_AF")
