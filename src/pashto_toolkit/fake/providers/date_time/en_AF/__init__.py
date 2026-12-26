from .. import Provider as DateTimeProvider


class Provider(DateTimeProvider):
    """Dates for ``en_AF``: English (Gregorian) day and month names."""

    calendar = "gregorian"

    # The week starts on Saturday.
    day_names = (
        "Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday",
    )

    # Gregorian months; slot 0 is unused so slot 1 is January.
    month_names = (
        "",
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December",
    )
