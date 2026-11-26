"""Tests for CSV export in nurse_license_tracker.export."""

import csv
import os
import tempfile
from datetime import date
import unittest

from nurse_license_tracker.dates import parse_date
from nurse_license_tracker.export import credential_rows, export_csv
from nurse_license_tracker.store import Credential, Store


def _make_store():
    store = Store()
    store.add(
        Credential(
            name="Dylan Asdale",
            kind="license",
            number="RN123456",
            state="IN",
            expires="2027-10-31",
            ce_required=24,
            ce_completed=12,
            renews_every_years=2,
            notes="",
        )
    )
    store.add(
        Credential(
            name="Jane Doe",
            kind="certification",
            number="BLS-9988",
            state="IN",
            expires="2028-03-15",
            ce_required=0,
            ce_completed=0,
        )
    )
    return store


class CredentialRowsTests(unittest.TestCase):
    def test_rows_include_all_fields(self):
        store = _make_store()
        rows = credential_rows(store)
        self.assertEqual(len(rows), 2)
        expected_fields = [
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
        self.assertEqual(list(rows[0].keys()), expected_fields)

    def test_ce_percent_calculated(self):
        store = _make_store()
        rows = credential_rows(store)
        dylan = next(r for r in rows if r["name"] == "Dylan Asdale")
        self.assertEqual(dylan["ce_percent"], 50.0)
        jane = next(r for r in rows if r["name"] == "Jane Doe")
        self.assertEqual(jane["ce_percent"], 0.0)

    def test_days_until_expiry_is_int(self):
        store = _make_store()
        rows = credential_rows(store)
        dylan = next(r for r in rows if r["name"] == "Dylan Asdale")
        expected = (parse_date("2027-10-31") - date.today()).days
        self.assertEqual(dylan["days_until_expiry"], expected)
        self.assertIsInstance(dylan["days_until_expiry"], int)


class ExportCsvTests(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.mkdtemp()
        self.path = os.path.join(self.tmpdir, "credentials.csv")

    def test_export_writes_header_and_rows(self):
        store = _make_store()
        export_csv(store, self.path)
        with open(self.path, newline="", encoding="utf-8") as fh:
            reader = csv.DictReader(fh)
            rows = list(reader)
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["name"], "Dylan Asdale")
        self.assertEqual(rows[1]["name"], "Jane Doe")

    def test_export_creates_parent_directories(self):
        deep_path = os.path.join(self.tmpdir, "sub", "dir", "credentials.csv")
        store = _make_store()
        export_csv(store, deep_path)
        self.assertTrue(os.path.exists(deep_path))


if __name__ == "__main__":
    unittest.main()
