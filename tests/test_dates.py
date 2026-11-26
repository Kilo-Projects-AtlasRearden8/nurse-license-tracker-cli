"""Tests for date math helpers in nurse_license_tracker.dates."""

import unittest

from nurse_license_tracker.dates import (
    add_days,
    ce_progress,
    days_until,
    due_within,
    is_overdue,
    parse_date,
    validate_date,
)


class ParseDateTests(unittest.TestCase):
    def test_parses_iso_date(self):
        self.assertEqual(parse_date("2027-10-31"), __import__("datetime").date(2027, 10, 31))

    def test_parse_date_round_trip(self):
        from nurse_license_tracker.dates import format_date

        self.assertEqual(format_date(parse_date("2028-03-15")), "2028-03-15")


class DaysUntilTests(unittest.TestCase):
    def test_future_date_is_positive(self):
        self.assertEqual(days_until(__import__("datetime").date(2027, 10, 31), __import__("datetime").date(2027, 10, 1)), 30)

    def test_past_date_is_negative(self):
        self.assertEqual(days_until(__import__("datetime").date(2027, 9, 1), __import__("datetime").date(2027, 10, 1)), -30)

    def test_same_date_is_zero(self):
        d = __import__("datetime").date(2027, 10, 31)
        self.assertEqual(days_until(d, d), 0)


class IsOverdueTests(unittest.TestCase):
    def test_future_not_overdue(self):
        self.assertFalse(is_overdue(__import__("datetime").date(2027, 10, 31), __import__("datetime").date(2027, 10, 1)))

    def test_past_overdue(self):
        self.assertTrue(is_overdue(__import__("datetime").date(2027, 9, 1), __import__("datetime").date(2027, 10, 1)))

    def test_same_date_not_overdue(self):
        d = __import__("datetime").date(2027, 10, 31)
        self.assertFalse(is_overdue(d, d))


class DueWithinTests(unittest.TestCase):
    def test_within_window(self):
        self.assertTrue(due_within(__import__("datetime").date(2027, 10, 20), 30, __import__("datetime").date(2027, 10, 1)))

    def test_outside_window(self):
        self.assertFalse(due_within(__import__("datetime").date(2027, 11, 5), 30, __import__("datetime").date(2027, 10, 1)))

    def test_overdue_not_within(self):
        self.assertFalse(due_within(__import__("datetime").date(2027, 9, 1), 30, __import__("datetime").date(2027, 10, 1)))

    def test_boundary_inclusive(self):
        self.assertTrue(due_within(__import__("datetime").date(2027, 10, 31), 30, __import__("datetime").date(2027, 10, 1)))


class AddDaysTests(unittest.TestCase):
    def test_shifts_forward(self):
        from datetime import date, timedelta

        self.assertEqual(add_days(date(2027, 10, 31), 7), date(2027, 11, 7))

    def test_shifts_backward(self):
        from datetime import date

        self.assertEqual(add_days(date(2027, 10, 31), -7), date(2027, 10, 24))


class CeProgressTests(unittest.TestCase):
    def test_partial_progress(self):
        percent, met = ce_progress(12, 24)
        self.assertEqual(percent, 50.0)
        self.assertFalse(met)

    def test_requirement_met(self):
        percent, met = ce_progress(24, 24)
        self.assertEqual(percent, 100.0)
        self.assertTrue(met)

    def test_over_cap_at_100(self):
        percent, met = ce_progress(30, 24)
        self.assertEqual(percent, 100.0)
        self.assertTrue(met)

    def test_zero_required_avoids_division_by_zero(self):
        percent, met = ce_progress(5, 0)
        self.assertEqual(percent, 0.0)
        self.assertFalse(met)


class ValidateDateTests(unittest.TestCase):
    def test_accepts_valid_iso_date(self):
        validate_date("2027-10-31")

    def test_rejects_wrong_format(self):
        with self.assertRaises(ValueError):
            validate_date("10-31-2027")

    def test_rejects_bad_month(self):
        with self.assertRaises(ValueError):
            validate_date("2027-13-01")

    def test_rejects_non_date(self):
        with self.assertRaises(ValueError):
            validate_date("not-a-date")


if __name__ == "__main__":
    unittest.main()
