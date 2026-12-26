from .. import Provider as ISBNProvider


class Provider(ISBNProvider):
    """ISBNs in Afghanistan's own registration group, 978-9936.

    Registrant ranges are those the International ISBN Agency publishes for
    the group (RangeMessage.xml): 0-1, 20-39, 400-799 and 8000-9999. The
    five digits after the group hold the registrant and the publication.
    """

    rules = {
        "978": {
            "9936": [
                ("00000", "19999", 1),
                ("20000", "39999", 2),
                ("40000", "79999", 3),
                ("80000", "99999", 4),
            ],
        },
    }
