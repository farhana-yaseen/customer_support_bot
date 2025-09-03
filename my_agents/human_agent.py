
from agents import Agent
from configuration.config import MODEL



humanAgent = Agent(
    name = "Human Agent",
    instructions="You are a human support representative. Handle complex or negative queries passed from BotAgent.",
    model = MODEL,
        
)
