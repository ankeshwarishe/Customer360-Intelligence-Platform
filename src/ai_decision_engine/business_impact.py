from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data" / "gold"


def load_recommendations():

    return pd.read_parquet(
        DATA_DIR / "customer_recommendations.parquet"
    )


def calculate_business_impact(df):

    df["expected_retention_gain"] = (
        df["estimated_revenue_at_risk"] * 0.60
    ).round(2)

    df["estimated_campaign_cost"] = (
        df["expected_retention_gain"] * 0.05
    ).round(2)

    df["expected_profit"] = (
        df["expected_retention_gain"]
        -
        df["estimated_campaign_cost"]
    ).round(2)

    return df


def create_summary(df):

    summary = pd.DataFrame({

        "Metric": [

            "Total Customers",

            "Critical Customers",

            "High Priority Customers",

            "Total Revenue At Risk",

            "Expected Retention Gain",

            "Estimated Campaign Cost",

            "Expected Profit"

        ],

        "Value": [

            len(df),

            (df["decision_priority"] == "Critical").sum(),

            (df["decision_priority"] == "High").sum(),

            round(df["estimated_revenue_at_risk"].sum(), 2),

            round(df["expected_retention_gain"].sum(), 2),

            round(df["estimated_campaign_cost"].sum(), 2),

            round(df["expected_profit"].sum(), 2)

        ]

    })

    return summary


def save(df, summary):

    df.to_parquet(

        DATA_DIR / "business_impact.parquet",

        index=False

    )

    summary.to_csv(

        DATA_DIR / "business_summary.csv",

        index=False

    )

    print("=" * 80)
    print("Business Impact Engine Completed")
    print("=" * 80)

    print()
    print(summary)
    print()

    print("Generated Files")

    print("business_impact.parquet")

    print("business_summary.csv")


def main():

    df = load_recommendations()

    df = calculate_business_impact(df)

    summary = create_summary(df)

    save(df, summary)


if __name__ == "__main__":
    main()