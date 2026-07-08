import pandas as pd


def validate_orders(df: pd.DataFrame):

    print("=" * 50)
    print("Orders Validation Report")
    print("=" * 50)

    print(f"Rows : {df.shape[0]}")
    print(f"Columns : {df.shape[1]}")

    print("\nDuplicate Order IDs :")

    print(df["order_id"].duplicated().sum())

    print("\nMissing Values")

    print(df.isnull().sum())

    print("\nData Types")

    print(df.dtypes)

    print("\nOrders Validation Completed")

    return True