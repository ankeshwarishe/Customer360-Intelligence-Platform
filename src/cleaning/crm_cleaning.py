import pandas as pd

from src.cleaning.common import (
    clean_column_names,
    trim_whitespace,
    replace_missing_values,
    remove_duplicates
)


def clean_crm(df):

    print("=" * 50)
    print("Cleaning CRM Dataset...")
    print("=" * 50)

    # Standardize column names
    df = clean_column_names(df)

    # Trim whitespace
    df = trim_whitespace(df)

    # Replace missing values
    df = replace_missing_values(df)

    # Remove duplicate customers
    if "customer_id" in df.columns:
        before = len(df)
        df = remove_duplicates(df, subset="customer_id")
        after = len(df)
        print(f"Duplicate rows removed : {before - after}")

    # Standardize first name
    if "first_name" in df.columns:
        df["first_name"] = df["first_name"].str.title()

    # Standardize last name
    if "last_name" in df.columns:
        df["last_name"] = df["last_name"].str.title()

    # Standardize email
    if "email" in df.columns:
        df["email"] = (
            df["email"]
            .astype(str)
            .str.lower()
            .str.strip()
        )

    # Standardize gender
    if "gender" in df.columns:

        gender_map = {
            "male": "Male",
            "m": "Male",
            "female": "Female",
            "f": "Female"
        }

        df["gender"] = (
            df["gender"]
            .astype(str)
            .str.lower()
            .map(gender_map)
            .fillna("Other")
        )

    # Clean phone number
    if "phone_number" in df.columns:

        df["phone_number"] = (
            df["phone_number"]
            .astype(str)
            .str.replace(r"\D", "", regex=True)
        )

    # Convert DOB

    if "dob" in df.columns:

        df["dob"] = pd.to_datetime(
            df["dob"],
            errors="coerce"
        )

    # Convert signup date

    if "signup_date" in df.columns:

        df["signup_date"] = pd.to_datetime(
            df["signup_date"],
            errors="coerce"
        )

    # Rename device column

    if "device_id(s)" in df.columns:

        df.rename(
            columns={
                "device_id(s)": "device_ids"
            },
            inplace=True
        )

    # Convert categories

    categorical_columns = [
        "gender",
        "city",
        "state",
        "country",
        "source"
    ]

    for col in categorical_columns:

        if col in df.columns:

            df[col] = df[col].astype("category")

    print("\nCRM Cleaning Summary")
    print("-" * 40)

    print(df.info())

    print("\nMissing Values")

    print(df.isnull().sum())

    return df