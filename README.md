# Smart Campus Room Availability Checker

Small Python tool that answers "is room X free for this slot?" using **fictional** booking data
(`data/bookings.json`). Used for AI-Driven Software Engineering Practice #13 (team workflow:
Git, issues, branches, pull requests, code review).

## Acceptance criteria
| ID | Rule |
|----|------|
| AC1 | Start time is in the future |
| AC2 | Duration is > 0 and <= 120 minutes |
| AC3 | Overlapping bookings are unavailable (adjacent intervals are allowed) |
| AC4 | A blocked room is unavailable |
| AC5 | Result is clear; existing bookings remain unchanged |
| AC6 | Invalid inputs show understandable feedback |

## Setup
Requirements: Python 3.10+.
```bash
git clone <repo-url> && cd smart-campus-room-checker
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
```

## Run
```bash
python -m smart_campus.cli A-101 2030-01-15T11:00 60 --now 2030-01-15T08:00
```

## Test
```bash
python -m pytest -v
```

## Workflow rules
- Create an issue before changing code; work on a branch (`fix/...`, `test/...`).
- Never push directly to `main`; open a pull request and get a human approval.
- Only fictional data; no secrets in the repository (see `.gitignore`).
