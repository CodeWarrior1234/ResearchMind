from langchain_tavily import TavilySearch
from core.config import settings
from langchain.tools import tool

search_tool = TavilySearch(max_results = 2, tavily_api_key = settings.TAVILY_API_KEY.get_secret_value())

@tool
def web_search(query: str) -> str:
    """Search the web to retrieve relevant information about a query/topic"""

    results = search_tool.invoke(query)

    return results