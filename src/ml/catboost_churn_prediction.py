import os
import pandas as pd

from catboost import CatBoostClassifier

from src.silver.customer360_master import build_customer360


def train_catboost_churn():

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

    pdf["actual_churn"] = (
        (pdf["total_orders"] <= 2) &
        (pdf["total_events"] <= 5)
    ).astype(int)

    X = pdf[
        [
            "total_orders",
            "total_spent",
            "average_order_value",
            "total_events",
            "total_tickets"
        ]
    ]

    y = pdf["actual_churn"]
