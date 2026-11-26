"""Local-first JSON storage for nurse credentials."""

from __future__ import annotations

import json
import os
from datetime import date
from dataclasses import asdict, dataclass, field
from typing import Any


DEFAULT_DATA_DIR = os.path.join(os.path.expanduser("~"), ".nurse_license_tracker")
DEFAULT_DATA_FILE = os.path.join(DEFAULT_DATA_DIR, "data.json")


@dataclass
class Credential:
    """A single license or certification record."""

    name: str
    kind: str  # "license" or "certification"
    number: str
    state: str
    expires: str  # YYYY-MM-DD
    ce_required: int = 0
    ce_completed: int = 0
    renews_every_years: int | None = None
    notes: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Credential":
        return cls(**data)


@dataclass
class Store:
    credentials: list[Credential] = field(default_factory=list)
    data_file: str = DEFAULT_DATA_FILE

    def save(self) -> None:
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        payload = {
            "version": 1,
            "credentials": [c.to_dict() for c in self.credentials],
        }
        with open(self.data_file, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, indent=2)

    @classmethod
    def load(cls, data_file: str = DEFAULT_DATA_FILE) -> "Store":
        if not os.path.exists(data_file):
            return cls(data_file=data_file)
        with open(data_file, "r", encoding="utf-8") as fh:
            payload = json.load(fh)
        credentials = [Credential.from_dict(c) for c in payload.get("credentials", [])]
        return cls(credentials=credentials, data_file=data_file)

    def add(self, credential: Credential) -> None:
        self.credentials.append(credential)
        self.save()

    def find_by_name(self, name: str) -> list[Credential]:
        return [c for c in self.credentials if c.name.lower() == name.lower()]

    def upcoming(self, window_days: int, reference: date | None = None) -> list[Credential]:
        from .dates import due_within, parse_date

        if reference is None:
            reference = date.today()
        result = []
        for c in self.credentials:
            if due_within(parse_date(c.expires), window_days, reference):
                result.append(c)
        return sorted(result, key=lambda c: parse_date(c.expires))

    def overdue(self, reference: date | None = None) -> list[Credential]:
        from .dates import is_overdue, parse_date

        if reference is None:
            reference = date.today()
        return sorted(
            [c for c in self.credentials if is_overdue(parse_date(c.expires), reference)],
            key=lambda c: parse_date(c.expires),
        )

    def sorted_by_expiry(self) -> list[Credential]:
        """Return all credentials sorted by expiry date, soonest first."""
        from .dates import parse_date

        return sorted(self.credentials, key=lambda c: parse_date(c.expires))
