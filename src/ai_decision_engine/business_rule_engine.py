from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data" / "gold"


def load_ai_profile():

    file_path = DATA_DIR / "customer360_ai_profile_final.parquet"

    print("=" * 80)
    print("AI Decision Engine")
    print("=" * 80)

    print(f"Loading : {file_path}")

    return pd.read_parquet(file_path)


def normalize_scores(df):

    df = df.copy()

    df["probability"] = pd.to_numeric(
        df["probability"],
        errors="coerce"
    ).fillna(0)

    df["predicted_clv"] = pd.to_numeric(
        df["predicted_clv"],
        errors="coerce"
    ).fillna(0)

    df["risk_score"] = pd.to_numeric(
        df["risk_score"],
        errors="coerce"
    ).fillna(0)

    max_clv = df["predicted_clv"].max()

    if max_clv == 0:
        df["clv_score"] = 0
    else:
        df["clv_score"] = (
            df["predicted_clv"] / max_clv
        ) * 100

    segment_score = {

        "Bronze": 40,
        "Silver": 60,
        "Gold": 80,
        "Platinum": 100

    }

    df["segment_score"] = (

        df["customer_value_tier"]

        .astype(str)

        .map(segment_score)

        .fillna(50)

    )

    return df


def calculate_decision_score(df):

    df["decision_score"] = (

        (df["probability"] * 100 * 0.40)

        +

        (df["clv_score"] * 0.30)

        +

        (df["risk_score"] * 0.20)

        +

        (df["segment_score"] * 0.10)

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
        (df["decision_priority"] == "High") &
        (df["customer_value_tier"].isin(["Gold", "Platinum"])),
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
            "Escalate to Risk Investigation Team",

        "Retention Campaign":
            "Launch Personalized Retention Offer",

        "Marketing Campaign":
            "Run Cross-Sell / Upsell Campaign",

        "No Immediate Action":
            "Continue Customer Monitoring",

        "Monitor Customer":
            "Observe Customer Behaviour"

    }

    df["recommended_action"] = (

        df["business_decision"]

        .map(recommendation_map)

    )

    return df


def generate_reason(df):

    df["decision_reason"] = (

        "Priority="

        + df["decision_priority"].astype(str)

        + " | Tier="

        + df["customer_value_tier"].astype(str)

        + " | Risk="

        + df["risk_level"].astype(str)

    )

    return df


def calculate_business_value(df):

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

    output_file = DATA_DIR / "customer_business_decisions.parquet"

    df.to_parquet(
        output_file,
        index=False
    )

    print("=" * 80)
    print("Business Rule Engine Completed Successfully")
    print("=" * 80)

    print()

    print(f"Total Customers : {len(df)}")

    print()

    print("Decision Priority")

    print(df["decision_priority"].value_counts())

    print()

    print("Business Decisions")

    print(df["business_decision"].value_counts())

    print()

    print("Executive Flags")

    print(df["executive_flag"].value_counts())

    print()

    print("Average Decision Score")

    print(round(df["decision_score"].mean(), 2))

    print()

    print("Output File")

    print(output_file)

    return df


def main():

    print("=" * 80)
    print("AI Decision Engine Started")
    print("=" * 80)

    df = load_ai_profile()

    print(f"Loaded {len(df)} Customers")

    df = normalize_scores(df)

    print("✓ Scores Normalized")

    df = calculate_decision_score(df)

    print("✓ Decision Score Calculated")

    df = assign_priority(df)

    print("✓ Priority Assigned")

    df = generate_business_decision(df)

    print("✓ Business Decision Generated")

    df = generate_recommendation(df)

    print("✓ Recommendation Generated")

    df = generate_reason(df)

    print("✓ Decision Reason Generated")

    df = calculate_business_value(df)

    print("✓ Business Impact Calculated")

    save_results(df)

    print()

    print("=" * 80)
    print("AI Decision Engine Finished Successfully")
    print("=" * 80)


if __name__ == "__main__":
    main()