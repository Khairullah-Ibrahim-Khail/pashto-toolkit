from .. import Provider as DateTimeProvider


class Provider(DateTimeProvider):
    """Dates for ``pa_AF``: Afghan day and solar month names in Pashto."""

    # The week starts on Saturday. These are the names in everyday and
    # official use in Afghanistan.
    day_names = (
        "شنبه",        # Saturday
        "یکشنبه",      # Sunday
        "دوشنبه",      # Monday
        "سه شنبه",     # Tuesday
        "چهارشنبه",    # Wednesday
        "پنجشنبه",     # Thursday
        "جمعه",        # Friday
    )

    # Solar months; slot 0 is unused so slot 1 is وری (Hamal), which begins
    # at the March equinox.
    month_names = (
        "",
        "وری", "غویی", "غبرګولی", "چنګاښ", "زمری", "وږی",
        "تله", "لړم", "لیندۍ", "مرغومی", "سلواغه", "کب",
    )
