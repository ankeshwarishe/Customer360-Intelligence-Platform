import os
import joblib
import pandas as pd
import torch
import numpy as np

from sklearn.preprocessing import StandardScaler

from src.models.autoencoder.autoencoder_model import Autoencoder


# ----------------------------
# Device
# ----------------------------

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

print(f"Using Device : {device}")


# ----------------------------
# Load Dataset
# ----------------------------

DATA_PATH = "data/gold/customer360_master.parquet"

df = pd.read_parquet(DATA_PATH)

print(f"Dataset Shape : {df.shape}")


# ----------------------------
# Numeric Features
# ----------------------------

X = df.select_dtypes(include=["int64", "float64"])

if X.empty:
    raise ValueError("No numeric columns found.")


# ----------------------------
# Load Scaler
# ----------------------------

scaler = joblib.load("models/autoencoder_scaler.pkl")

X_scaled = scaler.transform(X)


# ----------------------------
# Load Model
# ----------------------------

model = Autoencoder(input_dim=X.shape[1]).to(device)

model.load_state_dict(
    torch.load(
        "models/customer360_autoencoder.pth",
        map_location=device
    )
)

model.eval()


# ----------------------------
# Prediction
# ----------------------------

with torch.no_grad():

    inputs = torch.FloatTensor(X_scaled).to(device)

    outputs = model(inputs)

    reconstruction_error = torch.mean(
        (inputs - outputs) ** 2,
        dim=1
    ).cpu().numpy()


# ----------------------------
# Threshold
# ----------------------------

threshold = (
    reconstruction_error.mean()
    + 3 * reconstruction_error.std()
)

print(f"Threshold : {threshold:.6f}")


# ----------------------------
# Output
# ----------------------------

df["anomaly_score"] = reconstruction_error

df["is_anomaly"] = (
    reconstruction_error > threshold
).astype(int)


# ----------------------------
# Save
# ----------------------------

os.makedirs("data/gold", exist_ok=True)

OUTPUT = "data/gold/customer360_autoencoder_predictions.parquet"

df.to_parquet(
    OUTPUT,
    index=False
)

print()

print("Prediction Completed.")

print(f"Saved : {OUTPUT}")

print()

print(df["is_anomaly"].value_counts())