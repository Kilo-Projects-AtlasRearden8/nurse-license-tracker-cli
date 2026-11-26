# Nurse License Tracker CLI

A local-first command-line tool for nurses to track continuing education (CE) hours, nursing license renewal dates, and certification deadlines. Built by **Asdale Dynamics, LLC** — beginner-friendly, practical tools that work offline with no accounts, no API keys, and no network calls.

Educational tool only. Not medical advice.

## What it tracks

- Nursing license expiration dates (state + license number)
- Certification expiration dates (BLS, ACLS, PALS, CCRN, etc.)
- CE hours completed vs. CE hours required per renewal period
- Days until each deadline, with overdue flagging
- Upcoming-deadline reminders within a configurable window
- CSV export of every tracked credential

Everything lives in one local JSON file (`~/.nurse_license_tracker/data.json` by default, or a path you choose with `--data-file`). Nothing leaves your machine.

## Install

```bash
# From the project folder
pip install .

# Or run straight from source
python3 -m nurse_license_tracker --help
```

## Usage

Copy-paste these commands to get started:

```bash
# Add a nursing license (expires Oct 31, 2027, 24 CE hours required, renews every 2 years)
python3 -m nurse_license_tracker add-nurse "Dylan Asdale" RN123456 IN \
  --expires 2027-10-31 --ce-required 24 --renews-every 2

# Add a certification (e.g. BLS)
python3 -m nurse_license_tracker add-cert "Dylan Asdale" BLS-9988 IN \
  --expires 2028-03-15 --ce-required 0

# Log CE hours toward a license
python3 -m nurse_license_tracker log-ce "Dylan Asdale" --hours 12

# List every tracked credential with days until expiry and CE progress
python3 -m nurse_license_tracker list

# Show deadlines coming up within 30 days, plus anything overdue
python3 -m nurse_license_tracker remind --within 30

# Export all credentials to CSV
python3 -m nurse_license_tracker export credentials.csv
```

### Command reference

| Command | Purpose |
|---------|---------|
| `add-nurse NAME NUMBER STATE --expires YYYY-MM-DD` | Record a nursing license |
| `add-cert NAME NUMBER STATE --expires YYYY-MM-DD` | Record a certification |
| `log-ce NAME --hours N` | Add CE hours to a credential |
| `list` | Print all credentials with status |
| `remind [--within N]` | Show upcoming (default 30 days) and overdue deadlines |
| `export PATH` | Write all credentials to a CSV file |
| `--data-file PATH` | Use a custom local JSON data file |

### Options shared by `add-nurse` and `add-cert`

- `--ce-required N` — CE hours required per renewal period (default 0)
- `--renews-every N` — Renewal period in years (optional)
- `--notes "text"` — Free-text notes

## Data storage

The tracker stores everything in a local JSON file. Default location:

```
~/.nurse_license_tracker/data.json
```

Use `--data-file` to point it anywhere you like (a USB drive, a synced folder, etc.). The file is plain JSON and contains only what you enter — no personal data is collected or sent anywhere.

## Tests

Date math is covered by offline tests using only the Python standard library:

```bash
python3 -m unittest discover -s tests
```

Expected result:

```
Ran 18 tests ... OK
```

No network, no packages to install beyond Python 3.9+.

## Local-first, no keys

- No account required
- No subscription
- No API keys
- No network access
- No secrets or personal data stored by the tool

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See [LICENSE](LICENSE).

## About Asdale Dynamics, LLC

Asdale Dynamics, LLC (Indiana, formed Oct 2026) is founded by Dylan Asdale, a registered nurse turned AI author. The LLC publishes beginner-friendly AI education, books, guides, and practical open-source tools. This CLI is one of those tools — warm, clear, tested, and built for real people managing real paperwork.

Learn more at dylanasdale.github.io and in *The Massive AI Manual*.
