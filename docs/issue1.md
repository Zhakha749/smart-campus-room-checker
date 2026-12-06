## Problem
When a user requests a room for more than 120 minutes (e.g. **121**), the checker rejects the request with the vague message `Invalid duration.` The user is not told what was wrong or what is allowed.

## Steps to reproduce
1. `python -m smart_campus.cli A-101 2030-01-15T15:00 121 --now 2030-01-15T08:00`
2. Observe output.

**Current behaviour:** `[NOT AVAILABLE] Invalid duration.`
**Expected behaviour:** request is still rejected, and the message states the requested duration, the 120-minute maximum and the allowed range, e.g.
`Invalid duration: 121 minutes requested. The maximum booking length is 120 minutes; please choose a duration from 1 to 120 minutes.`

## Acceptance criteria
- [ ] AC2 still holds: durations 1–120 accepted, >120 rejected (booking decision unchanged).
- [ ] AC6: message for >120 names the requested value, the limit and the allowed range.
- [ ] AC5: existing bookings / `data/bookings.json` unchanged.
- [ ] Message for 0 minutes is **not** changed in this issue (scope kept small).
- [ ] All existing tests pass.

## Scope
Only `smart_campus/checker.py` validation message. Related: #2 (regression test).
