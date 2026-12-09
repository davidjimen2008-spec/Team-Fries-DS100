"""Dataset loading and cleaning functions for the three Team Fries sources.

Each function prints DataFrame head()/info() before and after cleaning as
required by the DS100 rubric. Column names are checked before use.
"""
from pathlib import Path
import re

import pandas as pd


def load_csv(path: str | Path) -> pd.DataFrame:
    """Load a CSV from path and return its raw pandas DataFrame.

    Args:
        path: Location of the saved CSV data file.
    Returns:
        The raw, unmodified DataFrame.
    Raises:
        FileNotFoundError: If the file has not been downloaded.
    """
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"Missing dataset: {path}. Download it and place it in data/.")
    df = pd.read_csv(path)
    print(f"\nRAW {path.name} — rows={len(df)}")
    print(df.head())
    df.info()
    if len(df) < 100:
        raise ValueError(f"{path.name} needs at least 100 rows; got {len(df)}")
    return df


def _inspect_cleaned(df: pd.DataFrame, label: str) -> pd.DataFrame:
    """Print cleaned DataFrame preview/schema and return it.

    Args:
        df: Cleaned DataFrame.
        label: Dataset name displayed in console.
    Returns:
        The unchanged cleaned DataFrame.
    """
    print(f"\nCLEANED {label} — rows={len(df)}")
    print(df.head())
    df.info()
    return df


def _require_columns(df: pd.DataFrame, required: list[str], label: str) -> None:
    """Validate expected columns and raise a useful error.

    Args:
        df: Dataset to validate.
        required: Required column names.
        label: Dataset name.
    Returns:
        None; raises ValueError if columns are missing.
    """
    missing = sorted(set(required) - set(df.columns))
    if missing:
        raise ValueError(f"{label}: missing columns {missing}. Found: {list(df.columns)}")


def normalize_title(value: object) -> str:
    """Normalize a game title for approximate cross-dataset matching.

    Args:
        value: Title or null value.
    Returns:
        Lowercase string with punctuation removed and spaces collapsed.
    """
    if pd.isna(value):
        return ""
    return " ".join(re.findall(r"[a-z0-9]+", str(value).casefold()))


def clean_sales(df: pd.DataFrame) -> pd.DataFrame:
    """Clean video-game sales records and add a standardized title key.

    Args:
        df: Raw Video Game Sales DataFrame.
    Returns:
        DataFrame of valid rows with numeric Year and Global_Sales.
    """
    needed = ["Name", "Platform", "Year", "Genre", "Publisher", "Global_Sales"]
    _require_columns(df, needed, "Sales")
    clean = df[needed].copy()
    clean["Year"] = pd.to_numeric(clean["Year"], errors="coerce")
    clean["Global_Sales"] = pd.to_numeric(clean["Global_Sales"], errors="coerce")
    clean["title_key"] = clean["Name"].map(normalize_title)
    clean = clean.dropna(subset=["Year", "Genre", "Global_Sales"])
    clean = clean[(clean["title_key"] != "") & (clean["Global_Sales"] >= 0)]
    clean["Year"] = clean["Year"].astype(int)
    return _inspect_cleaned(clean, "Sales")


def clean_steam(df: pd.DataFrame) -> pd.DataFrame:
    """Clean Steam metadata and calculate percent positive reviews.

    Args:
        df: Raw Steam Store Games DataFrame.
    Returns:
        DataFrame of games with valid prices and rating percentages where rated.
    """
    needed = ["name", "release_date", "genres", "price", "positive_ratings",
              "negative_ratings", "average_playtime"]
    _require_columns(df, needed, "Steam")
    clean = df[needed].copy()
    clean["title_key"] = clean["name"].map(normalize_title)
    clean["release_date"] = pd.to_datetime(clean["release_date"], errors="coerce")
    for col in ["price", "positive_ratings", "negative_ratings", "average_playtime"]:
        clean[col] = pd.to_numeric(clean[col], errors="coerce")
    clean = clean.dropna(subset=["price", "positive_ratings", "negative_ratings"])
    clean = clean[(clean["title_key"] != "") & (clean["price"] >= 0) &
                  (clean["positive_ratings"] >= 0) & (clean["negative_ratings"] >= 0)]
    total = clean["positive_ratings"] + clean["negative_ratings"]
    clean["review_count"] = total
    clean["positive_pct"] = (100 * clean["positive_ratings"] / total.where(total > 0))
    return _inspect_cleaned(clean, "Steam")


def clean_twitch(df: pd.DataFrame) -> pd.DataFrame:
    """Clean Twitch game/month viewership data.

    Args:
        df: Raw Twitch Top Games DataFrame with planned schema.
    Returns:
        DataFrame with numeric metrics and normalized game titles.
    """
    needed = ["Game", "Year", "Month", "Hours_watched", "Peak_viewers", "Avg_viewers"]
    _require_columns(df, needed, "Twitch")
    clean = df[needed].copy()
    clean["title_key"] = clean["Game"].map(normalize_title)
    for col in ["Year", "Month", "Hours_watched", "Peak_viewers", "Avg_viewers"]:
        clean[col] = pd.to_numeric(clean[col], errors="coerce")
    clean = clean.dropna(subset=["Year", "Month", "Hours_watched"])
    clean = clean[(clean["title_key"] != "") & clean["Month"].between(1, 12) &
                  (clean["Hours_watched"] >= 0)]
    clean[["Year", "Month"]] = clean[["Year", "Month"]].astype(int)
    return _inspect_cleaned(clean, "Twitch")
