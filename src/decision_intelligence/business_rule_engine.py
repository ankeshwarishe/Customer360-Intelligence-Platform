from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data" / "gold"


def load_ai_profile():

    return pd.read_parquet(
        DATA_DIR / "customer360_ai_profile.parquet"
    )


def calculate_decision_score(df):

    if "probability" not in df.columns:
        raise ValueError("Column 'probability' not found.")

    if "predicted_clv" not in df.columns:
        raise ValueError("Column 'predicted_clv' not found.")

    if "risk_score" not in df.columns:
        raise ValueError("Column 'risk_score' not found.")

    max_clv = df["predicted_clv"].max()

    if max_clv == 0:
        df["clv_score"] = 0
    else:
        df["clv_score"] = (
            df["predicted_clv"] / max_clv
        ) * 100

    segment_score = {
        -1: 20,
         0: 40,
         1: 60,
         2: 80,
         3: 100
    }

    df["segment_score"] = (
        df["customer_segment"]
        .map(segment_score)
        .fillna(50)
    )

    df["decision_score"] = (

        df["probability"] * 100 * 0.40 +

        df["clv_score"] * 0.25 +

        df["risk_score"] * 0.20 +

        df["segment_score"] * 0.15

    ).round(2)

    return df


def assign_priority(df):

    df["decision_priority"] = "Low"

    df.loc[
        df["decision_score"] >= 85,
        "decision_priority"
    ] = "Critical"

    df.loc[
        (df["decision_score"] >= 70) &
        (df["decision_score"] < 85),
        "decision_priority"
    ] = "High"

    df.loc[
        (df["decision_score"] >= 50) &
        (df["decision_score"] < 70),
        "decision_priority"
    ] = "Medium"

    return df
def generate_business_decision(df):

    df["business_decision"] = "Monitor Customer"

    df.loc[
        (df["decision_priority"] == "Critical") &
        (df["customer_value_tier"] == "Platinum"),
        "business_decision"
    ] = "VIP Retention"

    df.loc[
        (df["decision_priority"] == "Critical") &
        (df["risk_level"] == "High Risk"),
        "business_decision"
    ] = "Fraud Investigation"

    df.loc[
        (df["decision_priority"] == "High"),
        "business_decision"
    ] = "Retention Campaign"

    df.loc[
        (df["decision_priority"] == "Medium"),
        "business_decision"
    ] = "Marketing Campaign"

    df.loc[
        (df["decision_priority"] == "Low"),
        "business_decision"
    ] = "No Immediate Action"

    return df


def generate_recommendation(df):

    recommendation_map = {

        "VIP Retention":
            "Assign Senior Relationship Manager",

        "Fraud Investigation":
            "Escalate to Risk Team",

        "Retention Campaign":
            "Offer Personalized Discount",

        "Marketing Campaign":
            "Launch Targeted Email Campaign",

        "No Immediate Action":
            "Continue Monitoring",

        "Monitor Customer":
            "Monitor Customer Behaviour"

    }

    df["recommended_action"] = (
        df["business_decision"]
        .map(recommendation_map)
    )

    return df


def generate_reason(df):

    df["decision_reason"] = (

        "Priority=" +

        df["decision_priority"].astype(str)

        +

        " | Risk=" +

        df["risk_level"].astype(str)

        +

        " | Tier=" +

        df["customer_value_tier"].astype(str)

    )

    return df
def calculate_business_impact(df):

    df["estimated_revenue_at_risk"] = (

        df["predicted_clv"]

        *

        df["probability"]

    ).round(2)

    df["executive_flag"] = "No"

    df.loc[
        df["decision_priority"] == "Critical",
        "executive_flag"
    ] = "Yes"

    return df


def save_results(df):

    DATA_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    output_file = (
        DATA_DIR /
        "customer_business_decisions.parquet"
    )

    df.to_parquet(
        output_file,
        index=False
    )

    print("=" * 80)
    print("AI Business Rule Engine")
    print("=" * 80)

    print()

    print("Total Customers :", len(df))

    print()

    print("Decision Priority")

    print(
        df["decision_priority"].value_counts()
    )

    print()

    print("Business Decision")

    print(
        df["business_decision"].value_counts()
    )

    print()

    print("Executive Flags")

    print(
        df["executive_flag"].value_counts()
    )

    print()

    print("Output File")

    print(output_file)

    print()

    print("Business Rule Engine Completed Successfully!")


def main():

    df = load_ai_profile()

    df = calculate_decision_score(df)

    df = assign_priority(df)

    df = generate_business_decision(df)

    df = generate_recommendation(df)

    df = generate_reason(df)

    df = calculate_business_impact(df)

    save_results(df)


if __name__ == "__main__":
    main()