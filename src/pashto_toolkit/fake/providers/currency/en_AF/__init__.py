from .. import Provider as CurrencyProvider


class Provider(CurrencyProvider):
    """Currencies for the ``en_AF`` locale.

    ``pricetag()`` comes from the base provider: ``AFN`` and an amount drawn
    from the same range as ``pa_AF`` uses, so the two locales price alike.
    """
