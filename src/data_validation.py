from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
SILVER_DIR = BASE_DIR / "data" / "silver"

customers = pd.read_csv(SILVER_DIR / "customers_clean_v2.csv")

print("=" * 60)
print("CUSTOMER DATA VALIDATION REPORT")
print("=" * 60)

# Validation checks
null_customer_ids = customers["customer_id"].isnull().sum()
duplicate_customer_ids = customers["customer_id"].duplicated().sum()
invalid_emails = customers[
    ~customers["email"].astype(str).str.contains("@", na=False)
].shape[0]

checks = {
    "Customer ID should not be NULL": null_customer_ids == 0,
    "Customer ID should be unique": duplicate_customer_ids == 0,
    "Email should contain @": invalid_emails == 0,
}

for check, passed in checks.items():
    print(f"{check:<40} {'✅ PASS' if passed else '❌ FAIL'}")

print("\nDetails")
print(f"Null Customer IDs      : {null_customer_ids}")
print(f"Duplicate Customer IDs : {duplicate_customer_ids}")
print(f"Invalid Emails         : {invalid_emails}")