"""
AI Executive Copilot Retrieval Engine
Retrieves relevant business data before LLM generation.
"""

import re
import pandas as pd

from src.ai_integration.data_loader import GoldDataLoader


class RetrievalEngine:

    def __init__(self):
        self.loader = GoldDataLoader()
        self.loader.load_all()

    @staticmethod
    def _find_customer_id(question: str):

        match = re.search(r"(CUST\d+)", question.upper())

        if match:
            return match.group()

        return None

    @staticmethod
    def _find_column(df: pd.DataFrame, candidates: list):

        for column in candidates:
            if column in df.columns:
                return column

        return None

    def retrieve(self, intent: str, question: str):

        customer_id = self._find_customer_id(question)

        # -----------------------------
        # Customer Lookup
        # -----------------------------
        if intent == "customer_lookup" and customer_id:

            df = self.loader.get("master")

            if "customer_id" not in df.columns:
                return pd.DataFrame()

            return df[df["customer_id"] == customer_id]

        # -----------------------------
        # Churn Analysis
        # -----------------------------
        if intent == "churn_analysis":

            df = self.loader.get("churn")

            probability_column = self._find_column(
                df,
                [
                    "probability",
                    "churn_probability",
                    "prediction_probability",
                    "risk_score",
                    "score",
                ],
            )

            if probability_column is None:
                raise ValueError(
                    f"No probability column found.\nAvailable columns: {list(df.columns)}"
                )

            return (
                df.sort_values(
                    by=probability_column,
                    ascending=False
                )
                .head(20)
                .reset_index(drop=True)
            )

        # -----------------------------
        # CLV Analysis
        # -----------------------------
        if intent == "clv_analysis":

            df = self.loader.get("clv")

            clv_column = self._find_column(
                df,
                [
                    "predicted_clv",
                    "clv",
                    "predicted_value",
                    "customer_lifetime_value",
                    "lifetime_value",
                ],
            )

            if clv_column is None:
                raise ValueError(
                    f"No CLV column found.\nAvailable columns: {list(df.columns)}"
                )

            return (
                df.sort_values(
                    by=clv_column,
                    ascending=False
                )
                .head(20)
                .reset_index(drop=True)
            )

        # -----------------------------
        # Segmentation
        # -----------------------------
        if intent == "segmentation":
            return self.loader.get("segment")

        # -----------------------------
        # Executive Summary
        # -----------------------------
        if intent == "business_summary":
            return self.loader.get("summary")

        # -----------------------------
        # Recommendations
        # -----------------------------
        if intent == "recommendations":
            return self.loader.get("recommendations")

        # -----------------------------
        # Business Impact
        # -----------------------------
        if intent == "business_impact":
            return self.loader.get("impact")

        return pd.DataFrame()