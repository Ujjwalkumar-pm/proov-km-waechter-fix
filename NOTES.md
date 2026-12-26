# What was checked, and what the agent got wrong

Written by Claude, the AI coding agent that made the changes in this repository.

## What the agent got wrong

- **The risk score looked better than it was.** The first version of `analyze.py` only compared the
  score with the 80% rule on the same number of cars. That comparison is nearly a tie: 18 breakdowns
  found against 17. The useful question is what the score finds among the cars the rule stays silent
  about, so that check was added. Of those 88 cars 9 broke down, and 5 of the 9 are in the top 20.
- **A rule value was copied instead of reused.** The first version had 12000 km typed in by hand. If
  someone changed the interval or the threshold, the analysis would have been wrong without any error.
  It is now calculated from the two constants in `km_wachter.py`.

## What was checked before accepting the work

- `pytest` failed 3 of 3 tests at the start. All 15 tests pass now.
- The wear bug: 14,900 of 15,000 km now gives 99.3% instead of 0%.
- The 80% rule: a car at 11,999 km is not flagged and a car at 12,000 km is. A test also checks that
  15000 and 80 are still the same in the code and in `settings.cfg`. `settings.cfg` was not edited.
- A car with no reading is not flagged and no longer crashes the report. It is left out of the average
  and shown on its own line, because skipping it without a word would be another silent bug.
- Quiet bugs in the helper files that no test caught: kilometres were multiplied by 1.609 to get miles
  instead of divided, a setting containing "=" was cut off, and a misspelled setting was ignored
  without a warning.
- Before deleting the unused helpers, a search of the repository confirmed that nothing calls them.

## What the data actually said

Kilometres since the last service separate the two groups best (11,678 against 7,261 km on average),
then daily kilometres (160 against 131) and load (0.60 against 0.51). Total mileage and age look like
the obvious answers, but they are almost identical in both groups, so the score does not use them.

The score was built and checked on the same 120 cars. It is good for ranking which car to look at
first, but it needs new data before anyone relies on it.
