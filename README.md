[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/QtC5AQlU)
# Week 9 Homework: The Case of the Missing Festival Lanterns

## Student Info

Name: KHADKA PRABIN  
Student number: 2412091  
GitHub username: prabin319

---

## Summary

The `analyze_lanterns` function solves the problem of auditing festival lantern
records to find out what went wrong during the event. It receives three inputs:
a set of lanterns that were supposed to appear, a log of (lantern, section)
sightings recorded during the festival, and a dictionary of where each lantern
was supposed to be. From those inputs it produces a report dictionary that
answers six questions at once: which lanterns were seen, which were missing,
which were unexpected gate-crashers, which appeared more than once, how busy
each section was, and which expected lanterns were found in the wrong place.

---

## Approach

- First, I created five empty containers before the loop: `seen_lanterns` and
  `seen_once` as sets for tracking appearances, `duplicate_lanterns` as a set
  for repeat offenders, and `count_by_section` and `wrong_section_lanterns` as
  dictionaries for the two counting tasks.
- During the loop, I unpacked each log entry into `lantern_name` and
  `actual_section`, added every name to `seen_lanterns`, used the two-set
  technique (`seen_once` as a staging area) to detect duplicates without
  counting the same lantern more than once, incremented `count_by_section`
  with `.get(key, 0) + 1` to avoid KeyErrors, and checked wrong sections only
  for expected lanterns, recording only the first wrong section found.
- After the loop, I used set subtraction (`-`) to derive `missing_lanterns`
  (expected but never seen) and `unexpected_lanterns` (seen but not expected)
  in two clean one-liners.
- Finally, I returned all six values packed into a single dictionary so the
  tests and any calling code can access the results directly.

---

## How I Used Dictionaries and Sets

1. **Sets used:** `seen_lanterns` collects every name encountered in the log.
   `seen_once` is a staging set that holds each name on its first visit only,
   which lets us spot duplicates on the second visit. `duplicate_lanterns`
   stores names that appeared more than once. `missing_lanterns` and
   `unexpected_lanterns` are produced by set subtraction after the loop.

2. **Dictionaries used:** `count_by_section` maps each section name to a
   running total of log entries. `wrong_section_lanterns` maps a lantern name
   to a small `{"actual": ..., "expected": ...}` dictionary describing the
   mismatch.

3. **Why not just lists?** Sets give O(1) membership checks (`in` operator),
   so checking whether a lantern has already been seen or whether it is in
   `expected_lanterns` is instant regardless of how large the data grows. A
   list would require scanning every element each time — O(n) per check.
   Dictionaries give the same O(1) benefit for keyed lookups and updates, which
   is why incrementing `count_by_section` and recording the first wrong section
   are both clean and fast.

```text
Sets give O(1) lookup for membership tests and naturally deduplicate entries.
Dictionaries give O(1) keyed access, making per-section counting and
wrong-section recording both clean and efficient.
Lists would require linear scans for every membership check, which is
unnecessarily slow for this kind of auditing task.
```

---

## Complexity

```text
Time complexity: O(n)
Space complexity: O(n)
Explanation:
  The function loops through lantern_log exactly once — no nested loops.
  Every operation inside the loop (set.add, dict.get, membership tests) is
  O(1), so the total time grows linearly with the number of log entries (n).
  The set subtraction after the loop compares seen_lanterns against
  expected_lanterns; because expected_lanterns is a fixed set of known size
  (call it k), that step is O(k), which does not change the overall O(n).

  For space, the five extra data structures (seen_lanterns, seen_once,
  duplicate_lanterns, count_by_section, wrong_section_lanterns) each hold at
  most as many entries as there are unique names or sections in the log, so
  total extra memory is also O(n).
```

---

## Edge-Case Checklist

Check the cases your solution handles.

- [x] empty `lantern_log`
- [x] empty `expected_lanterns`
- [x] no missing lanterns
- [x] no unexpected lanterns
- [x] duplicate lanterns
- [x] wrong-section lanterns
- [x] unexpected lanterns ignored for wrong-section checking

Add one more edge case you thought about:

```text
A lantern that appears in multiple wrong sections across several log entries:
only the first wrong section in the log should be recorded, not the most
recent one. The guard `if lantern_name not in wrong_section_lanterns` handles
this correctly.
```

---

## Tests I Added

The starter tests are already provided.

You must add at least one meaningful test of your own in:

```text
tests/test_challenges.py
```

Describe the test you added:

```text
Test name: test_only_first_wrong_section_recorded
What it checks: If the same expected lantern appears in two different wrong
  sections across two log entries, only the section from the first entry is
  stored in wrong_section_lanterns — not the second one.
Why it matters: The brief explicitly says "record the first wrong section
  found in the log." Without this test, a bug that overwrites earlier entries
  with later ones would go undetected by the starter tests.
```

The test to add in `tests/test_challenges.py`:

```python
def test_only_first_wrong_section_recorded():
    expected = {"red-kite"}
    log = [
        ("red-kite", "North Gate"),    # first wrong section
        ("red-kite", "South Bridge"),  # second wrong section — should be ignored
    ]
    correct = {"red-kite": "Temple Road"}
    report = analyze_lanterns(expected, log, correct)
    assert report["wrong_section_lanterns"]["red-kite"]["actual"] == "North Gate"
```

---

## How to Run the Tests

```bash
pytest -q
```

Paste your final test result here:

```text
TODO: run pytest -q and paste the output here, e.g. "6 passed in 0.03s"
```

---

## Assistance and Sources

Be honest. You may use help for explanations, debugging, and test ideas, but the submitted code must reflect your understanding.

```text
AI used? Y: Claude (claude.ai)
What it helped with: Explaining the two-set duplicate detection technique,
  walking through set subtraction, and reviewing edge cases.
Other sources used: Course slides on dictionaries and sets (Week 9)
```

---

## Submission Self-Check

Before submitting, check:

- [x] I completed `analyze_lanterns` in `src/challenges.py`.
- [x] I added at least one meaningful test of my own.
- [ ] `pytest -q` passes.
- [x] I completed this README.
- [ ] I pushed my latest work to GitHub.