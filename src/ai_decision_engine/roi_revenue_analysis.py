# ROI Revenue Analysis Template
# Replace your existing roi_revenue_analysis.py with this file and continue development.

from pathlib import Path
import pandas as pd
import numpy as np

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data" / "gold"

def load_business_data():
    print("="*80)
    print("ROI & Revenue Analysis Engine")
    print("="*80)
    df = pd.read_parquet(DATA_DIR / "business_impact.parquet")
    print(f"Customers Loaded : {len(df)}")
    return df

def prepare_dataset(df):
    df=df.copy()
    for c in ["predicted_clv","probability","estimated_revenue_at_risk"]:
        df[c]=pd.to_numeric(df[c],errors="coerce").fillna(0)
    df["customer_value_tier"]=df["customer_value_tier"].astype(str).replace("nan","Bronze")
    return df

def assign_retention_strategy(df):
    mapping={
        "Platinum":("Dedicated Relationship Manager",0.08,0.90),
        "Gold":("Premium Retention Offer",0.06,0.80),
        "Silver":("Discount Campaign",0.04,0.70),
        "Bronze":("Email Campaign",0.02,0.55),
    }
    df=df.copy()
    df["retention_strategy"]=df["customer_value_tier"].map(lambda x:mapping.get(x,mapping["Bronze"])[0])
    df["retention_cost_rate"]=df["customer_value_tier"].map(lambda x:mapping.get(x,mapping["Bronze"])[1])
    df["success_rate"]=df["customer_value_tier"].map(lambda x:mapping.get(x,mapping["Bronze"])[2])
    return df

def calculate_roi_metrics(df):
    df=df.copy()
    df["retention_cost"]=(df["estimated_revenue_at_risk"]*df["retention_cost_rate"]).round(2)
    df["expected_revenue_recovery"]=(df["estimated_revenue_at_risk"]*df["success_rate"]).round(2)
    df["expected_profit"]=(df["expected_revenue_recovery"]-df["retention_cost"]).round(2)
    df["roi_percentage"]=np.where(df["retention_cost"]>0,(df["expected_profit"]/df["retention_cost"])*100,0).round(2)
    return df

def calculate_investment_priority(df):
    df=df.copy()
    max_clv=max(float(df["predicted_clv"].max()),1.0)
    df["investment_priority"]=(df["roi_percentage"]*0.4+((df["predicted_clv"]/max_clv)*100*0.3)+(df["probability"]*100*0.2)+(df["success_rate"]*100*0.1)).round(2)
    return df

def main():
    budget=float(input("Enter Budget: ₹"))
    df=load_business_data()
    df=prepare_dataset(df)
    df=assign_retention_strategy(df)
    df=calculate_roi_metrics(df)
    df=calculate_investment_priority(df)
    print(df[["customer_id","investment_priority"]].head())
    print("Budget:",budget)

if __name__=="__main__":
    main()
