
from agents import Runner, set_tracing_disabled
from my_agents.triage_agent import triage_agent

set_tracing_disabled(True)


result = Runner.run_sync(starting_agent = triage_agent, input = "what is the status of my order my order no. 10001")
print(result.final_output)
