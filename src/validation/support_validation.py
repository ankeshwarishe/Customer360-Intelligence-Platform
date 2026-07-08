import pandas as pd


def validate_support(df: pd.DataFrame):

    print("=" * 50)
    print("Support Validation Report")
    print("=" * 50)

    print(f"Rows : {df.shape[0]}")
    print(f"Columns : {df.shape[1]}")

    print("\nDuplicate Ticket IDs :")

    print(df["ticket_id"].duplicated().sum())

    print("\nMissing Values")

    print(df.isnull().sum())

    print("\nData Types")

    print(df.dtypes)

    print("\nSupport Validation Completed")

    return True