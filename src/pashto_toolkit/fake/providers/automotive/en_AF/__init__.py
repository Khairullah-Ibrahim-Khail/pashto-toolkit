from .. import Provider as AutomotiveProvider


class Provider(AutomotiveProvider):
    """
    Afghan automotive license plate provider for en_AF locale.
    Generates custom Afghan-style license plates.
    """

    # A two-letter code for each of the 34 provinces. Afghan plates write
    # the province name in script; these Latin codes are an illustrative
    # stand-in for systems that store plates in ASCII.
    provinces = [
        "BD", "BG", "BN", "BL", "BM", "PY", "PK", "PR", "PN", "TK",
        "DK", "JZ", "AR", "ZB", "SM", "SP", "GR", "GZ", "FR", "FA",
        "KB", "KP", "KN", "KZ", "KR", "LM", "LG", "MD", "NM", "NG",
        "NR", "HL", "HR", "KH",
    ]

    # Your custom license plate formats
    license_formats = (
        "{} ####",  # e.g., BD 1234
        "{} ### ##",  # e.g., BG 123 45
        "{} ## ###",  # e.g., BL 12 345
        "{} #### ##",  # e.g., BM 1234 56
    )

    def license_plate(self):
        """Return a randomly generated Afghan-style license plate."""
        province = self.generator.random.choice(self.provinces)
        pattern = self.generator.random.choice(self.license_formats)
        plate = pattern.format(province)

        # Replace # with random digits
        plate = ''.join([str(self.generator.random.randint(0, 9)) if c == '#' else c for c in plate])
        return plate
