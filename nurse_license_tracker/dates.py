"""Date math helpers for the nurse license tracker CLI."""

from datetime import date, timedelta


def validate_date(value: str) -> None:
    """Raise ValueError if value is not a valid ISO-8601 date (YYYY-MM-DD)."""
    parts = value.split("-")
    if len(parts) != 3:
        raise ValueError(f"Invalid date '{value}': expected YYYY-MM-DD")
    try:
        date(int(parts[0]), int(parts[1]), int(parts[2]))
    except (ValueError, TypeError) as exc:
        raise ValueError(f"Invalid date '{value}': expected YYYY-MM-DD") from exc


def parse_date(value: str) -> date:
    """Parse an ISO-8601 date string (YYYY-MM-DD) into a date object."""
    validate_date(value)
    year, month, day = value.split("-")
    return date(int(year), int(month), int(day))


def format_date(d: date) -> str:
    """Format a date as YYYY-MM-DD."""
    return d.isoformat()


def days_until(target: date, reference: date | None = None) -> int:
    """Return the number of days from reference (default today) to target.

    Negative means the target is in the past (overdue).
    """
    if reference is None:
        reference = date.today()
    return (target - reference).days


def is_overdue(target: date, reference: date | None = None) -> bool:
    """Return True if target is strictly before reference (default today)."""
    return days_until(target, reference) < 0


def due_within(target: date, window_days: int, reference: date | None = None) -> bool:
    """Return True if target falls within window_days from reference (inclusive)."""
    delta = days_until(target, reference)
    return 0 <= delta <= window_days


def add_days(d: date, days: int) -> date:
    """Return a new date shifted by days."""
    return d + timedelta(days=days)


def ce_progress(hours_completed: int, hours_required: int) -> tuple[float, bool]:
    """Return (percent complete, requirement met) for CE hours.

    Returns (0.0, False) when hours_required is 0 to avoid division by zero.
    """
    if hours_required <= 0:
        return 0.0, False
    percent = min(100.0, (hours_completed / hours_required) * 100.0)
    return round(percent, 1), hours_completed >= hours_required
