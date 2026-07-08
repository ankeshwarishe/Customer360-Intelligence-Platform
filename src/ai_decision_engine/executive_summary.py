from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data" / "gold"


def load_business_impact():

    return pd.read_parquet(
        DATA_DIR / "business_impact.parquet"
    )


def build_executive_summary(df):

    summary = pd.DataFrame({

        "Metric": [

            "Total Customers",
            "Critical Customers",
            "High Priority Customers",
            "High Risk Customers",
            "AI Anomalies",
            "AI Anomaly Rate (%)",
            "Total Revenue At Risk",
            "Expected Retention Gain",
            "Estimated Campaign Cost",
            "Expected Profit",
            "Average Churn Probability",
            "Average Customer Lifetime Value"

        ],

        "Value": [

            len(df),

            (df["decision_priority"] == "Critical").sum(),

            (df["decision_priority"] == "High").sum(),

            (df["risk_level"] == "High Risk").sum(),

            (df["is_anomaly"] == 1).sum(),

            round((df["is_anomaly"] == 1).mean() * 100, 2),

            round(df["estimated_revenue_at_risk"].sum(), 2),

            round(df["expected_retention_gain"].sum(), 2),

            round(df["estimated_campaign_cost"].sum(), 2),

            round(df["expected_profit"].sum(), 2),

            round(df["probability"].mean(), 4),

            round(df["predicted_clv"].mean(), 2)

        ]

    })

    return summary

def build_segment_summary(df):

    segment = (

        df.groupby("customer_value_tier")

        .agg(

            Customers=("customer_id", "count"),

            Avg_CLV=("predicted_clv", "mean"),

            Revenue_At_Risk=("estimated_revenue_at_risk", "sum"),

            Expected_Profit=("expected_profit", "sum")

        )

        .reset_index()

    )

    return segment


def build_risk_summary(df):

    risk = (

        df.groupby("risk_level")

        .agg(

            Customers=("customer_id", "count"),

            Revenue_At_Risk=("estimated_revenue_at_risk", "sum"),

            Expected_Profit=("expected_profit", "sum")

        )

        .reset_index()

    )

    return risk


def save(summary, segment, risk):

    summary.to_parquet(

        DATA_DIR / "executive_summary.parquet",

        index=False

    )

    segment.to_parquet(

        DATA_DIR / "executive_segment_summary.parquet",

        index=False

    )

    risk.to_parquet(

        DATA_DIR / "executive_risk_summary.parquet",

        index=False

    )

    print("=" * 80)
    print("Executive Summary Engine Completed Successfully")
    print("=" * 80)

    print()

    print(summary)

    print()

    print("Generated Files")

    print("executive_summary.parquet")

    print("executive_segment_summary.parquet")

    print("executive_risk_summary.parquet")


def main():

    df = load_business_impact()

    summary = build_executive_summary(df)

    segment = build_segment_summary(df)

    risk = build_risk_summary(df)

    save(summary, segment, risk)


if __name__ == "__main__":
    main()