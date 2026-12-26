from .. import Provider as DateTimeProvider


class Provider(DateTimeProvider):
    """Dates for ``en_AF``: Pashto day names and solar month names, transliterated."""

    # The week starts on Saturday.
    day_names = (
        "Peelanay",   # Saturday
        "Yonay",      # Sunday
        "Donay",      # Monday
        "Manznay",    # Tuesday
        "Tsalornay",  # Wednesday
        "Pindznay",   # Thursday
        "Juma",       # Friday
    )

    # Solar months; slot 0 is unused so slot 1 is Hamal, which begins at the
    # March equinox.
    month_names = (
        "",
        "Hamal", "Sawr", "Jawza", "Saratān", "Asad", "Sonbola",
        "Mizān", "Aqrab", "Qaws", "Jadi", "Dalwa", "Hut",
    )
