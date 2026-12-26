from ..en_AF import Provider as EnAfBankProvider


class Provider(EnAfBankProvider):
    """Afghan bank provider in Pashto.

    IBAN/SWIFT/account formats are shared with ``en_AF`` because they are not
    language-dependent; only the bank names are localized.
    """

    banks = (
        "د افغانستان بانک",
        "د افغانستان نړیوال بانک",
        "عزیزي بانک",
        "بانک ملي افغان",
        "نوی کابل بانک",
        "پښتني بانک",
        "میوند بانک",
        "افغان یونایټډ بانک",
        "غضنفر بانک",
        "د افغانستان اسلامي بانک",
        "لومړنی مایکروفاینانس بانک",
    )
