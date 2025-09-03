
from agents import Agent, ModelSettings
from configuration.config import MODEL
from tools.function_tool import get_order_status



botAgent = Agent(
    name = "Customer Support Bot",
        instructions="""
        You are a helpful customer support assistant. You can:
        - Answer basic FAQs
        - Look up order status
        Always keep the tone helpful and friendly.
    """,
    model = MODEL,
    tools = [get_order_status],
    tool_use_behavior=ModelSettings(tool_choice = "required")
    
)
