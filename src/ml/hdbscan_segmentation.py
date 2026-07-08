import os
import pandas as pd
import hdbscan

from src.silver.customer360_master import build_customer360


def train_hdbscan_segmentation():

    customer360 = build_customer360()

    pdf = customer360.select(
        "customer_id",
        "total_spent",
        "total_orders",
        "average_order_value",
        "total_events",
        "total_tickets"
    ).toPandas()

    pdf = pdf.fillna(0)

    features = pdf[
        [
            "total_spent",
            "total_orders",
            "average_order_value",
            "total_events",
            "total_tickets"
        ]
    ]

    model = hdbscan.HDBSCAN(
        min_cluster_size=25,
        min_samples=10,
        prediction_data=True
    )

    pdf["customer_segment"] = model.fit_predict(features)

    segment_names = {
        -1: "Outlier",
         0: "Standard",
         1: "Premium",
         2: "VIP",
         3: "Loyal"
    }

    pdf["segment_name"] = (
        pdf["customer_segment"]
        .map(segment_names)
        .fillna("Emerging")
    )

    print("=" * 70)
    print("HDBSCAN Customer Segmentation")
    print("=" * 70)

    print()

    print(
        pdf[
            [
                "customer_id",
                "customer_segment",
                "segment_name"
            ]
        ].head(20)
    )

    print()

    print("Segment Distribution")

    print(
        pdf["segment_name"].value_counts()
    )

    os.makedirs(
        "data/gold",
        exist_ok=True
    )

    output = pdf[
        [
            "customer_id",
            "customer_segment",
            "segment_name"
        ]
    ]

    output.to_parquet(
        "data/gold/hdbscan_customer_segments.parquet",
        index=False
    )

    print()

    print("Output File")

    print("data/gold/hdbscan_customer_segments.parquet")

    print()

    print("HDBSCAN Segmentation Completed Successfully!")

    return output


if __name__ == "__main__":
    train_hdbscan_segmentation()