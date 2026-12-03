"""Command-line entry point: python -m smart_campus.cli ROOM START DURATION [--now ISO]."""
import argparse
import json
from datetime import datetime
from pathlib import Path

from .checker import check_availability

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "bookings.json"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Smart Campus Room Availability Checker")
    parser.add_argument("room_id")
    parser.add_argument("start", help="ISO datetime, e.g. 2030-01-15T10:00")
    parser.add_argument("duration", type=int, help="minutes")
    parser.add_argument("--now", default=None, help="override current time (ISO)")
    args = parser.parse_args(argv)

    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    now = datetime.fromisoformat(args.now) if args.now else datetime.now()
    result = check_availability(
        args.room_id,
        datetime.fromisoformat(args.start),
        args.duration,
        now,
        data["bookings"],
        data["blocked_rooms"],
    )
    status = "AVAILABLE" if result.available else "NOT AVAILABLE"
    print(f"[{status}] {result.message}")
    return 0 if result.available else 1


if __name__ == "__main__":
    raise SystemExit(main())
