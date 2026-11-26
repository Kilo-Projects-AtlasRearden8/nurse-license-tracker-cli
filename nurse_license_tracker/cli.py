"""Command-line interface for the nurse license tracker."""

from __future__ import annotations

import argparse
import sys
from typing import Sequence

from .dates import ce_progress, days_until, format_date, is_overdue, parse_date
from .export import export_csv
from .store import Credential, Store, DEFAULT_DATA_FILE


def _store_from_args(data_file: str | None) -> Store:
    return Store.load(data_file or DEFAULT_DATA_FILE)


def _credential_table(credentials: list) -> list[list[str]]:
    rows: list[list[str]] = []
    for c in credentials:
        expires = parse_date(c.expires)
        delta = days_until(expires)
        status = "OVERDUE" if is_overdue(expires) else f"{delta} days"
        ce = f"{c.ce_completed}/{c.ce_required}" if c.ce_required > 0 else "n/a"
        rows.append(
            [c.name, c.kind, c.number, c.state, c.expires, status, ce]
        )
    return rows


def cmd_add(args: argparse.Namespace) -> int:
    store = _store_from_args(args.data_file)
    kind = "license" if args.command == "add-nurse" else "certification"
    credential = Credential(
        name=args.name,
        kind=kind,
        number=args.number,
        state=args.state,
        expires=args.expires,
        ce_required=args.ce_required,
        ce_completed=0,
        renews_every_years=args.renews_every,
        notes=args.notes or "",
    )
    store.add(credential)
    print(f"Added {kind}: {args.name} ({args.number}, {args.state}) expires {args.expires}")
    return 0


def cmd_log_ce(args: argparse.Namespace) -> int:
    store = _store_from_args(args.data_file)
    matches = store.find_by_name(args.name)
    if not matches:
        print(f"No credential found for name: {args.name}")
        return 1
    for c in matches:
        c.ce_completed += args.hours
    store.save()
    for c in matches:
        percent, met = ce_progress(c.ce_completed, c.ce_required)
        line = (
            f"Logged {args.hours} CE hour(s) for {c.name} ({c.kind}): "
            f"{c.ce_completed}/{c.ce_required} hours ({percent}%)"
        )
        if c.ce_required > 0 and c.ce_completed > c.ce_required:
            line += " — above required total"
        print(line)
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    store = _store_from_args(args.data_file)
    if not store.credentials:
        print("No credentials tracked yet. Add one with 'add-nurse' or 'add-cert'.")
        return 0
    header = ["Name", "Kind", "Number", "State", "Expires", "Status", "CE"]
    rows = _credential_table(store.sorted_by_expiry())
    widths = [max(len(str(row[i])) for row in [header] + rows) for i in range(len(header))]

    def line(row: list[str]) -> str:
        return "  ".join(str(cell).ljust(widths[i]) for i, cell in enumerate(row))

    print(line(header))
    print(line(["-" * w for w in widths]))
    for row in rows:
        print(line(row))
    return 0


def cmd_remind(args: argparse.Namespace) -> int:
    store = _store_from_args(args.data_file)
    window = args.within
    upcoming = store.upcoming(window)
    overdue = store.overdue()

    print(f"=== Reminders (expires within {window} days) ===")
    if not upcoming:
        print("No upcoming deadlines.")
    else:
        for c in upcoming:
            days = days_until(parse_date(c.expires))
            print(f"- {c.name} ({c.kind}): {c.expires} — due in {days} day(s)")

    print(f"\n=== Overdue ===")
    if not overdue:
        print("No overdue credentials.")
    else:
        for c in overdue:
            days = days_until(parse_date(c.expires))
            print(f"- {c.name} ({c.kind}): {c.expires} — overdue by {abs(days)} day(s)")

    if not upcoming and not overdue:
        print("\nAll clear!")
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    store = _store_from_args(args.data_file)
    export_csv(store, args.path)
    print(f"Exported {len(store.credentials)} credential(s) to {args.path}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="nurse-license-tracker",
        description="Local-first CLI for nurses to track CE hours, license renewal dates, and certification deadlines.",
    )
    parser.add_argument(
        "--data-file",
        default=None,
        help="Path to the local JSON data file (default: ~/.nurse_license_tracker/data.json)",
    )

    sub = parser.add_subparsers(dest="command", required=True)

    def add_credential_cmd(name: str, help_text: str) -> argparse.ArgumentParser:
        p = sub.add_parser(name, help=help_text)
        p.add_argument("name", help="Nurse name (used to group credentials)")
        p.add_argument("number", help="License or certificate number")
        p.add_argument("state", help="State of licensure (e.g. IN)")
        p.add_argument("--expires", required=True, help="Expiration date YYYY-MM-DD")
        p.add_argument(
            "--ce-required", type=int, default=0, help="Required CE hours per renewal period"
        )
        p.add_argument(
            "--renews-every", type=int, default=None, help="Renewal period in years"
        )
        p.add_argument("--notes", default="", help="Free-text notes")
        p.set_defaults(func=cmd_add)
        return p

    add_credential_cmd("add-nurse", "Add a nursing license record")
    add_credential_cmd("add-cert", "Add a certification record")

    p_log = sub.add_parser("log-ce", help="Log continuing education hours")
    p_log.add_argument("name", help="Nurse name")
    p_log.add_argument("--hours", type=int, required=True, help="CE hours to log")
    p_log.set_defaults(func=cmd_log_ce)

    p_list = sub.add_parser("list", help="List all tracked credentials")
    p_list.set_defaults(func=cmd_list)

    p_remind = sub.add_parser("remind", help="Show upcoming and overdue deadlines")
    p_remind.add_argument(
        "--within", type=int, default=30, help="Warn about deadlines within N days (default 30)"
    )
    p_remind.set_defaults(func=cmd_remind)

    p_export = sub.add_parser("export", help="Export credentials to CSV")
    p_export.add_argument("path", help="Output CSV file path")
    p_export.set_defaults(func=cmd_export)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
