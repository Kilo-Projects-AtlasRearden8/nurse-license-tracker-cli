"""CSV export for nurse credentials."""

from __future__ import annotations

import csv
import os
from typing import Any

from .dates import days_until, parse_date
from .store import Credential, Store


def credential_rows(store: Store) -> list[dict[str, Any]]:
    """Build export rows for every credential in the store."""
    rows: list[dict[str, Any]] = []
    for c in store.credentials:
        expires = parse_date(c.expires)
        rows.append(
            {
                "name": c.name,
                "kind": c.kind,
                "number": c.number,
                "state": c.state,
                "expires": c.expires,
                "days_until_expiry": days_until(expires),
                "ce_required": c.ce_required,
                "ce_completed": c.ce_completed,
                "ce_percent": round((c.ce_completed / c.ce_required * 100), 1)
                if c.ce_required > 0
                else 0.0,
                "renews_every_years": c.renews_every_years or "",
                "notes": c.notes,
            }
        )
    return rows


def export_csv(store: Store, path: str) -> None:
    """Write all credentials to a CSV file at path."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    fieldnames = [
        "name",
        "kind",
        "number",
        "state",
        "expires",
        "days_until_expiry",
        "ce_required",
        "ce_completed",
        "ce_percent",
        "renews_every_years",
        "notes",
    ]
    with open(path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        for row in credential_rows(store):
            writer.writerow(row)
