from src.ai_integration.prompt_engine import PromptEngine

engine = PromptEngine()

questions = [

    "Show highest churn customers",

    "Explain customer CUST104",

    "Which segment generates highest revenue?",

    "Give executive dashboard summary",

    "Show ROI",

    "Recommend next action"

]

for q in questions:

    print(q)

    print("->", engine.classify(q))

    print("-" * 50)