"""Starter tests for Week 9 Homework.

Run with:

    pytest -q
"""

from src.challenges import analyze_lanterns


def test_analyze_lanterns_full_starter_data():
    expected_lanterns = {
        "river-dragon",
        "blue-crane",
        "moon-rabbit",
        "gold-tiger",
        "white-lotus",
        "red-kite",
    }

    lantern_log = [
        ("river-dragon", "North Gate"),
        ("blue-crane", "River Walk"),
        ("moon-rabbit", "River Walk"),
        ("river-dragon", "North Gate"),
        ("gold-tiger", "Market Street"),
        ("silver-fox", "Market Street"),
        ("red-kite", "South Bridge"),
    ]

    correct_sections = {
        "river-dragon": "North Gate",
        "blue-crane": "River Walk",
        "moon-rabbit": "River Walk",
        "gold-tiger": "Market Street",
        "white-lotus": "Temple Road",
        "red-kite": "Temple Road",
    }

    result = analyze_lanterns(expected_lanterns, lantern_log, correct_sections)

    assert result["seen_lanterns"] == {
        "river-dragon",
        "blue-crane",
        "moon-rabbit",
        "gold-tiger",
        "silver-fox",
        "red-kite",
    }
    assert result["missing_lanterns"] == {"white-lotus"}
    assert result["unexpected_lanterns"] == {"silver-fox"}
    assert result["duplicate_lanterns"] == {"river-dragon"}
    assert result["count_by_section"] == {
        "North Gate": 2,
        "River Walk": 2,
        "Market Street": 2,
        "South Bridge": 1,
    }
    assert result["wrong_section_lanterns"] == {
        "red-kite": {
            "expected": "Temple Road",
            "actual": "South Bridge",
        }
    }


def test_analyze_lanterns_empty_input():
    result = analyze_lanterns(set(), [], {})

    assert result["seen_lanterns"] == set()
    assert result["missing_lanterns"] == set()
    assert result["unexpected_lanterns"] == set()
    assert result["duplicate_lanterns"] == set()
    assert result["count_by_section"] == {}
    assert result["wrong_section_lanterns"] == {}


def test_analyze_lanterns_detects_duplicate_lanterns():
    expected_lanterns = {"moon-rabbit"}
    lantern_log = [
        ("moon-rabbit", "River Walk"),
        ("moon-rabbit", "River Walk"),
    ]
    correct_sections = {"moon-rabbit": "River Walk"}

    result = analyze_lanterns(expected_lanterns, lantern_log, correct_sections)

    assert result["duplicate_lanterns"] == {"moon-rabbit"}


def test_analyze_lanterns_detects_wrong_section():
    expected_lanterns = {"red-kite"}
    lantern_log = [
        ("red-kite", "South Bridge"),
    ]
    correct_sections = {"red-kite": "Temple Road"}

    result = analyze_lanterns(expected_lanterns, lantern_log, correct_sections)

    assert result["wrong_section_lanterns"] == {
        "red-kite": {
            "expected": "Temple Road",
            "actual": "South Bridge",
        }
    }


def test_analyze_lanterns_ignores_unexpected_lantern_for_wrong_section():
    expected_lanterns = {"red-kite"}
    lantern_log = [
        ("silver-fox", "Market Street"),
    ]
    correct_sections = {"red-kite": "Temple Road"}

    result = analyze_lanterns(expected_lanterns, lantern_log, correct_sections)

    assert result["unexpected_lanterns"] == {"silver-fox"}
    assert result["wrong_section_lanterns"] == {}


def test_analyze_lanterns_all_present_correct_sections():
    """All expected lanterns appear exactly once in the correct section."""
    expected_lanterns = {"moon-rabbit", "gold-tiger"}
    lantern_log = [
        ("moon-rabbit", "River Walk"),
        ("gold-tiger", "Market Street"),
    ]
    correct_sections = {
        "moon-rabbit": "River Walk",
        "gold-tiger": "Market Street",
    }

    result = analyze_lanterns(expected_lanterns, lantern_log, correct_sections)

    assert result["missing_lanterns"] == set()
    assert result["unexpected_lanterns"] == set()
    assert result["duplicate_lanterns"] == set()
    assert result["wrong_section_lanterns"] == {}


def test_analyze_lanterns_empty_log_nonempty_expected():
    """When the log is empty, all expected lanterns are reported missing."""
    expected_lanterns = {"river-dragon", "white-lotus"}
    lantern_log = []
    correct_sections = {
        "river-dragon": "North Gate",
        "white-lotus": "Temple Road",
    }

    result = analyze_lanterns(expected_lanterns, lantern_log, correct_sections)

    assert result["seen_lanterns"] == set()
    assert result["missing_lanterns"] == {"river-dragon", "white-lotus"}
    assert result["unexpected_lanterns"] == set()
    assert result["duplicate_lanterns"] == set()
    assert result["count_by_section"] == {}


def test_analyze_lanterns_triple_appearance_counts_as_duplicate():
    """A lantern seen three times is still just one duplicate, not two."""
    expected_lanterns = {"blue-crane"}
    lantern_log = [
        ("blue-crane", "River Walk"),
        ("blue-crane", "River Walk"),
        ("blue-crane", "River Walk"),
    ]
    correct_sections = {"blue-crane": "River Walk"}

    result = analyze_lanterns(expected_lanterns, lantern_log, correct_sections)

    assert result["duplicate_lanterns"] == {"blue-crane"}
    assert result["count_by_section"] == {"River Walk": 3}


def test_analyze_lanterns_wrong_section_first_occurrence_recorded():
    """When a lantern appears in the wrong section first, then the right one,
    only the first (wrong) sighting is stored."""
    expected_lanterns = {"red-kite"}
    lantern_log = [
        ("red-kite", "South Bridge"),   # wrong — recorded
        ("red-kite", "Temple Road"),    # correct — ignored (duplicate path)
    ]
    correct_sections = {"red-kite": "Temple Road"}

    result = analyze_lanterns(expected_lanterns, lantern_log, correct_sections)

    assert result["duplicate_lanterns"] == {"red-kite"}
    assert result["wrong_section_lanterns"] == {
        "red-kite": {"expected": "Temple Road", "actual": "South Bridge"}
    }