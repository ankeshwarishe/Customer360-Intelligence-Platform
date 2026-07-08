"""
AI Executive Copilot Prompt Engine
Identifies business intent from natural language.
"""

from dataclasses import dataclass
from typing import List


@dataclass
class PromptIntent:
    name: str
    keywords: List[str]


class PromptEngine:

    def __init__(self):

        self.intents = [

            PromptIntent(
                "customer_lookup",
                [
                    "customer",
                    "profile",
                    "details",
                    "information",
                    "cust"
                ]
            ),

            PromptIntent(
                "churn_analysis",
                [
                    "churn",
                    "risk",
                    "leave",
                    "lost",
                    "retention"
                ]
            ),

            PromptIntent(
                "clv_analysis",
                [
                    "clv",
                    "lifetime",
                    "value",
                    "revenue"
                ]
            ),

            PromptIntent(
                "segmentation",
                [
                    "segment",
                    "cluster",
                    "group",
                    "hdbscan"
                ]
            ),

            PromptIntent(
                "recommendations",
                [
                    "recommend",
                    "suggest",
                    "next best action",
                    "offer"
                ]
            ),

            PromptIntent(
                "business_summary",
                [
                    "summary",
                    "executive",
                    "dashboard",
                    "overview",
                    "kpi"
                ]
            ),

            PromptIntent(
                "business_impact",
                [
                    "impact",
                    "roi",
                    "profit",
                    "business"
                ]
            )

        ]

    def classify(self, query: str) -> str:

        query = query.lower()

        scores = {}

        for intent in self.intents:

            score = 0

            for keyword in intent.keywords:

                if keyword in query:
                    score += 1

            scores[intent.name] = score

        best = max(scores, key=scores.get)

        if scores[best] == 0:
            return "general"

        return best