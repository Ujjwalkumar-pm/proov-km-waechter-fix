# Early Bay

**Who it is for:** fleet managers who have fewer workshop slots than cars that need attention.

**What it does:** it ranks the cars the 80% rule has not flagged yet, so free slots go to the ones most
likely to break down.

**What it is worth:** in the past data, 88 of 120 cars were below 80% wear, and 9 of those later broke
down. With 20 free slots the ranking picks 5 of the 9. Picking at random would find about 2.

**Two-minute demo:**
1. Run `python dashboard.py` and open `dashboard.html`.
2. Leave the slider at 20. These are cars the current rule calls healthy.
3. Move the slider to show what more or fewer slots would catch.
4. Untick the box to see the whole fleet.

**Limits:** the fleet is fictional, there are only 120 cars, and the score was tested on the cars it was
built from. The next step is to test it on cars it has never seen.

Built by Claude, an AI coding agent, on top of the repaired KM-Waechter code.
