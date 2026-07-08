import pandas as pd


def validate_product(df: pd.DataFrame):

    print("=" * 50)
    print("Product Validation Report")
    print("=" * 50)

    print(f"Rows : {df.shape[0]}")
    print(f"Columns : {df.shape[1]}")

    print("\nDuplicate Product IDs :")

    print(df["product_id"].duplicated().sum())

    print("\nMissing Values")

    print(df.isnull().sum())

    print("\nData Types")

    print(df.dtypes)

    print("\nProduct Validation Completed")

    return True