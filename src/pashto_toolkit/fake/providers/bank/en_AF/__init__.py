from .. import Provider as BankProvider


class Provider(BankProvider):
    """Afghan Bank provider in English"""

    country_code = "AF"
    # The BBAN excludes the country code; iban() prepends it with the
    # check digits. Afghanistan has no registered IBAN format, so this is
    # a plausible 16-digit basic account number.
    bban_format = "################"

    swift_bank_codes = (
        "DAAF", "AZBK", "KBLK", "MWBK", "PSBK",
        "AUAF", "FMBK", "STCA", "BMIA", "GHZN",
    )
    swift_location_codes = ("KA", "HE", "LO", "PA", "KU", "BE", "FA", "ZA", "JO", "GH")
    # A BIC branch code is exactly 3 characters; XXX means the primary office.
    swift_branch_codes = ("001", "002", "003", "004", "005", "ATM", "XXX", "BR1", "BR2")

    #: Banks operating in Afghanistan. pa_AF holds the same banks, in the
    #: same order, in Pashto.
    banks = (
        "Da Afghanistan Bank",
        "Afghanistan International Bank",
        "Azizi Bank",
        "Bank-e-Millie Afghan",
        "New Kabul Bank",
        "Pashtany Bank",
        "Maiwand Bank",
        "Afghan United Bank",
        "Ghazanfar Bank",
        "Islamic Bank of Afghanistan",
        "First MicroFinance Bank",
    )

    def account_number(self) -> str:
        """A basic account number: the BBAN, without country or check digits."""
        return self.bban()

    def swift_code(self):
        """An 11-character BIC. Alias of ``swift(11)``.

        A BIC is 4 bank characters, 2 country, 2 location and an optional 3
        for the branch, so the country code cannot be left out.
        """
        return self.swift(11)
