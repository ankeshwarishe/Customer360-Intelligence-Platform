import os
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data" / "gold"

print("Project Root :", BASE_DIR)
print("Gold Folder :", DATA_DIR)


def build_customer360_ai_profile():
    customer360 = pd.read_parquet(
        DATA_DIR / "customer360_master.parquet"
    )

    customer_segments = pd.read_parquet(
        DATA_DIR / "hdbscan_customer_segments.parquet"
    )

    churn_prediction = pd.read_parquet(
        DATA_DIR / "catboost_churn_prediction.parquet"
    )

    customer_clv = pd.read_parquet(
        DATA_DIR / "xgboost_clv_prediction.parquet"
    )

    behavioral_risk = pd.read_parquet(
        DATA_DIR / "behavioral_risk.parquet"
    )
    ai_profile = customer360.merge(
        customer_segments,
        on="customer_id",
        how="left"
    )

    ai_profile = ai_profile.merge(
        churn_prediction,
        on="customer_id",
        how="left"
    )

    ai_profile = ai_profile.merge(
        customer_clv,
        on="customer_id",
        how="left"
    )

    ai_profile = ai_profile.merge(
        behavioral_risk,
        on="customer_id",
        how="left"
    )

    ai_profile = ai_profile.fillna({
        "customer_segment": -1,
        "segment_name": "Unknown",
        "prediction": 0,
        "probability": 0,
        "predicted_clv": 0,
        "risk_level": "Low Risk",
        "risk_score": 0
    })
    ai_profile["customer_value_tier"] = pd.cut(
        ai_profile["predicted_clv"],
        bins=[-1, 100000, 500000, 1000000, float("inf")],
        labels=[
            "Bronze",
            "Silver",
            "Gold",
            "Platinum"
        ]
    )

    ai_profile["churn_category"] = pd.cut(
        ai_profile["probability"],
        bins=[-0.01, 0.30, 0.60, 0.80, 1.0],
        labels=[
            "Low",
            "Medium",
            "High",
            "Critical"
        ]
    )

    ai_profile["business_priority"] = "Normal"

    ai_profile.loc[
        (ai_profile["churn_category"] == "Critical") &
        (ai_profile["customer_value_tier"].isin(["Gold", "Platinum"])),
        "business_priority"
    ] = "Immediate Action"

    ai_profile.loc[
        (ai_profile["risk_level"] == "High Risk"),
        "business_priority"
    ] = "Investigate"

    ai_profile["ai_status"] = "Healthy"

    ai_profile.loc[
        ai_profile["business_priority"] == "Immediate Action",
        "ai_status"
    ] = "Retention Required"

    ai_profile.loc[
        ai_profile["risk_level"] == "High Risk",
        "ai_status"
    ] = "Risk Monitoring"
    os.makedirs(
        DATA_DIR,
        exist_ok=True
    )

    ai_profile.to_parquet(
        DATA_DIR / "customer360_ai_profile.parquet",
        index=False
    )

    print("=" * 80)
    print("Customer360 AI Profile Created Successfully")
    print("=" * 80)

    print()

    print("Total Customers :", len(ai_profile))

    print()

    print("Customer Value Tier")

    print(
        ai_profile["customer_value_tier"].value_counts()
    )

    print()

    print("Business Priority")

    print(
        ai_profile["business_priority"].value_counts()
    )

    print()

    print("Risk Level")

    print(
        ai_profile["risk_level"].value_counts()
    )

    print()

    print("AI Status")

    print(
        ai_profile["ai_status"].value_counts()
    )

    print()

    print("Output File")

    print("data/gold/customer360_ai_profile.parquet")

    print()

    print("AI Integration Layer Completed Successfully!")

    return ai_profile


if __name__ == "__main__":
    build_customer360_ai_profile()