from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data" / "gold"


def load_data():

    return pd.read_parquet(
        DATA_DIR / "business_impact.parquet"
    )


def generate_insights(df):

    insights = []

    total = len(df)

    critical = (
        df["decision_priority"] == "Critical"
    ).sum()

    high_risk = (
        df["risk_level"] == "High Risk"
    ).sum()

    revenue = round(
        df["estimated_revenue_at_risk"].sum(),
        2
    )

    profit = round(
        df["expected_profit"].sum(),
        2
    )

    avg_churn = round(
        df["probability"].mean() * 100,
        2
    )

    platinum = (
        df["customer_value_tier"] == "Platinum"
    ).sum()

    insights.append(
        f"Total Customers Analysed : {total}"
    )

    insights.append(
        f"{critical} customers require immediate retention."
    )

    insights.append(
        f"{high_risk} customers are classified as High Risk."
    )

    insights.append(
        f"Estimated Revenue At Risk : ₹{revenue:,.2f}"
    )

    insights.append(
        f"Expected Business Profit : ₹{profit:,.2f}"
    )

    insights.append(
        f"Average Churn Probability : {avg_churn}%"
    )

    insights.append(
        f"Platinum Customers : {platinum}"
    )

    return pd.DataFrame({

        "Executive Insight": insights

    })


def save(insights):

    output = DATA_DIR / "executive_ai_insights.parquet"

    insights.to_parquet(
        output,
        index=False
    )

    print("=" * 80)
    print("AI Executive Insights Generated")
    print("=" * 80)

    print()

    print(insights)

    print()

    print("Output File")

    print(output)


def main():

    df = load_data()

    insights = generate_insights(df)

    save(insights)


if __name__ == "__main__":
    main()