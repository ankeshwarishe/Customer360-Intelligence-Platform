import pandas as pd


def build_executive_dashboard():

    customer360 = pd.read_parquet(
        "data/gold/business_impact.parquet"
    )

    dashboard = customer360[[
        "customer_id",
        "first_name",
        "last_name",
        "city",
        "state",
        "country",

        "customer_segment",
        "customer_value_tier",

        "total_orders",
        "total_spent",
        "average_order_value",

        "total_tickets",
        "avg_resolution_time",
        "total_events",

        "probability",
        "predicted_clv",

        "risk_level",
        "risk_score",

        "decision_priority",
        "business_decision",

        "recommended_action",

        "estimated_revenue_at_risk",
        "expected_profit",

        "is_anomaly",
        "anomaly_score"
    ]]

    output = "data/gold/executive_dashboard.parquet"

    dashboard.to_parquet(
        output,
        index=False
    )

    print("=" * 70)
    print("Executive Dashboard Dataset Created")
    print("=" * 70)
    print()

    print(dashboard.head())

    print()

    print("Saved :", output)

    return dashboard


if __name__ == "__main__":
    build_executive_dashboard()