"""Core availability logic for the Smart Campus Room Availability Checker.

Acceptance criteria covered:
  AC1 start time is in the future
  AC2 duration is > 0 and <= 120 minutes
  AC3 overlapping bookings are unavailable
  AC4 blocked room is unavailable
  AC5 result is clear; bookings remain unchanged
  AC6 invalid inputs show understandable feedback
"""
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Iterable, Mapping, Sequence

MAX_DURATION_MINUTES = 120


@dataclass(frozen=True)
class Result:
    available: bool
    message: str


def _overlaps(start_a, end_a, start_b, end_b):
    # Half-open intervals [start, end): adjacent bookings do not overlap.
    return start_a < end_b and start_b < end_a


def check_availability(
    room_id: str,
    start: datetime,
    duration_minutes: int,
    now: datetime,
    bookings: Sequence[Mapping],
    blocked_rooms: Iterable[str] = (),
) -> Result:
    """Return whether room_id is free for the requested slot.

    The function is read-only: it never modifies ``bookings``.
    """
    if start <= now:
        return Result(False, "Start time must be in the future.")
    if duration_minutes <= 0:
        return Result(False, "Invalid duration.")
    if duration_minutes > MAX_DURATION_MINUTES:
        return Result(
            False,
            f"Invalid duration: {duration_minutes} minutes requested. "
            f"The maximum booking length is {MAX_DURATION_MINUTES} minutes; "
            f"please choose a duration from 1 to {MAX_DURATION_MINUTES} minutes.",
        )
    if room_id in set(blocked_rooms):
        return Result(False, f"Room {room_id} is blocked and cannot be booked.")

    end = start + timedelta(minutes=duration_minutes)
    for booking in bookings:
        if booking["room_id"] != room_id:
            continue
        b_start = datetime.fromisoformat(booking["start"])
        b_end = datetime.fromisoformat(booking["end"])
        if _overlaps(start, end, b_start, b_end):
            return Result(
                False,
                f"Room {room_id} is unavailable: overlaps booking {booking['id']} "
                f"({b_start:%H:%M}-{b_end:%H:%M}).",
            )
    return Result(True, f"Room {room_id} is available from {start:%H:%M} to {end:%H:%M}.")
