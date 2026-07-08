import os
import joblib
import shap
import pandas as pd
import matplotlib.pyplot as plt

from src.silver.customer360_master import build_customer360


def explain_predictions():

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

    model = joblib.load(
        "models/isolation_forest.pkl"
    )

    explainer = shap.Explainer(model)

    shap_values = explainer(X)

    os.makedirs(
        "reports",
        exist_ok=True
    )

    plt.figure(figsize=(10, 6))

    shap.plots.bar(
        shap_values,
        show=False
    )

    plt.tight_layout()

    plt.savefig(
        "reports/shap_feature_importance.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    plt.figure(figsize=(10, 6))

    shap.summary_plot(
        shap_values,
        X,
        show=False
    )

    plt.tight_layout()

    plt.savefig(
        "reports/shap_summary.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    feature_importance = pd.DataFrame({
        "feature": X.columns,
        "importance": abs(shap_values.values).mean(axis=0)
    })

    feature_importance = feature_importance.sort_values(
        by="importance",
        ascending=False
    )

    feature_importance.to_csv(
        "reports/shap_feature_importance.csv",
        index=False
    )

    print("=" * 70)
    print("SHAP Explainable AI")
    print("=" * 70)

    print()

    print(feature_importance)

    print()

    print("Generated Reports")

    print("reports/shap_feature_importance.png")
    print("reports/shap_summary.png")
    print("reports/shap_feature_importance.csv")

    print()

    print("Explainable AI Completed Successfully!")

    return feature_importance


if __name__ == "__main__":
    explain_predictions()