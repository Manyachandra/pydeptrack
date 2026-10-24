# pydeptrack

A lightweight Python CLI for identifying candidate unused internal packages by scanning import usage across a repository.

## About

Many Python repositories accumulate internal packages that are no longer imported anywhere. `pydeptrack` provides a fast, stdlib-first scanner to surface these candidates so maintainers can prune or consolidate dead modules.

This tool focuses on **direct top-level import usage**. It does not evaluate dynamic imports, side-effect-only imports, or runtime module loading. It is intended as a signal, not as an absolute authority.

## Features

* Scan a repository tree for Python packages (`__init__.py`) and top-level importers.
* Report which internal packages are imported and which are unused candidates.
* Plain text or JSON output via `--output`.
* Stdlib/package-project friendly; optional `typer` CLI.
* Works with Python 3.10+.

## Installation

```bash
cd src
python -m pip install .
```

## Usage

```bash
# Scan the current project
pydeptrack .

# JSON output
pydeptrack . --output json

# CLI entrypoint source install
PYTHONPATH=src python -m pydeptrack.cli .

# Module-level entry point (python -m)
python -m pydeptrack.cli .
```

## Output behavior

* Packages imported at the top level by another module are considered **used**.
* Packages with no importer are reported as **unused candidates**.
* The tool compares filesystem package names from `__init__.py` files with top-level names from absolute imports. Mismatched package layout versus import name can produce false positives; this is intentional signal, not exhaustive verification.
* Exit code `1` when unused candidates are found; `0` otherwise.

## Project structure

```text
pydeptrack/
  src/pydeptrack/
    __init__.py
    cli.py
    models.py
    report.py
    scanner.py
  tests/
    test_pydeptrack.py
  docs/
    usage.md
  pyproject.toml
  README.md
```

## Tags

python, dependencies, imports, static-analysis, cli, developer-tools
