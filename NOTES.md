# What I checked, and what the agent got wrong

> DRAFT written from what actually happened in this project. Rewrite it in your own words before you show it to anyone.

## What the agent got wrong
- Its pitch promised a "money shot": a car at 45% wear that the Radar ranks third. The data does not show that. The top 15 cars by risk were all already flagged by the 80% rule. At the same number of alerts (32 cars) the Radar catches 19 of the 26 breakdowns and the rule catches 17. That is a real but modest gain, and PITCH.md now says so.
- It first planned to weight daily km and load factor as two separate signals. Checking the data showed they move together (correlation 0.88), so counting both would have double-counted one idea. They are now one "usage" signal.
- It started installing a package for testing without asking first. It was stopped, and the test setup was pointed at the pandas that was already on the machine instead.

## What I checked before I accepted its work
- The 15000 km interval and the 80% threshold: `git diff` shows `settings.cfg` and `verify.py` unchanged, and `verify.py` checks both values from the code and from the config file.
- The wear bug: a car at 14,900 of 15,000 km now reads 99.33%, and the tests pin the 80% boundary exactly (12,000 km flagged, 11,999 km not).
- The Radar page uses the real `needs_service` and `wear_percent` from `km_wachter.py`, not a copy of the rule.
- I ran `pytest` (12 tests) and `python verify.py` after every step.

## What the data actually said
- Total mileage and age do NOT predict breakdowns: broken-down cars average 53,448 km and 5.9 years, healthy cars 53,302 km and 5.9 years.
- What does: km since the last service (biggest effect), then how hard the car is used (daily km and load factor).
- The history has only 120 cars and four rows where km since service is larger than the odometer, which looks like a data-entry problem. The scores are a ranking aid, not a promise.
