import os
import pandas as pd

from xgboost import XGBRegressor

from src.silver.customer360_master import build_customer360


def train_xgboost_clv():

    customer360 = build_customer360()

    pdf = customer360.select(
        "customer_id",
        "total_orders",
        "total_spent",
        "average_order_value",
        "total_events",
        "total_tickets"
    ).toPandas()

    pdf = pdf.fillna(0)

    X = pdf[
        [
            "total_orders",
            "average_order_value",
            "total_events",
            "total_tickets"
        ]
    ]

    y = pdf["total_spent"]

    model = XGBRegressor(
        n_estimators=300,
        learning_rate=0.05,
        max_depth=6,
        random_state=42
    )

    model.fit(X, y)

    pdf["predicted_clv"] = model.predict(X)

    print("=" * 70)
    print("XGBoost Customer Lifetime Value Prediction")
    print("=" * 70)

    print()

    print(
        pdf[
            [
                "customer_id",
                "total_spent",
                "predicted_clv"
            ]
        ].head(20)
    )

    os.makedirs("models", exist_ok=True)
    os.makedirs("data/gold", exist_ok=True)

    model.save_model(
        "models/xgboost_clv_model.json"
    )

    pdf.to_parquet(
        "data/gold/xgboost_clv_prediction.parquet",
        index=False
    )

    print("\nXGBoost CLV Model Created Successfully!")

    return pdf


if __name__ == "__main__":
    train_xgboost_clv()