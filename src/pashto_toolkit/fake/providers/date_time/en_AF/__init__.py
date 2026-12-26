from .. import Provider as DateTimeProvider


class Provider(DateTimeProvider):
    """Dates for ``en_AF``: Afghan day and solar month names, transliterated."""

    # The week starts on Saturday.
    day_names = (
        "Shanba",       # Saturday
        "Yakshanba",    # Sunday
        "Doshanba",     # Monday
        "Seshanba",     # Tuesday
        "Charshanba",   # Wednesday
        "Panjshanba",   # Thursday
        "Juma",         # Friday
    )

    # Solar months; slot 0 is unused so slot 1 is Hamal, which begins at the
    # March equinox.
    month_names = (
        "",
        "Hamal", "Sawr", "Jawza", "Saratan", "Asad", "Sunbula",
        "Mizan", "Aqrab", "Qaws", "Jadi", "Dalw", "Hut",
    )
