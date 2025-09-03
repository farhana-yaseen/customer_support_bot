
from agents import Agent
from configuration.config import MODEL
from my_agents.bot_agent import botAgent
from my_agents.human_agent import humanAgent


triage_agent = Agent(
    name = "Triage Agent",
    instructions = "You are helpfull assiatnt handoff the request to the correct agent accoriding to the query",
    model = MODEL,
    handoffs = [botAgent, humanAgent],
)