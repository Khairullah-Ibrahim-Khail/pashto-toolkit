"""Let an old module path keep working after a tool moved to its own package.

``install_alias("pashto_toolkit.fake", "pashto_faker")`` makes
``import pashto_toolkit.fake.providers`` return the very same module object as
``import pashto_faker.providers``, so classes and data are shared, not copied.
"""

import importlib
import importlib.abc
import importlib.util
import sys


class _AliasFinder(importlib.abc.MetaPathFinder, importlib.abc.Loader):
    def __init__(self, alias: str, target: str) -> None:
        self.alias = alias
        self.target = target

    def find_spec(self, fullname, path=None, target=None):
        if fullname == self.alias or fullname.startswith(self.alias + "."):
            return importlib.util.spec_from_loader(fullname, self)
        return None

    def create_module(self, spec):
        return importlib.import_module(self.target + spec.name[len(self.alias):])

    def exec_module(self, module):
        """The target module is already loaded; nothing to run."""


def install_alias(alias: str, target: str) -> None:
    """Serve every module under ``alias`` from the same path under ``target``."""
    if not any(isinstance(f, _AliasFinder) and f.alias == alias for f in sys.meta_path):
        sys.meta_path.insert(0, _AliasFinder(alias, target))
