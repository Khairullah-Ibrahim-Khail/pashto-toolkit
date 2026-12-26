"""Afghanistan Pashto locale (``pa_AF``).

Personal names in Pashto script: male and female given names, family names,
honorifics, plus Latin-transliterated pools used to build usernames and email
addresses.
"""

import re

from .. import Provider as PersonProvider
from ..en_AF import Provider as _Latin
from ..names import FAMILY_NAMES, FEMALE_FIRST_NAMES, MALE_FIRST_NAMES, column, latin_of

#: Gender values username() understands, in either script and either
#: spelling of ی.
_FEMALE = ("F", "female", "ښځینه", "ښځينه")
_MALE = ("M", "male", "نارینه", "نارينه")


class Provider(PersonProvider):
    # ------------------------ PREFIXES ------------------------
    # Pashto honorifics / titles for male and female names
    # د نارینه او ښځینه نومونو لپاره پښتو لقبونه / احترامتي ټکي

    prefixes_male = [
        "مولوي", "الحاج", "قاري", "سردار", "خان", "حاجي",
        "ملا", "استاد", "سید", "ملک",
    ]

    # Pashto family-name endings, used by suffix(). Written separately here;
    # in a full name they are normally joined to the stem.
    suffixes = [
        "زی", "خېل", "وال", "مل", "یار", "ګل",
        "الدین",
    ]

    prefixes_female = [
        "آغلې", "محترمه", "بي بي", "میرمن", "ډاکټرې",
    ]

    pashto_male_first_names = column(MALE_FIRST_NAMES, "pa_AF")

    pashto_female_first_names = column(FEMALE_FIRST_NAMES, "pa_AF")

    last_names = column(FAMILY_NAMES, "pa_AF")

    # ================ Email section =====================
    # Usernames and email addresses are Latin, so they draw on the en_AF
    # transliterated pools rather than a copy of them.
    last_names_email = _Latin.last_names
    male_first_names = _Latin.pashto_male_first_names
    female_first_names = _Latin.pashto_female_first_names

    domains = [
        "gmail.com", "yahoo.com", "outlook.com", "afghanmail.com", "mail.com"
    ]

    # ---------- BASIC PARTS ----------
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

    #: Pashto spelling -> Latin spelling, for building a person's username.
    #: A few names are both a man's and a woman's, spelled alike in Pashto
    #: and differently in Latin (لمر: Lmar, Lamar), so each sex has its own.
    _latin_male = latin_of(MALE_FIRST_NAMES)
    _latin_female = latin_of(FEMALE_FIRST_NAMES)
    _latin_family = latin_of(FAMILY_NAMES)

    def _latin_name(self, name, gender=None):
        """``(given, family)`` in Latin for a Pashto name from this table.

        Returns ``None`` for a name the table does not know.

        An honorific may come first, and some given names begin with a word
        that is also a title (بي بي زره), so the whole name is tried before
        any leading word is skipped. Given and family names can be two words
        each, so every split point is tried.
        """
        if not name:
            return None
        words = str(name).split()
        if gender in _FEMALE:
            given = {**self._latin_male, **self._latin_female}
        else:
            given = {**self._latin_female, **self._latin_male}
        for start in range(len(words)):
            for cut in range(start + 1, len(words)):
                first, family = " ".join(words[start:cut]), " ".join(words[cut:])
                if first in given and family in self._latin_family:
                    return given[first], self._latin_family[family]
        return None

    def username(self, gender=None, name=None):
        """Afghan-style username, in Latin letters so it is address-safe.

        ``name`` ties the username to a person already generated. A Pashto
        name from this locale is turned into its Latin spelling from the same
        table, so ``زرشاله داور`` gives ``zarshala.dawar42``; a Latin name is
        used as it is.
        """
        parts = self._latin_name(name, gender)
        from_name = (f"{self._slug(parts[0])}.{self._slug(parts[1])}" if parts
                     else self._slug_name(name))
        if from_name:
            return f"{from_name}{self.generator.random.randint(1, 999)}"

        if gender in _FEMALE:
            pool = self.female_first_names
        elif gender in _MALE:
            pool = self.male_first_names
        else:
            pool = self.male_first_names + self.female_first_names

        first = self._slug(self.generator.random.choice(pool))

        last = self._slug(self.generator.random.choice(self.last_names_email))
        number = str(self.generator.random.randint(1, 999))
        return f"{first}.{last}{number}"

    def user_name(self, gender=None, name=None):
        """Standard formatter name for :meth:`username`."""
        return self.username(gender, name)

    def email(self, gender=None, name=None):
        """Full email address. ``name`` ties it to a person already made."""
        return f"{self.username(gender, name)}@{self.generator.random.choice(self.domains)}"

        # =================End of the email section ==============

    def first_name_male(self):
        first = self.generator.random.choice(self.pashto_male_first_names)
        return first

    def first_name_female(self):
        firstFemale = self.generator.random.choice(self.pashto_female_first_names)
        return firstFemale

    def last_name(self):
        last = self.generator.random.choice(self.last_names)
        return last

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
