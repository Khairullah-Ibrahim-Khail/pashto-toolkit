"""Pashto Toolkit: the Pashto language tools in one install.

``pip install pashto-toolkit`` installs every tool below. Each tool is also a
library of its own, developed in its own repository and installable alone.

==============  ==================  ============================================
Tool            Package             Import
==============  ==================  ============================================
Pashto Faker    ``pashto-faker``    ``from pashto_faker import PashtoFaker``
Pashto Stemmer  ``pashto-stemmer``  ``from pashto_stemmer import PashtoStemmer``
==============  ==================  ============================================

For code written for pashto-toolkit 0.1, the names it used still work:

    from pashto_toolkit import PashtoFaker
    from pashto_toolkit.fake import BaseProvider
"""

from pashto_faker import (
    DEFAULT_LOCALE,
    LOCALES,
    PROVIDER_TYPES,
    Generator,
    PashtoFaker,
    UnknownFormatter,
    add_providers,
    available_locales,
    provider_class,
    provider_classes,
)
from pashto_stemmer import PashtoStemmer

from ._alias import install_alias

__version__ = "0.3.0"

#: every tool the toolkit installs: import name -> PyPI package name
TOOLS = {
    "pashto_faker": "pashto-faker",
    "pashto_stemmer": "pashto-stemmer",
}

# pashto_toolkit.fake and everything below it are the pashto_faker package
install_alias("pashto_toolkit.fake", "pashto_faker")

__all__ = [
    "DEFAULT_LOCALE",
    "Generator",
    "LOCALES",
    "PROVIDER_TYPES",
    "PashtoFaker",
    "PashtoStemmer",
    "TOOLS",
    "UnknownFormatter",
    "__version__",
    "add_providers",
    "available_locales",
    "provider_class",
    "provider_classes",
]
