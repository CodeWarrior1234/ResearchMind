from langgraph.graph import StateGraph, START, END
from graph.state import ResearchState
from graph.nodes import researcher, writer, critiquer
from graph.edges import route_critic

builder = StateGraph(ResearchState)
builder.add_node("Researcher", researcher)
builder.add_node("Writer", writer)
builder.add_node("Critic", critiquer)
builder.add_edge(START, "Researcher")
builder.add_edge("Researcher", "Writer")
builder.add_edge("Writer", "Critic")
builder.add_conditional_edges("Critic", 
        route_critic, {
        "rewrite": "Writer",
        "end": END
    })

ResearchAgent = builder.compile()
# inp = ResearchState(query = "Latest advancements in Agentic AI", score = 0, 
#                     research_notes = "", retries = 0, critic = [], strengths = [], draft = "")
# output = ResearchAgent.invoke(inp)

# print(output)