from .. import Provider as DateTimeProvider


class Provider(DateTimeProvider):
    """Dates for ``ps_AF``: Pashto day names and Pashto solar month names."""

    # The week starts on Saturday. Pashto day names.
    day_names = (
        "پیلنۍ",   # Saturday
        "یونۍ",    # Sunday
        "دونۍ",    # Monday
        "منځنۍ",   # Tuesday
        "څلورنۍ",  # Wednesday
        "پینځنۍ",  # Thursday
        "جمعه",    # Friday
    )

    # Solar months; slot 0 is unused so slot 1 is وری (Hamal), which begins
    # at the March equinox.
    month_names = (
        "",
        "وری", "غویی", "غبرګولی", "چنګاښ", "زمری", "وږی",
        "تله", "لړم", "لیندۍ", "مرغومی", "سلواغه", "کب",
    )
