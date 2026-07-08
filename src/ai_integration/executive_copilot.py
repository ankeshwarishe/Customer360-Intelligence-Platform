"""
AI Executive Copilot
Enterprise Orchestrator
"""

import pandas as pd

from src.ai_integration.data_loader import GoldDataLoader
from src.ai_integration.prompt_engine import PromptEngine
from src.ai_integration.llm_service import LLMService


class ExecutiveCopilot:

    def __init__(self):

        self.loader = GoldDataLoader()
        self.loader.load_all()

        self.prompt_engine = PromptEngine()

        self.llm = LLMService()

    def ask(self, question: str) -> str:

        intent = self.prompt_engine.classify(question)

        context = self._build_context(intent, question)

        prompt = f"""
AI Executive Copilot

Business Intent:
{intent}

Business Context:

{context}

Executive Question:

{question}

Provide a concise executive-level business answer.
"""

        return self.llm.ask(prompt)

    def _build_context(self, intent: str, question: str):

        if intent == "business_summary":

            summary = self.loader.get("summary")

            return summary.head(10).to_string(index=False)

        if intent == "churn_analysis":

            churn = self.loader.get("churn")

            top = churn.sort_values(
                by="churn_probability",
                ascending=False
            ).head(20)

            return top.to_string(index=False)

        if intent == "clv_analysis":

            clv = self.loader.get("clv")

            top = clv.sort_values(
                by="predicted_clv",
                ascending=False
            ).head(20)

            return top.to_string(index=False)

        if intent == "segmentation":

            seg = self.loader.get("segment")

            return seg.head(20).to_string(index=False)

        if intent == "recommendations":

            rec = self.loader.get("recommendations")

            return rec.head(20).to_string(index=False)

        if intent == "business_impact":

            impact = self.loader.get("impact")

            return impact.to_string(index=False)

        if intent == "customer_lookup":

            master = self.loader.get("master")

            customer = master.head(10)

            return customer.to_string(index=False)

        return "No specific business context available."