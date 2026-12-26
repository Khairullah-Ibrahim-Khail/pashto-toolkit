"""Whole-person records, assembled from the other providers."""

from typing import Any, Dict, Sequence

from ...core import BaseProvider
from ...types import SexLiteral


class Provider(BaseProvider):
    """One consistent record per call.

    The name matches the sex, the username and mail are built from the
    name, the residence is the address, and a person with a job is of
    working age.
    """

    #: Keys a full profile carries, in order.
    PROFILE_FIELDS: Sequence[str] = (
        "job", "company", "ssn", "residence", "blood_group", "website",
        "username", "name", "sex", "address", "mail", "birthdate",
    )
    SIMPLE_FIELDS: Sequence[str] = ("username", "name", "sex", "address", "mail", "birthdate")

    blood_groups: Sequence[str] = ("A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-")

    #: Ages of a person with an e-mail address of their own, and of a person
    #: with a job: an adult of working age.
    adult_ages = (18, 80)
    working_ages = (18, 65)

    def blood_group(self) -> str:
        return self.random_element(self.blood_groups)

    def _sex(self, sex: SexLiteral | None) -> SexLiteral:
        return sex if sex in ("M", "F") else self.random_element(("M", "F"))

    def _name_for(self, sex: SexLiteral) -> str:
        return self.generator.format("name_male" if sex == "M" else "name_female")

    #: Domains reserved for testing by RFC 2606: mail sent there reaches no one.
    reserved_mail_domains: Sequence[str] = ("example.com", "example.net", "example.org")

    def _identity(self, sex: SexLiteral, safe_mail: bool = False) -> Dict[str, Any]:
        """A name with a username and address derived from it.

        One record describes one person, so the username and mail are built
        from the name rather than drawn separately. In ``ps_AF`` the display
        name is in Pashto script and cannot be transliterated here, so the
        username falls back to the Latin pools; it still matches the mail.
        """
        name = self._name_for(sex)
        # pass the gender too, so the fallback pool matches when the display
        # name cannot be transliterated
        username = self.generator.format("user_name", sex, name)
        if safe_mail:
            domain = self.random_element(self.reserved_mail_domains)
        else:
            domain = self.generator.format("free_email_domain")
        return {"name": name, "username": username, "mail": f"{username}@{domain}"}

    def simple_profile(self, sex: SexLiteral | None = None, safe_mail: bool = False) -> Dict[str, Any]:
        """A small record: username, name, sex, address, mail, birthdate.

        ``safe_mail=True`` puts the mail at a domain reserved for testing
        (example.com, .net, .org), which are meant for non-deliverable test addresses.
        """
        chosen = self._sex(sex)
        identity = self._identity(chosen, safe_mail)
        return {
            "username": identity["username"],
            "name": identity["name"],
            "sex": chosen,
            "address": self.generator.format("address"),
            "mail": identity["mail"],
            "birthdate": self.generator.format("date_of_birth", *self.adult_ages),
        }

    def profile(
        self, fields: Sequence[str] | None = None, sex: SexLiteral | None = None, safe_mail: bool = False
    ) -> Dict[str, Any]:
        """A full record. ``fields`` selects a subset, in the order given.

        ``safe_mail=True`` puts the mail at a domain reserved for testing
        (example.com, .net, .org), which are meant for non-deliverable test addresses.
        """
        chosen = self._sex(sex)
        identity = self._identity(chosen, safe_mail)
        # one person lives in one place: the residence is the address
        address = self.generator.format("address")
        record: Dict[str, Any] = {
            "job": self.generator.format("job"),
            "company": self.generator.format("company"),
            "ssn": self.generator.format("afghan_id"),
            "residence": address,
            "blood_group": self.blood_group(),
            "website": [self.generator.format("url") for _ in range(self.random_int(1, 3))],
            "username": identity["username"],
            "name": identity["name"],
            "sex": chosen,
            "address": address,
            "mail": identity["mail"],
            # everyone in a full profile has a job, so is of working age
            "birthdate": self.generator.format("date_of_birth", *self.working_ages),
        }
        if fields is None:
            return record
        unknown = [field for field in fields if field not in record]
        if unknown:
            raise ValueError(f"Unknown profile fields {unknown}. Known: {sorted(record)}")
        return {field: record[field] for field in fields}
