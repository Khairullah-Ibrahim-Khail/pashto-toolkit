import random as _random
from datetime import date, timedelta
from typing import List, Optional, Tuple

from ....types import SexLiteral
from .. import Provider as PassportProvider


def add_years(day: date, years: int) -> date:
    """``day`` moved ``years`` years on; 29 February becomes 28 February
    when the target year is not a leap year."""
    try:
        return day.replace(year=day.year + years)
    except ValueError:
        return day.replace(year=day.year + years, day=28)


class Provider(PassportProvider):
    """Afghan passport numbers, dates and holders.

    The holder's name comes from the locale's person provider, through the
    base :meth:`passport_owner`, so passports and every other record draw on
    one set of names.
    """

    # Passports issued since January 2018 carry a number beginning with P;
    # older ones began with O.
    passport_number_formats = (
        "P########",
        "P########",
        "P########",
        "O########",
    )

    #: The two validities on offer, in years.
    validities = (5, 10)
    #: Holders younger than this get the shorter validity.
    adult_age = 18

    def passport_dates(self, birthday: Optional[date] = None) -> Tuple[date, date]:
        """Issue and expiry dates for a passport that is valid today.

        Afghan passports run for 5 or 10 years; a minor's runs for 5. The
        issue date is never before the birthday and never after today.

        ``birthday`` defaults to today. It is resolved per call rather than in
        the signature, where it would be frozen at import time.
        """
        today = date.today()
        if birthday is None:
            birthday = today
        if birthday > today:
            raise ValueError("birthday cannot be in the future")
        age = today.year - birthday.year - ((today.month, today.day) < (birthday.month, birthday.day))
        years = self.validities[0] if age < self.adult_age else self.random_element(self.validities)
        # Still valid today: issued within the last `years` years.
        earliest = max(birthday, add_years(today, -years) + timedelta(days=1))
        issued = self.generator.date_between_dates(earliest, today)
        return issued, add_years(issued, years)

    def passport_gender(self, seed: int = 0) -> SexLiteral:
        """``M``, ``F`` or, rarely, ``X``.

        A non-zero ``seed`` makes this one call repeatable without disturbing
        the generator's own sequence.
        """
        rng = _random.Random(seed) if seed != 0 else self.generator.random
        genders: List[SexLiteral] = ["M", "F", "X"]
        return rng.choices(genders, weights=[0.493, 0.493, 0.014], k=1)[0]
