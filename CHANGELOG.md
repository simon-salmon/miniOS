# Changelog

## v0.2.1-beta — 2026-12-22

- Centred five terminal headings and standardised the separators.
- Reduced the retry limit from six to three for each step of an account change.
- Simplified password validation while keeping the eight-character minimum.
- Fixed the username retry branch and prevented imports from starting the prompt.
- Updated the test suite for three attempts and independent confirmation counters.

## v0.2.0-beta — 2026-12-21

First packaged beta of miniOS. Run the simulator locally with Python 3 and explore all 12 commands through `os.help`.

### Added

- Temporary profile with username and password changes.
- Separate six-attempt limits for password checks, validation and confirmation.
- Local clock, date, terminal clearing and a personalised goodbye.
- Command reference, account settings and automated regression tests.

### Fixed

- Invalid replacements no longer consume confirmation attempts.
- A failed change preserves the current account and returns to the prompt.
- Blank commands are ignored and unknown commands include a help hint.

### Beta limitations

Profile changes are temporary. Demo passwords are visible during entry. Update checks are simulated. The program displays 0.2 BETA internally.
