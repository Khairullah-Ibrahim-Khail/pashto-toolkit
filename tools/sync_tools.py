"""Move the toolkit to the newest release of every tool on PyPI.

Each dependency in pyproject.toml is a tool, written as ``name>=version``.
For every tool with a newer release on PyPI, this raises the minimum to that
release. If anything changed, it also raises the toolkit's own patch version
and adds a CHANGELOG entry, and reports ``changed=true`` and the new version
to GitHub Actions. Standard library only.
"""

import json
import os
import pathlib
import re
import sys
import urllib.error
import urllib.request

import tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PYPROJECT = ROOT / "pyproject.toml"
INIT = ROOT / "src" / "pashto_toolkit" / "__init__.py"
CHANGELOG = ROOT / "CHANGELOG.md"


def as_tuple(version: str) -> tuple:
    return tuple(int(p) for p in re.findall(r"\d+", version)[:3])


def latest_on_pypi(name: str) -> str:
    with urllib.request.urlopen(f"https://pypi.org/pypi/{name}/json", timeout=30) as r:
        return json.load(r)["info"]["version"]


def output(key: str, value: str) -> None:
    path = os.environ.get("GITHUB_OUTPUT")
    if path:
        with open(path, "a", encoding="utf-8") as f:
            f.write(f"{key}={value}\n")
    print(f"{key}={value}")


def main() -> int:
    text = PYPROJECT.read_text(encoding="utf-8")
    project = tomllib.loads(text)["project"]
    updated = []
    for dep in project["dependencies"]:
        m = re.fullmatch(r"([A-Za-z0-9_.-]+)>=([0-9.]+)", dep.replace(" ", ""))
        if not m:
            print(f"skipped {dep!r}: not written as name>=version", file=sys.stderr)
            continue
        name, minimum = m.groups()
        try:
            newest = latest_on_pypi(name)
        except urllib.error.HTTPError as err:
            print(f"skipped {name}: PyPI answered {err.code}", file=sys.stderr)
            continue
        if as_tuple(newest) > as_tuple(minimum):
            text = text.replace(f'"{dep}"', f'"{name}>={newest}"')
            updated.append(f"{name} {newest}")
    if not updated:
        output("changed", "false")
        return 0

    major, minor, patch = as_tuple(project["version"])
    version = f"{major}.{minor}.{patch + 1}"
    text = re.sub(r'(?m)^version = "[^"]+"', f'version = "{version}"', text, count=1)
    PYPROJECT.write_text(text, encoding="utf-8")
    init = INIT.read_text(encoding="utf-8")
    INIT.write_text(re.sub(r'__version__ = "[^"]+"', f'__version__ = "{version}"', init, count=1), encoding="utf-8")
    log = CHANGELOG.read_text(encoding="utf-8")
    entry = f"## {version}\n\nNow installs {', '.join(updated)}.\n\n"
    CHANGELOG.write_text(log.replace("# Changelog\n\n", "# Changelog\n\n" + entry, 1), encoding="utf-8")
    output("changed", "true")
    output("version", version)
    return 0


if __name__ == "__main__":
    sys.exit(main())
