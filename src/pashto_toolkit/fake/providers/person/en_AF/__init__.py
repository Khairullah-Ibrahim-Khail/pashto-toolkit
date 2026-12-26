import re

from .. import Provider as PersonProvider
from ..names import FAMILY_NAMES, FEMALE_FIRST_NAMES, MALE_FIRST_NAMES, column

"""
Afghanistan locale in Latin script (en_AF)

This package provides Pashto personal names in Latin script, in
common Afghan English spellings: male and female first names, last names, prefixes and
suffixes. Persian/Dari names are deliberately left out.
"""


class Provider(PersonProvider):
    prefixes_male = [
        "Mir", "Sardar", "Malik", "Khan", "Haji", "Mullah",
        "Ustad", "Mawlawi", "Sheikh", "Mufti", "Qazi", "Hafiz",
        "Al-Haj", "Sayyid", "Pir", "Ghazi", "Sahib", "Agha",
    ]
    prefixes_female = [
        "Mairman", "Aghele", "Bibi", "Muhtarama",
    ]

    suffixes = [
        "zai", "khel", "wal", "dost", "ullah", "uddin",
        "yar", "jan", "dad", "niaz", "mand", "baz",
        "war", "dil", "gul", "noor", "shah", "khan",
        "malik", "sardar", "wazir", "amir",
    ]

    pashto_male_first_names = column(MALE_FIRST_NAMES, "en_AF")

    pashto_female_first_names = column(FEMALE_FIRST_NAMES, "en_AF")

    last_names = column(FAMILY_NAMES, "en_AF")

    # ================ Email section =====================
    domains = [
        "gmail.com", "yahoo.com", "outlook.com", "afghanmail.com", "mail.com"
    ]

    def _slug_name(self, name):
        """``"Tahir Dawlatzai"`` -> ``"tahir.dawlatzai"``, or ``""``.

        Returns empty when the name has no Latin letters to work from, which
        is the case for a name in Pashto script.
        """
        if not name:
            return ""
        parts = [self._slug(part) for part in str(name).split()]
        parts = [p for p in parts if len(p) >= 2]
        if not parts:
            return ""
        return ".".join(parts[:2]) if len(parts) > 1 else parts[0]

    @staticmethod
    def _slug(value: str) -> str:
        """Strip a name down to the characters an address may contain.

        Several names are two words ("Bakht Awar"), which previously left a
        space inside the generated email address.
        """
        return re.sub(r"[^a-z0-9]+", "", value.lower())

    def _name_parts(self, name, gender=None):
        """``(given, family)`` of a full name from this table, or ``None``.

        An honorific may come first, and given and family names can be two
        words each, so every start and split point is tried.
        """
        if not name:
            return None
        given = set(self.pashto_male_first_names) | set(self.pashto_female_first_names)
        family = set(self.last_names)
        words = str(name).split()
        for start in range(len(words)):
            for cut in range(start + 1, len(words)):
                first, last = " ".join(words[start:cut]), " ".join(words[cut:])
                if first in given and last in family:
                    return first, last
        return None

    def username(self, gender=None, name=None):
        """Afghan-style username.

        ``name`` ties the username to a person already generated, so a record
        can be internally consistent: "Tahir Dawlatzai" gives
        ``tahir.dawlatzai42``, and "Zar Wareen Ahmadshah" gives
        ``zarwareen.ahmadshah42``. A name not from this table falls back to
        its first two words.
        """
        parts = self._name_parts(name, gender)
        from_name = (f"{self._slug(parts[0])}.{self._slug(parts[1])}" if parts
                     else self._slug_name(name))
        if from_name:
            return f"{from_name}{self.generator.random.randint(1, 999)}"

        if gender in ("F", "female"):
            first = self._slug(self.generator.random.choice(self.pashto_female_first_names))
        elif gender in ("M", "male"):
            first = self._slug(self.generator.random.choice(self.pashto_male_first_names))
        else:
            pool = self.pashto_male_first_names + self.pashto_female_first_names
            first = self._slug(self.generator.random.choice(pool))

        last = self._slug(self.generator.random.choice(self.last_names))
        number = str(self.generator.random.randint(1, 999))
        return f"{first}.{last}{number}"

    def user_name(self, gender=None, name=None):
        """Standard formatter name for :meth:`username`."""
        return self.username(gender, name)

    def email(self, gender=None, name=None):
        """Full email address. ``name`` ties it to a person already made."""
        return f"{self.username(gender, name)}@{self.generator.random.choice(self.domains)}"

    # =================End of the email section ==============

    # ---------- BASIC PARTS ----------

    def first_name_male(self):
        return self.generator.random.choice(self.pashto_male_first_names)

    def first_name_female(self):
        return self.generator.random.choice(self.pashto_female_first_names)

    def last_name(self):
        return self.generator.random.choice(self.last_names)

    def first_name(self):
        if self.generator.random.random() < 0.5:
            return self.first_name_male()
        return self.first_name_female()

    # ---------- FULL NAME ----------

    #: Share of generated full names that carry an honorific.
    honorific_probability = 0.25

    def name(self):
        if self.generator.random.random() < 0.5:
            first, prefixes = self.first_name_male(), self.prefixes_male
        else:
            first, prefixes = self.first_name_female(), self.prefixes_female

        parts = []
        # Several words are both a title and a given name, so a name whose
        # given name is already a title must not take another one in front,
        # or it comes out as "بی بی بی بی ..." / "Agha Wazir ...".
        if self.generator.random.random() < self.honorific_probability and not self._is_honorific(first):
            parts.append(self.generator.random.choice(prefixes))
        parts += [first, self.last_name()]
        return " ".join(parts)

    def _is_honorific(self, name):
        """True when the given name is, or begins with, a title.

        Titles can be two words (``بي بي``), so a whole-word prefix match is
        used rather than comparing the first word alone.
        """
        titles = set(self.prefixes_male) | set(self.prefixes_female)
        return any(name == title or name.startswith(title + " ") for title in titles)

    def name_male(self):
        return f"{self.first_name_male()} {self.last_name()}"

    def name_female(self):
        return f"{self.first_name_female()} {self.last_name()}"
