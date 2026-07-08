import pandas as pd

from src.cleaning.common import (
    clean_column_names,
    trim_whitespace,
    replace_missing_values,
    remove_duplicates,
    convert_to_datetime
)


def clean_support(df: pd.DataFrame):

    print("=" * 50)
    print("Cleaning Support Dataset...")
    print("=" * 50)

    # Standardize column names
    df = clean_column_names(df)

    # Trim whitespace
    df = trim_whitespace(df)

    # Replace missing values
    df = replace_missing_values(df)

    # Remove duplicate ticket IDs
    if "ticket_id" in df.columns:
        before = len(df)
        df = remove_duplicates(df, subset="ticket_id")
        after = len(df)

        print(f"Duplicate Tickets Removed : {before - after}")

    # Convert dates
    df = convert_to_datetime(
        df,
        [
            "ticket_created",
            "ticket_resolved"
        ]
    )

    # Standardize issue type
    if "issue_type" in df.columns:
        df["issue_type"] = (
            df["issue_type"]
            .str.title()
        )

    # Standardize sentiment
    if "sentiment" in df.columns:
        df["sentiment"] = (
            df["sentiment"]
            .str.title()
        )

    # Standardize support agent names
    if "support_agent" in df.columns:
        df["support_agent"] = (
            df["support_agent"]
            .str.title()
        )

    # Convert to category
    categorical_columns = [
        "issue_type",
        "sentiment"
    ]

    for col in categorical_columns:
        if col in df.columns:
            df[col] = df[col].astype("category")

    print("\nSupport Cleaning Summary")
    print("-" * 40)

    print(df.info())

    print("\nMissing Values")

    print(df.isnull().sum())

    return df