from graph.graph import ResearchAgent
from graph.state import create_initial_state

query = "Latest advancements in Deep Learning"

response = ResearchAgent.invoke(create_initial_state(query = query))
print(response["draft"])