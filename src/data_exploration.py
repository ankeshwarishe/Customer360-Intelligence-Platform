from pathlib import Path
import pandas as pd

# Base directory
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"

# Load datasets
customers = pd.read_csv(DATA_DIR / "crm_50000_customers_dirty_v3.csv")
orders = pd.read_csv(DATA_DIR / "orders_300k_dirty.csv")
tickets = pd.read_csv(DATA_DIR / "support_tickets_30000_dirty.csv")
clickstream = pd.read_csv(DATA_DIR / "clickstream_500k_events.csv")
products = pd.read_csv(DATA_DIR / "product_catalog_dirty_30pct.csv")

datasets = {
    "Customers": customers,
    "Orders": orders,
    "Support Tickets": tickets,
    "Clickstream": clickstream,
    "Products": products
}

for name, df in datasets.items():
    print("=" * 70)
    print(f"{name}")
    print("=" * 70)

    print("\nShape:")
    print(df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\n")