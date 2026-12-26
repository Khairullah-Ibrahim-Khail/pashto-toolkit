from .. import Provider as BarcodeProvider


class Provider(BarcodeProvider):
    """Barcodes for the ``en_AF`` locale.

    Afghanistan has no GS1 member organisation and so no GS1 prefix of its
    own: goods sold there carry the codes of the country that registered
    them. ``localized_ean()`` therefore has no local prefix to apply and
    produces an ordinary EAN with a correct check digit.
    """
