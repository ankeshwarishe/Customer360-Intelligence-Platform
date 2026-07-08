import pandas as pd

from src.cleaning.common import (
    clean_column_names,
    trim_whitespace,
    replace_missing_values,
    remove_duplicates,
    convert_to_numeric
)


def clean_product(df: pd.DataFrame):

    print("=" * 50)
    print("Cleaning Product Catalog Dataset...")
    print("=" * 50)

    # Standardize column names
    df = clean_column_names(df)

    # Trim whitespace
    df = trim_whitespace(df)

    # Replace missing values
    df = replace_missing_values(df)

    # Remove duplicate product IDs
    if "product_id" in df.columns:
        before = len(df)
        df = remove_duplicates(df, subset="product_id")
        after = len(df)

        print(f"Duplicate Products Removed : {before - after}")

    # Convert price
    df = convert_to_numeric(
        df,
        ["price"]
    )

    # Remove invalid negative prices
    if "price" in df.columns:
        df.loc[df["price"] < 0, "price"] = pd.NA

    # Product name
    if "product_name" in df.columns:
        df["product_name"] = (
            df["product_name"]
            .str.title()
        )

    # Category
    if "category" in df.columns:
        df["category"] = (
            df["category"]
            .str.lower()
            .str.strip()
        )

        df["category"] = df["category"].astype("category")

    print("\nProduct Cleaning Summary")
    print("-" * 40)

    print(df.info())

    print("\nMissing Values")

    print(df.isnull().sum())

    return df