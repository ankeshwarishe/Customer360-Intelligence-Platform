from pathlib import Path

import pandas as pd


DATA_DIR = Path("data/gold")

print("Loading AI Profile...")

ai_profile = pd.read_parquet(
    DATA_DIR / "customer360_ai_profile.parquet"
)

print("Loading Autoencoder Predictions...")

autoencoder = pd.read_parquet(
    DATA_DIR / "customer360_autoencoder_predictions.parquet"
)

# Keep only required columns

autoencoder = autoencoder[
    [
        "customer_id",
        "anomaly_score",
        "is_anomaly"
    ]
]

print("Merging datasets...")

final_df = ai_profile.merge(
    autoencoder,
    on="customer_id",
    how="left"
)

final_df["anomaly_score"] = final_df["anomaly_score"].fillna(0)

final_df["is_anomaly"] = final_df["is_anomaly"].fillna(0).astype(int)

OUTPUT = DATA_DIR / "customer360_ai_profile_final.parquet"

final_df.to_parquet(
    OUTPUT,
    index=False
)

print()

print("Integration Successful")

print(f"Rows : {len(final_df)}")

print()

print(final_df["is_anomaly"].value_counts())

print()

print("Saved ->", OUTPUT)