import pandas as pd

from src.cleaning.common import (
    clean_column_names,
    trim_whitespace,
    replace_missing_values,
    remove_duplicates,
    convert_to_numeric,
    convert_to_datetime
)


def clean_orders(df: pd.DataFrame):

    print("=" * 50)
    print("Cleaning Orders Dataset...")
    print("=" * 50)

    # Standardize column names
    df = clean_column_names(df)

    # Trim whitespace
    df = trim_whitespace(df)

    # Replace missing values
    df = replace_missing_values(df)

    # Remove duplicate orders
    if "order_id" in df.columns:
        before = len(df)
        df = remove_duplicates(df, subset="order_id")
        after = len(df)

        print(f"Duplicate Orders Removed : {before - after}")

    # Convert numeric columns
    df = convert_to_numeric(
        df,
        ["order_amount", "quantity"]
    )

    # Convert date column
    df = convert_to_datetime(
        df,
        ["order_date"]
    )

    # Standardize payment method
    if "payment_method" in df.columns:
        df["payment_method"] = (
            df["payment_method"]
            .str.title()
        )

    # Standardize order status
    if "status" in df.columns:
        df["status"] = (
            df["status"]
            .str.title()
        )

    # Category Optimization
    categorical_columns = [
        "payment_method",
        "status"
    ]

    for col in categorical_columns:
        if col in df.columns:
            df[col] = df[col].astype("category")

    print("\nOrders Cleaning Summary")
    print("-" * 40)

    print(df.info())

    print("\nMissing Values")

    print(df.isnull().sum())

    return df