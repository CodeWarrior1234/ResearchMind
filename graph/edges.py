from graph.state import ResearchState
from core.config import settings

def route_critic(state: ResearchState):
    if state.retries > settings.NUM_RETRIES:
        return "end"
    if state.score > 7:
        return "end"
    else:
        return "rewrite"
    