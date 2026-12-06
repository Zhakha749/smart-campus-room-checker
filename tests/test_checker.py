import copy
import json
from datetime import datetime
from pathlib import Path

import pytest

from smart_campus.checker import check_availability

DATA = json.loads((Path(__file__).resolve().parent.parent / "data" / "bookings.json").read_text())
NOW = datetime(2030, 1, 15, 8, 0)


def check(room, start, minutes, bookings=None):
    return check_availability(
        room, datetime.fromisoformat(start), minutes, NOW,
        DATA["bookings"] if bookings is None else bookings, DATA["blocked_rooms"],
    )


def test_ac1_past_start_rejected():
    r = check("A-101", "2030-01-15T07:00", 30)
    assert not r.available and "future" in r.message


def test_ac2_valid_duration_available():
    r = check("A-101", "2030-01-15T11:00", 60)
    assert r.available


def test_ac2_zero_duration_rejected():
    assert not check("A-101", "2030-01-15T16:00", 0).available


def test_ac3_overlap_unavailable():
    r = check("A-101", "2030-01-15T10:30", 60)
    assert not r.available and "BK-001" in r.message


def test_ac3_adjacent_intervals_allowed():
    # ends exactly when BK-002 starts, starts exactly when BK-001 ends
    assert check("A-101", "2030-01-15T11:00", 120).available
    assert check("A-101", "2030-01-15T14:30", 30).available


def test_ac4_blocked_room_unavailable():
    r = check("B-404", "2030-01-15T12:00", 30)
    assert not r.available and "blocked" in r.message


def test_ac5_bookings_unchanged():
    bookings = copy.deepcopy(DATA["bookings"])
    snapshot = copy.deepcopy(bookings)
    check("A-101", "2030-01-15T10:30", 60, bookings)
    check("A-101", "2030-01-15T16:00", 60, bookings)
    assert bookings == snapshot


# --- Regression tests for Issue #2 (duration boundary feedback) ---

def test_issue2_duration_120_is_accepted():
    r = check("A-101", "2030-01-15T15:00", 120)
    assert r.available


def test_issue2_duration_121_rejected_with_clear_message():
    bookings = copy.deepcopy(DATA["bookings"])
    snapshot = copy.deepcopy(bookings)
    r = check("A-101", "2030-01-15T15:00", 121, bookings)
    assert bookings == snapshot  # AC5: data untouched on rejection
    assert not r.available
    assert "121 minutes" in r.message
    assert "maximum booking length is 120 minutes" in r.message


def test_issue2_duration_0_still_rejected():
    r = check("A-101", "2030-01-15T15:00", 0)
    assert not r.available
    assert r.message == "Invalid duration."
