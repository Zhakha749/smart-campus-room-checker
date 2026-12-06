## Improve feedback for durations above 120 minutes

Closes #1. Closes #2.

### Problem
A 121-minute request returned the vague `Invalid duration.` (Issue #1) and the 120/121 boundary had no regression test (Issue #2).

### Changes (2 files, +31 / −1)
| File | Change |
|------|--------|
| `smart_campus/checker.py` | Split duration check: `<= 0` keeps the old message; `> MAX_DURATION_MINUTES` returns a message with the requested value, the limit and the allowed range. Booking decision unchanged. |
| `tests/test_checker.py` | 3 regression tests: 0, 120, 121 minutes (+ bookings-unchanged assertion for 121). |

`data/bookings.json` and the overlap / blocked-room logic are **not** touched.

### Test evidence
- Baseline `main` (56fa1ed): 7 passed.
- New 121 test run against baseline `checker.py`: **fails** (`assert '121 minutes' in 'Invalid duration.'`) → test detects the old behaviour.
- Branch head (8868aa4): **10 passed**.
- Manual: 0 → rejected (old message), 120 → available, 121 → rejected with new message; overlap, adjacent, blocked room and past-start re-tested; `data/bookings.json` SHA-256 identical on main and branch.

### Before / after
Before: `[NOT AVAILABLE] Invalid duration.`
After:  `[NOT AVAILABLE] Invalid duration: 121 minutes requested. The maximum booking length is 120 minutes; please choose a duration from 1 to 120 minutes.`

### Risks
- Low: message text changed for >120 only; any client parsing the exact old string would differ (none known).
- 0 / negative durations still show the generic message — proposed as a follow-up issue, out of scope here.

### Review
Please review against Issue #1/#2 acceptance criteria. Author will not self-approve; merge only after human approval and green tests.
