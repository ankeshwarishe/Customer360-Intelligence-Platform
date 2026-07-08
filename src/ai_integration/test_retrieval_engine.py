from src.ai_integration.retrieval_engine import RetrievalEngine
engine = RetrievalEngine()

tests = [

    ("churn_analysis", "Show highest churn customers"),

    ("customer_lookup", "Explain customer CUST10015"),

    ("clv_analysis", "Top CLV customers"),

    ("business_summary", "Executive Summary")

]

for intent, question in tests:

    print("=" * 80)

    print(intent)

    result = engine.retrieve(intent, question)

    print(result.head())
