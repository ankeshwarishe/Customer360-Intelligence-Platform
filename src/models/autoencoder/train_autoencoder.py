import os
import joblib
import pandas as pd
import torch
import torch.nn as nn

from sklearn.preprocessing import StandardScaler
from torch.utils.data import DataLoader, TensorDataset

from src.models.autoencoder.autoencoder_model import Autoencoder


# ----------------------------
# Load Gold Dataset
# ----------------------------

DATA_PATH = "data/gold/customer360_master.parquet"

df = pd.read_parquet(DATA_PATH)

print(f"Dataset Shape : {df.shape}")


# ----------------------------
# Select Numeric Features
# ----------------------------

X = df.select_dtypes(include=["int64", "float64"])

print(f"Numeric Features : {X.shape[1]}")


# ----------------------------
# Feature Scaling
# ----------------------------

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

os.makedirs("models", exist_ok=True)

joblib.dump(scaler, "models/autoencoder_scaler.pkl")


# ----------------------------
# Tensor Dataset
# ----------------------------

tensor = torch.FloatTensor(X_scaled)

dataset = TensorDataset(tensor)

loader = DataLoader(
    dataset,
    batch_size=256,
    shuffle=True
)


# ----------------------------
# Model
# ----------------------------

model = Autoencoder(input_dim=X.shape[1])

criterion = nn.MSELoss()

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.001
)


# ----------------------------
# Training
# ----------------------------

EPOCHS = 30

for epoch in range(EPOCHS):

    total_loss = 0

    for batch in loader:

        x = batch[0]

        optimizer.zero_grad()

        output = model(x)

        loss = criterion(output, x)

        loss.backward()

        optimizer.step()

        total_loss += loss.item()

    print(
        f"Epoch {epoch+1}/{EPOCHS} | Loss = {total_loss:.6f}"
    )


# ----------------------------
# Save Model
# ----------------------------

torch.save(
    model.state_dict(),
    "models/customer360_autoencoder.pth"
)

print("\nAutoencoder Training Completed.")