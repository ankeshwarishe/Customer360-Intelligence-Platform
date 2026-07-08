from src.ai_integration.executive_copilot import ExecutiveCopilot

copilot = ExecutiveCopilot()

questions = [

    "Show highest churn customers",

    "Give executive dashboard summary",

    "Show top customer lifetime value",

    "Explain customer CUST10001",

    "Show business impact",

    "Recommend next action"

]

for q in questions:

    print("=" * 80)

    print(q)

    print()

    print(copilot.ask(q))

    print()