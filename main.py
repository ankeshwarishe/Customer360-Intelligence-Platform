import pandas as pd

from src.cleaning.crm_cleaning import clean_crm
from src.cleaning.orders_cleaning import clean_orders
from src.validation.orders_validation import validate_orders
from src.cleaning.support_cleaning import clean_support
from src.validation.support_validation import validate_support
from src.cleaning.clickstream_cleaning import clean_clickstream
from src.validation.clickstream_validation import validate_clickstream
from src.cleaning.product_cleaning import clean_product
from src.validation.product_validation import validate_product
def main():

    print("=" * 60)
    print("Customer 360 Intelligence Platform")
    print("=" * 60)

    # ==========================
    # CRM Pipeline
    # ==========================
    crm = pd.read_csv(
        "data/raw/crm_50000_customers_dirty_v3.csv"
    )

    print(f"\nRaw CRM Shape : {crm.shape}")

    crm = clean_crm(crm)

    print(f"\nClean CRM Shape : {crm.shape}")

    crm.to_parquet(
        "data/bronze/crm_clean.parquet",
        index=False
    )

    print("CRM Bronze Dataset Saved Successfully!")

    # ==========================
    # Orders Pipeline
    # ==========================
    orders = pd.read_csv(
        "data/raw/orders_300k_dirty.csv"
    )

    print(f"\nRaw Orders Shape : {orders.shape}")

    orders = clean_orders(orders)

    print(f"\nClean Orders Shape : {orders.shape}")

    validate_orders(orders)

    orders.to_parquet(
        "data/bronze/orders_clean.parquet",
        index=False
    )

    print("Orders Bronze Dataset Saved Successfully!")


if __name__ == "__main__":
    main()
    support = pd.read_csv(
        "data/raw/support_tickets_30000_dirty.csv"
    )

    print("\n" + "=" * 50)
    print("Support Dataset Exploration")
    print("=" * 50)

    print(support.head())

    print("\nColumns:")
    print(support.columns.tolist())

    print("\nInfo:")
    print(support.info())
    # ==========================
    # Support Pipeline
    # ==========================

    support = pd.read_csv(
        "data/raw/support_tickets_30000_dirty.csv"
    )

    print(f"\nRaw Support Shape : {support.shape}")

    support = clean_support(support)

    print(f"\nClean Support Shape : {support.shape}")

    validate_support(support)

    support.to_parquet(
        "data/bronze/support_clean.parquet",
        index=False
    )

    print("Support Bronze Dataset Saved Successfully!")
    clickstream = pd.read_csv(
        "data/raw/clickstream_500k_events.csv"
    )

    print("\n" + "=" * 50)
    print("Clickstream Dataset Exploration")
    print("=" * 50)

    print(clickstream.head())

    print("\nColumns:")
    print(clickstream.columns.tolist())

    print("\nInfo:")
    print(clickstream.info())
    # ==========================
    # Clickstream Pipeline
    # ==========================

    clickstream = pd.read_csv(
        "data/raw/clickstream_500k_events.csv"
    )

    print(f"\nRaw Clickstream Shape : {clickstream.shape}")

    clickstream = clean_clickstream(clickstream)

    print(f"\nClean Clickstream Shape : {clickstream.shape}")

    validate_clickstream(clickstream)

    clickstream.to_parquet(
        "data/bronze/clickstream_clean.parquet",
        index=False
    )

    print("Clickstream Bronze Dataset Saved Successfully!")
    product = pd.read_csv(
        "data/raw/product_catalog_dirty_30pct.csv"
    )

    print("\n" + "=" * 50)
    print("Product Catalog Dataset Exploration")
    print("=" * 50)

    print(product.head())

    print("\nColumns:")
    print(product.columns.tolist())

    print("\nInfo:")
    print(product.info())
    # ==========================
    # Product Catalog Pipeline
    # ==========================

    product = pd.read_csv(
        "data/raw/product_catalog_dirty_30pct.csv"
    )

    print(f"\nRaw Product Shape : {product.shape}")

    product = clean_product(product)

    print(f"\nClean Product Shape : {product.shape}")

    validate_product(product)

    product.to_parquet(
        "data/bronze/product_clean.parquet",
        index=False
    )

    print("Product Bronze Dataset Saved Successfully!")
