import os
import joblib
import pandas as pd

from sklearn.ensemble import IsolationForest

from src.silver.customer360_master import build_customer360


def train_behavioral_risk_model():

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
            "total_spent",
            "average_order_value",
            "total_events",
            "total_tickets"
        ]
    ]

    model = IsolationForest(
        contamination=0.03,
        random_state=42
    )

    model.fit(X)

    pdf["anomaly_score"] = model.decision_function(X)

    prediction = model.predict(X)

    pdf["risk_level"] = prediction

    pdf["risk_level"] = pdf["risk_level"].replace({
        1: "Low Risk",
        -1: "High Risk"
    })

    pdf["risk_score"] = (
        1 - (
            (
                pdf["anomaly_score"] -
                pdf["anomaly_score"].min()
            ) /
            (
                pdf["anomaly_score"].max() -
                pdf["anomaly_score"].min()
            )
        )
    ) * 100

    pdf["risk_score"] = pdf["risk_score"].round(2)

    print("=" * 70)
    print("Behavioral Risk Intelligence")
    print("=" * 70)

    print()

    print(
        pdf[
            [
                "customer_id",
                "risk_level",
                "risk_score"
            ]
        ].head(20)
    )

    print()

    print("Risk Distribution")

    print(
        pdf["risk_level"].value_counts()
    )

    os.makedirs(
        "models",
        exist_ok=True
    )

    os.makedirs(
        "data/gold",
        exist_ok=True
    )

    joblib.dump(
        model,
        "models/isolation_forest.pkl"
    )

    output = pdf[
        [
            "customer_id",
            "risk_level",
            "risk_score"
        ]
    ]

    output.to_parquet(
        "data/gold/behavioral_risk.parquet",
        index=False
    )

    print()

    print("Output File")

    print("data/gold/behavioral_risk.parquet")

    print()

    print("Behavioral Risk Intelligence Completed Successfully!")

    return output


if __name__ == "__main__":
    train_behavioral_risk_model()