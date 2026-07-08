import pandas as pd


def validate_clickstream(df: pd.DataFrame):

    print("=" * 50)
    print("Clickstream Validation Report")
    print("=" * 50)

    print(f"Rows : {df.shape[0]}")
    print(f"Columns : {df.shape[1]}")

    print("\nDuplicate Event IDs :")

    print(df["event_id"].duplicated().sum())

    print("\nMissing Values")

    print(df.isnull().sum())

    print("\nData Types")

    print(df.dtypes)

    print("\nClickstream Validation Completed")

    return True