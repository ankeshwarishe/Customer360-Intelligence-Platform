from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"

customers = pd.read_csv(DATA_DIR / "crm_50000_customers_dirty_v3.csv")
orders = pd.read_csv(DATA_DIR / "orders_300k_dirty.csv")
tickets = pd.read_csv(DATA_DIR / "support_tickets_30000_dirty.csv")
clickstream = pd.read_csv(DATA_DIR / "clickstream_500k_events.csv")
products = pd.read_csv(DATA_DIR / "product_catalog_dirty_30pct.csv")

print("Customers:", customers.shape)
print("Orders:", orders.shape)
print("Tickets:", tickets.shape)
print("Clickstream:", clickstream.shape)
print("Products:", products.shape)