from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data" / "gold"


def load_business_decisions():

    return pd.read_parquet(
        DATA_DIR / "customer_business_decisions.parquet"
    )


def generate_recommendations(df):

    recommendation_map = {

        "VIP Retention":
            {
                "action": "Assign Senior Relationship Manager",
                "department": "Customer Success",
                "timeline": "Within 24 Hours"
            },

        "Fraud Investigation":
            {
                "action": "Escalate to Risk Team",
                "department": "Risk Management",
                "timeline": "Immediate"
            },

        "Retention Campaign":
            {
                "action": "Offer Personalized Discount",
                "department": "Marketing",
                "timeline": "Within 3 Days"
            },

        "Marketing Campaign":
            {
                "action": "Launch Email Campaign",
                "department": "Marketing",
                "timeline": "Within 7 Days"
            },

        "No Immediate Action":
            {
                "action": "Continue Monitoring",
                "department": "Customer Analytics",
                "timeline": "Monthly Review"
            },

        "Monitor Customer":
            {
                "action": "Monitor Behaviour",
                "department": "Analytics",
                "timeline": "Weekly"
            }

    }

    df["recommended_department"] = df["business_decision"].apply(
        lambda x: recommendation_map[x]["department"]
    )

    df["recommended_timeline"] = df["business_decision"].apply(
        lambda x: recommendation_map[x]["timeline"]
    )

    df["recommended_action"] = df["business_decision"].apply(
        lambda x: recommendation_map[x]["action"]
    )

    return df


def save(df):

    output = DATA_DIR / "customer_recommendations.parquet"

    df.to_parquet(
        output,
        index=False
    )

    print("=" * 80)
    print("Recommendation Engine Completed")
    print("=" * 80)
    print()
    print("Output :", output)
    print()

    return df


def main():

    df = load_business_decisions()

    df = generate_recommendations(df)

    save(df)


if __name__ == "__main__":
    main()