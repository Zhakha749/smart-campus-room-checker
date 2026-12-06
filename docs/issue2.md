## Problem
There is no test pinning the upper duration boundary, so the >120 feedback from #1 could regress silently.

## Current behaviour
Test suite has 7 tests; none checks 120 vs 121 minutes or the >120 message.

## Expected behaviour
Regression tests cover the boundary: 0 (rejected, message unchanged), 120 (accepted), 121 (rejected with the new message from #1, bookings unchanged).

## Acceptance criteria
- [ ] Test: 120 minutes → available.
- [ ] Test: 121 minutes → not available, message contains "121 minutes" and the 120-minute limit.
- [ ] Test: 121-minute request leaves bookings unchanged (AC5).
- [ ] Test: 0 minutes → still rejected with `Invalid duration.`
- [ ] The new 121 test **fails on the baseline** and passes after #1.

## Scope
Only `tests/test_checker.py`. Depends on #1.
