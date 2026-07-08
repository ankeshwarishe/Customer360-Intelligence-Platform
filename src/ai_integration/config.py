"""
AI Executive Copilot Configuration
"""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data"

GOLD_DIR = DATA_DIR / "gold"

MASTER_DATA = GOLD_DIR / "customer360_master.parquet"

AI_PROFILE = GOLD_DIR / "customer360_ai_profile.parquet"

CHURN_DATA = GOLD_DIR / "catboost_churn_prediction.parquet"

CLV_DATA = GOLD_DIR / "xgboost_clv_prediction.parquet"

SEGMENT_DATA = GOLD_DIR / "hdbscan_customer_segments.parquet"

BUSINESS_RULES = GOLD_DIR / "customer_business_decisions.parquet"

RECOMMENDATIONS = GOLD_DIR / "customer_recommendations.parquet"

EXECUTIVE_INSIGHTS = GOLD_DIR / "executive_ai_insights.parquet"

EXECUTIVE_SUMMARY = GOLD_DIR / "executive_summary.parquet"

RISK_SUMMARY = GOLD_DIR / "executive_risk_summary.parquet"

BUSINESS_IMPACT = GOLD_DIR / "business_impact.parquet"

TOP_K_RESULTS = 20