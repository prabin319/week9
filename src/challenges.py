"""Week 9 Homework: The Case of the Missing Festival Lanterns.

Read HOMEWORK_BRIEF.md for the full assignment instructions.

Run tests with:

    pytest -q

Do not solve this by only printing output.
The function must return a report dictionary.
"""

EXPECTED_LANTERNS = {
    "river-dragon",
    "blue-crane",
    "moon-rabbit",
    "gold-tiger",
    "white-lotus",
    "red-kite",
}

LANTERN_LOG = [
    ("river-dragon", "North Gate"),
    ("blue-crane", "River Walk"),
    ("moon-rabbit", "River Walk"),
    ("river-dragon", "North Gate"),
    ("gold-tiger", "Market Street"),
    ("silver-fox", "Market Street"),
    ("red-kite", "South Bridge"),
]

CORRECT_SECTIONS = {
    "river-dragon": "North Gate",
    "blue-crane": "River Walk",
    "moon-rabbit": "River Walk",
    "gold-tiger": "Market Street",
    "white-lotus": "Temple Road",
    "red-kite": "Temple Road",
}


def analyze_lanterns(
    expected_lanterns: set[str],
    lantern_log: list[tuple[str, str]],
    correct_sections: dict[str, str],
) -> dict[str, object]:
    """Analyze festival lantern records and return a report."""

    # STEP 1 — Set up empty collections to fill during the loop
    seen_lanterns = set()        # every lantern name we encounter
    seen_once = set()            # staging set to help detect duplicates
    duplicate_lanterns = set()   # lanterns that appear more than once
    count_by_section = {}        # { section_name: how_many_log_entries }
    wrong_section_lanterns = {}  # { lantern_name: {"actual": ..., "expected": ...} }

    # STEP 2 — Walk through every record in the log
    for lantern_name, actual_section in lantern_log:

        # STEP 3a — Record that we saw this lantern
        seen_lanterns.add(lantern_name)

        # STEP 3b — Duplicate detection
        if lantern_name in seen_once:
            # We've seen it before → it's a duplicate
            duplicate_lanterns.add(lantern_name)
        else:
            # First time seeing it → add to staging set
            seen_once.add(lantern_name)

        # STEP 3c — Count log entries per section
        count_by_section[actual_section] = count_by_section.get(actual_section, 0) + 1

        # STEP 3d — Check wrong sections (expected lanterns only)
        if lantern_name in expected_lanterns:
            expected_section = correct_sections.get(lantern_name)
            if expected_section and actual_section != expected_section:
                if lantern_name not in wrong_section_lanterns:  # keep first occurrence only
                    wrong_section_lanterns[lantern_name] = {
                        "actual": actual_section,
                        "expected": expected_section,
                    }

    # STEP 4 — Derive missing and unexpected using set operations
    missing_lanterns = expected_lanterns - seen_lanterns      # expected but never seen
    unexpected_lanterns = seen_lanterns - expected_lanterns   # seen but not expected

    # STEP 5 — Build and return the report dictionary
    return {
        "seen_lanterns": seen_lanterns,
        "missing_lanterns": missing_lanterns,
        "unexpected_lanterns": unexpected_lanterns,
        "duplicate_lanterns": duplicate_lanterns,
        "count_by_section": count_by_section,
        "wrong_section_lanterns": wrong_section_lanterns,
    }


if __name__ == "__main__":
    report = analyze_lanterns(EXPECTED_LANTERNS, LANTERN_LOG, CORRECT_SECTIONS)
    print(report)