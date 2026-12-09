"""Small synthetic test fixtures for source-independent checks (not project data)."""
import pandas as pd

from data_cleaning import normalize_title, clean_twitch


def test_normalize_title():
    """Verify title cleaning normalizes case/punctuation; returns None."""
    assert normalize_title("  Super-Mario!!  ") == "super mario"


def test_twitch_cleaning():
    """Verify invalid month and missing values are removed; returns None."""
    sample = pd.DataFrame({
        "Game": ["A", "B", "C"], "Year": [2020, 2020, 2020],
        "Month": [1, 15, 2], "Hours_watched": [100, 200, -3],
        "Peak_viewers": [10, 20, 30], "Avg_viewers": [5, 7, 8]
    })
    cleaned = clean_twitch(sample)
    assert len(cleaned) == 1
    assert cleaned.iloc[0]["title_key"] == "a"
