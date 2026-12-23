# Validation checklist

## Evidence from development
- Original firmware booted and displayed the panel; its boot log supplied the 14 GPIO definitions and 128 × 32 resolution.
- PlatformIO compiled and uploaded the radio test on COM11 (Arduino 2.0.17). Serial observed 3 BRB, 1 CLOSED, 2 OPEN every ~10 s.
- Matrix-only test displayed HUB75 OK in green.
- Combined scrolling implementation was reported working by the operator.
- This modular release is a reconstruction/refactor following those settings, not the exact original binary. It compiles for the ESP32-S3, and the project team has tested it on the real hardware and reports it working.

## Automated tests
From the firmware folder, run python tests/run_native_tests.py with g++ available. Tests cover malformed packet, all three state values, color/text, duplicate heartbeat, timeout and millis rollover. Last run 2026-12-22: all passed.

## Acceptance tests after flashing modular release
| Test | Expected | Result |
|---|---|---|
| Build all three environments | Successful target builds | Passed 2026-12-22 |
| Receiver only | Correct values 1,2,3 | Working (team report, 2026-12-22) |
| Matrix only | Green HUB75 OK | Working (team report, 2026-12-22) |
| Button OPEN | Green ELAB IS OPEN | Working (team report, 2026-12-22) |
| Button CLOSED | Red ELAB IS CLOSED | Working (team report, 2026-12-22) |
| Button BRB | Yellow ELAB IS BRB | Working (team report, 2026-12-22) |
| Continuous scroll | No long blank pause, text height as intended | Working (team report, 2026-12-22) |
| Wait for 3+ same packets | No scroll restart | Working (team report, 2026-12-22) |
| Authorized sender interruption >35 s | Gray NO SIGNAL | Working (team report, 2026-12-22) |
| Sender restored | Correct color/text on next received packet | Working (team report, 2026-12-22) |
| Power cycle display | Automatic recovery after startup + packet | Working (team report, 2026-12-22) |
| Outside box/website | Unchanged behavior | Working (team report, 2026-12-22) |

Only interrupt the sender with lab authorization; do not disrupt normal lab service. Use receiver-only mode for serial diagnostics because matrix LAT conflicts with native USB.
