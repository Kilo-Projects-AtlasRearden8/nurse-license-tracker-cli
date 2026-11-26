"""Tests for the local JSON store in nurse_license_tracker.store."""

import os
import tempfile
import unittest

from nurse_license_tracker.dates import parse_date
from nurse_license_tracker.store import Credential, Store


def _make_credential(name, expires="2027-10-31", ce_required=24, ce_completed=0):
    return Credential(
        name=name,
        kind="license",
        number="RN123456",
        state="IN",
        expires=expires,
        ce_required=ce_required,
        ce_completed=ce_completed,
    )


class StoreLoadSaveTests(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.mkdtemp()
        self.path = os.path.join(self.tmpdir, "data.json")

    def test_load_missing_file_returns_empty_store(self):
        store = Store.load(self.path)
        self.assertEqual(store.credentials, [])
        self.assertEqual(store.data_file, self.path)

    def test_save_and_load_round_trip(self):
        store = Store(data_file=self.path)
        store.add(_make_credential("Dylan Asdale"))
        store.add(_make_credential("Jane Doe", expires="2028-03-15"))

        loaded = Store.load(self.path)
        self.assertEqual(len(loaded.credentials), 2)
        names = [c.name for c in loaded.credentials]
        self.assertIn("Dylan Asdale", names)
        self.assertIn("Jane Doe", names)


class StoreFindByNameTests(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.mkdtemp()
        self.path = os.path.join(self.tmpdir, "data.json")
        self.store = Store(data_file=self.path)
        self.store.add(_make_credential("Dylan Asdale"))
        self.store.add(_make_credential("dylan asdale", expires="2028-01-01"))
        self.store.add(_make_credential("Jane Doe"))

    def test_find_by_name_case_insensitive(self):
        matches = self.store.find_by_name("DYLAN ASDALE")
        self.assertEqual(len(matches), 2)

    def test_find_by_name_no_match(self):
        matches = self.store.find_by_name("Nobody")
        self.assertEqual(matches, [])


class StoreUpcomingOverdueTests(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.mkdtemp()
        self.path = os.path.join(self.tmpdir, "data.json")
        self.store = Store(data_file=self.path)
        self.reference = parse_date("2026-11-26")
        self.store.add(_make_credential("Soon", expires="2026-12-01"))
        self.store.add(_make_credential("Later", expires="2026-12-15"))
        self.store.add(_make_credential("Past", expires="2026-11-01"))

    def test_upcoming_returns_sorted_soonest_first(self):
        upcoming = self.store.upcoming(60, self.reference)
        self.assertEqual([c.name for c in upcoming], ["Soon", "Later"])

    def test_overdue_returns_sorted_soonest_first(self):
        overdue = self.store.overdue(self.reference)
        self.assertEqual([c.name for c in overdue], ["Past"])

    def test_sorted_by_expiry_soonest_first(self):
        ordered = self.store.sorted_by_expiry()
        self.assertEqual([c.name for c in ordered], ["Past", "Soon", "Later"])


class StoreCredentialRoundTripTests(unittest.TestCase):
    def test_credential_to_dict_and_from_dict(self):
        c = _make_credential("Dylan Asdale", ce_required=24, ce_completed=12)
        d = c.to_dict()
        restored = Credential.from_dict(d)
        self.assertEqual(restored.name, c.name)
        self.assertEqual(restored.ce_completed, c.ce_completed)
        self.assertEqual(restored.expires, c.expires)


if __name__ == "__main__":
    unittest.main()
