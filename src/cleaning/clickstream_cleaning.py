import pandas as pd

from src.cleaning.common import (
    clean_column_names,
    trim_whitespace,
    replace_missing_values,
    remove_duplicates,
    convert_to_datetime
)


def clean_clickstream(df: pd.DataFrame):

    print("=" * 50)
    print("Cleaning Clickstream Dataset...")
    print("=" * 50)

    # Standardize column names
    df = clean_column_names(df)

    # Trim whitespace
    df = trim_whitespace(df)

    # Replace missing values
    df = replace_missing_values(df)

    # Remove duplicate events
    if "event_id" in df.columns:
        before = len(df)
        df = remove_duplicates(df, subset="event_id")
        after = len(df)

        print(f"Duplicate Events Removed : {before - after}")

    # Convert timestamp
    df = convert_to_datetime(
        df,
        ["timestamp"]
    )

    # Standardize event type
    if "event_type" in df.columns:
        df["event_type"] = (
            df["event_type"]
            .str.title()
        )

    # Convert to category
    if "event_type" in df.columns:
        df["event_type"] = df["event_type"].astype("category")

    print("\nClickstream Cleaning Summary")
    print("-" * 40)

    print(df.info())

    print("\nMissing Values")

    print(df.isnull().sum())

    return df