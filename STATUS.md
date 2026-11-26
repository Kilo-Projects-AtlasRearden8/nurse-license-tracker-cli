# STATUS: nurse-license-tracker CLI

## What was built

A local-first Python CLI for nurses to track continuing education (CE) hours, nursing license renewal dates, and certification deadlines. Built by Asdale Dynamics, LLC. Educational tool only — not medical advice.

Package: `nurse_license_tracker/` with modules:
- `cli.py` — argparse CLI: `add-nurse`, `add-cert`, `log-ce`, `list`, `remind`, `export`
- `dates.py` — date math: `parse_date`, `validate_date`, `days_until`, `is_overdue`, `due_within`, `add_days`, `ce_progress`
- `store.py` — local JSON storage (default `~/.nurse_license_tracker/data.json`, overridable with `--data-file`); credentials sorted by expiry (soonest first)
- `export.py` — CSV export of all credentials (creates parent directories)
- `__main__.py` — enables `python3 -m nurse_license_tracker`

Tests: `tests/test_dates.py` (date math + validation), `tests/test_store.py` (save/load, find-by-name, upcoming/overdue, sorting), `tests/test_export.py` (CSV rows and export). 35 unittest cases total, stdlib only.

Config: `pyproject.toml` with console script `nurse-license-tracker = nurse_license_tracker.cli:main`.

## Files

```
LICENSE                 MIT, Copyright (c) 2026 Asdale Dynamics, LLC
README.md               Warm beginner-friendly Usage section with step-by-step walkthrough, example output, Asdale credit
idea.md                 Problem/who/today/alternatives/why/VERDICT: BUILD
pyproject.toml          Project metadata + entry point
nurse_license_tracker/  CLI package (stdlib only, no dependencies)
tests/                  test_dates.py, test_store.py, test_export.py
.gitignore              __pycache__, *.pyc, .env
STATUS.md               This file
```

## How to run it

```bash
# Install
pip install .

# Or run from source
python3 -m nurse_license_tracker --help

# Example workflow
python3 -m nurse_license_tracker add-nurse "Dylan Asdale" RN123456 IN \
  --expires 2026-12-01 --ce-required 24 --renews-every 2
python3 -m nurse_license_tracker add-cert "Dylan Asdale" BLS-9988 IN \
  --expires 2026-11-15
python3 -m nurse_license_tracker log-ce "Dylan Asdale" --hours 12
python3 -m nurse_license_tracker list
python3 -m nurse_license_tracker remind --within 60
python3 -m nurse_license_tracker export credentials.csv
```

## Verification results

- `python3 -m unittest discover -s tests` → **Ran 35 tests, OK** (offline, stdlib only)
- CLI smoke test passed end to end: add → add-cert → log CE (with over-limit warning) → list (sorted by expiry, soonest first) → remind (upcoming + overdue, sorted) → export CSV, all producing correct output
- Invalid dates (`not-a-date`, `10-31-2027`, `2027-13-01`) rejected with clear `ValueError`
- `LICENSE` line 3 exactly: `Copyright (c) 2026 Asdale Dynamics, LLC`
- README contains a Usage section with copy-paste commands and credits Asdale Dynamics, LLC
- Local-first: no network, no API keys, no secrets, no personal data in files
- Git initialized and committed; working tree clean; not pushed

## Known gaps

- No `--remove` or `--edit` command for correcting or deleting records (mistakes require deleting the data file and re-entering)
- Data file is a single JSON file with no file locking; concurrent writes not supported
- CE hours can be logged past the required total (warns but does not block)
- Tests cover dates/store/export; CLI command output is verified by manual smoke test rather than automated CLI tests
