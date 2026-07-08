from src.ai_integration.llm_service import LLMService

llm = LLMService()

response = llm.ask(
    """
    Executive Dashboard

    Revenue : 12.5M

    Churn Rate : 8.1%

    CLV : 24800

    Give business recommendations.
    """
)

print(response)