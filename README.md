# Nurse License Tracker CLI

A gentle, local-first command-line tool that helps nurses keep track of continuing education (CE) hours, nursing license renewal dates, and certification deadlines — all in one place on your own computer.

Built by **Asdale Dynamics, LLC**, founded by Dylan Asdale, a registered nurse turned AI author. This is an educational tool only — it is not medical advice.

## What it helps you track

- Nursing license expiration dates (with state and license number)
- Certification expiration dates (BLS, ACLS, PALS, CCRN, and more)
- CE hours completed versus CE hours required per renewal period
- How many days are left before each deadline, with overdue flagging
- Upcoming deadlines within a window you choose (default: 30 days)
- CSV export of every credential you've entered

Everything stays on your machine in a single local JSON file. No account, no subscription, no API keys, and nothing is ever sent over the network.

## What you'll need

- Python 3.9 or newer (already installed on most Mac and Linux systems)
- That's it — no extra packages to install

## Install

You can run the tool straight from this folder without installing anything:

```bash
python3 -m nurse_license_tracker --help
```

Or install it as a command you can run from anywhere:

```bash
pip install .
```

After installing, the `nurse-license-tracker` command is available.

## Usage — step by step

Here's a complete walkthrough you can copy and paste. We'll track a sample Indiana RN whose license expires December 1, 2026 and requires 24 CE hours, plus a BLS certification expiring November 15, 2026.

### 1. Add a nursing license

```bash
python3 -m nurse_license_tracker add-nurse "Dylan Asdale" RN123456 IN \
  --expires 2026-12-01 --ce-required 24 --renews-every 2 \
  --notes "Indiana RN license"
```

### 2. Add a certification

```bash
python3 -m nurse_license_tracker add-cert "Dylan Asdale" BLS-9988 IN \
  --expires 2026-11-15
```

### 3. Log CE hours

As you complete CE hours, log them:

```bash
python3 -m nurse_license_tracker log-ce "Dylan Asdale" --hours 12
python3 -m nurse_license_tracker log-ce "Dylan Asdale" --hours 12
```

If you log more hours than required, you'll see a friendly note saying you're above the required total.

### 4. See all your credentials

Credentials are shown with the soonest-expiring first, so the most urgent deadline is always at the top:

```bash
python3 -m nurse_license_tracker list
```

Example output:

```
Name          Kind           Number     State  Expires     Status   CE   
------------  -------------  ---------  -----  ----------  -------  -----
Dylan Asdale  certification  BLS-9988   IN     2026-11-15  OVERDUE  n/a  
Dylan Asdale  license        RN123456   IN     2026-12-01  5 days   24/24
```

### 5. Check reminders

See what's expiring soon (within 30 days by default) and what's already overdue:

```bash
python3 -m nurse_license_tracker remind --within 60
```

Example output:

```
=== Reminders (expires within 60 days) ===
- Dylan Asdale (license): 2026-12-01 — due in 5 day(s)

=== Overdue ===
- Dylan Asdale (certification): 2026-11-15 — overdue by 11 day(s)
```

### 6. Export to CSV

Save all your credentials to a spreadsheet-friendly CSV file:

```bash
python3 -m nurse_license_tracker export my-credentials.csv
```

## Command reference

| Command | What it does |
|---------|--------------|
| `add-nurse NAME NUMBER STATE --expires YYYY-MM-DD` | Record a nursing license |
| `add-cert NAME NUMBER STATE --expires YYYY-MM-DD` | Record a certification |
| `log-ce NAME --hours N` | Add CE hours to a credential |
| `list` | Show all credentials, soonest-expiring first |
| `remind [--within N]` | Show upcoming (default 30 days) and overdue deadlines |
| `export PATH` | Write all credentials to a CSV file |
| `--data-file PATH` | Use a custom local JSON data file |

### Options for `add-nurse` and `add-cert`

- `--ce-required N` — CE hours required per renewal period (default: 0)
- `--renews-every N` — Renewal period in years (optional)
- `--notes "text"` — Free-text notes

## Where your data lives

By default, everything is stored in:

```
~/.nurse_license_tracker/data.json
```

Use `--data-file` to store it somewhere else — a USB drive, a synced folder, anywhere you like. The file is plain JSON containing only what you typed in. No personal data is collected or sent anywhere.

## Tests

The date math (days until expiry, overdue checks, CE progress) is covered by offline tests using only the Python standard library:

```bash
python3 -m unittest discover -s tests
```

Expected result:

```
Ran 35 tests ... OK
```

No network and no extra packages needed.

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
