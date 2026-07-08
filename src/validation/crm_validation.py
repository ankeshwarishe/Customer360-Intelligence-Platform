import pandas as pd


def validate_crm(df):

    print("=" * 50)
    print("CRM Validation Report")
    print("=" * 50)

    # Dataset Shape
    print(f"Rows    : {df.shape[0]}")
    print(f"Columns : {df.shape[1]}")

    # Duplicate Customer IDs
    duplicates = df["customer_id"].duplicated().sum()

    print(f"\nDuplicate Customer IDs : {duplicates}")

    # Missing Values
    print("\nMissing Values")

    print(df.isnull().sum())

    # Data Types
    print("\nData Types")

    print(df.dtypes)

    print("\nValidation Completed Successfully!")

    return True