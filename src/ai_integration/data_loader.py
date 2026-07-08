"""
AI Executive Copilot Data Loader
Loads and caches Gold Layer datasets.
"""

from pathlib import Path

import pandas as pd

from src.ai_integration.config import (
    MASTER_DATA,
    AI_PROFILE,
    CHURN_DATA,
    CLV_DATA,
    SEGMENT_DATA,
    BUSINESS_RULES,
    RECOMMENDATIONS,
    EXECUTIVE_INSIGHTS,
    EXECUTIVE_SUMMARY,
    RISK_SUMMARY,
    BUSINESS_IMPACT,
)


class GoldDataLoader:
    """
    Loads Gold Layer datasets once and serves them
    throughout the Executive Copilot.
    """

    def __init__(self):
        self.datasets = {}

    @staticmethod
    def _load_parquet(path: Path) -> pd.DataFrame:
        if not path.exists():
            raise FileNotFoundError(f"Dataset not found:\n{path}")

        return pd.read_parquet(path)

    def load_all(self):

        self.datasets["master"] = self._load_parquet(MASTER_DATA)
        self.datasets["profile"] = self._load_parquet(AI_PROFILE)
        self.datasets["churn"] = self._load_parquet(CHURN_DATA)
        self.datasets["clv"] = self._load_parquet(CLV_DATA)
        self.datasets["segment"] = self._load_parquet(SEGMENT_DATA)
        self.datasets["rules"] = self._load_parquet(BUSINESS_RULES)
        self.datasets["recommendations"] = self._load_parquet(RECOMMENDATIONS)
        self.datasets["insights"] = self._load_parquet(EXECUTIVE_INSIGHTS)
        self.datasets["summary"] = self._load_parquet(EXECUTIVE_SUMMARY)
        self.datasets["risk"] = self._load_parquet(RISK_SUMMARY)
        self.datasets["impact"] = self._load_parquet(BUSINESS_IMPACT)

        return self.datasets

    def get(self, name: str) -> pd.DataFrame:

        if name not in self.datasets:
            raise KeyError(f"{name} has not been loaded.")

        return self.datasets[name]

    def list_loaded(self):

        return list(self.datasets.keys())