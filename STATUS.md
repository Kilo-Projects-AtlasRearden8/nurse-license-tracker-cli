# STATUS: nurse-license-tracker CLI

## What was built

A local-first Python CLI for nurses to track continuing education (CE) hours, nursing license renewal dates, and certification deadlines. Built by Asdale Dynamics, LLC. Educational tool only — not medical advice.

Package: `nurse_license_tracker/` with modules:
- `cli.py` — argparse CLI: `add-nurse`, `add-cert`, `log-ce`, `list`, `remind`, `export`
- `dates.py` — date math: `parse_date`, `days_until`, `is_overdue`, `due_within`, `add_days`, `ce_progress`
- `store.py` — local JSON storage (default `~/.nurse_license_tracker/data.json`, overridable with `--data-file`)
- `export.py` — CSV export of all credentials
- `__main__.py` — enables `python3 -m nurse_license_tracker`

Tests: `tests/test_dates.py` — 18 unittest cases covering date parsing, days-until, overdue, due-within windows, day shifting, and CE progress (including division-by-zero guard).

Config: `pyproject.toml` with console script `nurse-license-tracker = nurse_license_tracker.cli:main`.

## Files

```
LICENSE                 MIT, Copyright (c) 2026 Asdale Dynamics, LLC
README.md               Usage section with copy-paste commands, Asdale credit
idea.md                 Problem/who/today/alternatives/why/VERDICT: BUILD
pyproject.toml          Project metadata + entry point
nurse_license_tracker/  CLI package (stdlib only, no dependencies)
tests/test_dates.py     Offline date math tests
.gitignore              __pycache__, *.pyc, .env
```

## How to run it

```bash
# Install
pip install .

# Or run from source
python3 -m nurse_license_tracker --help

# Example workflow
python3 -m nurse_license_tracker add-nurse "Dylan Asdale" RN123456 IN \
  --expires 2027-10-31 --ce-required 24 --renews-every 2
python3 -m nurse_license_tracker log-ce "Dylan Asdale" --hours 12
python3 -m nurse_license_tracker list
python3 -m nurse_license_tracker remind --within 30
python3 -m nurse_license_tracker export credentials.csv
```

## Verification results

- `python3 -m unittest discover -s tests` → **Ran 18 tests, OK** (offline, stdlib only)
- CLI smoke test passed end to end: add → log CE → list → remind → export CSV, all producing correct output
- `LICENSE` line 3 exactly: `Copyright (c) 2026 Asdale Dynamics, LLC`
- README contains a Usage section with copy-paste commands and credits Asdale Dynamics, LLC
- Local-first: no network, no API keys, no secrets, no personal data in files
- Git initialized and committed as `5432f7c` (root commit on `master`); working tree clean; not pushed

## Known gaps

- No validation that CE hours logged don't exceed required (display caps percent at 100)
- `list`/`remind` ordering follows insertion order, not sorted by expiry date
- No `--remove` or `--edit` command for correcting records
- Data file is a single JSON file with no file locking; concurrent writes not supported
- Tests cover `dates.py` only; CLI commands were verified by manual smoke test, not automated
