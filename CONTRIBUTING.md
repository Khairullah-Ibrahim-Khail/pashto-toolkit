# Contributing

Pashto Toolkit gathers the Pashto language tools into one install. The tools
themselves are developed in their own repositories, so most contributions
belong there:

| Tool | Repository |
|---|---|
| Pashto Faker | <https://github.com/Khairullah-Ibrahim-Khail/pashto-faker> |
| Pashto Stemmer | <https://github.com/Khairullah-Ibrahim-Khail/Pashto_Stemmer> |

A change merged into a tool reaches the toolkit on its own. Once the tool
publishes a new release on PyPI, the toolkit picks it up on the 1st or 16th
of the month (or sooner, when the sync is run by hand): it raises its
requirement to the new release, runs its tests and publishes a new version of
`pashto-toolkit`.

This repository holds only the toolkit itself: the list of tools, the names
kept for code written for pashto-toolkit 0.1, and the sync.

## Getting set up

```bash
git clone https://github.com/Khairullah-Ibrahim-Khail/pashto-toolkit
cd pashto-toolkit
python -m venv .venv
.venv/bin/pip install -e ".[dev]"
.venv/bin/pytest
.venv/bin/ruff check .
```

## Adding a tool

1. Publish the tool on PyPI as its own package.
2. Add it to `dependencies` in `pyproject.toml` as `name>=version`.
3. Add its import name to `TOOLS` in `src/pashto_toolkit/__init__.py`, and a
   line to the table in the README.

The tests check that every tool in `TOOLS` is installed and importable.
