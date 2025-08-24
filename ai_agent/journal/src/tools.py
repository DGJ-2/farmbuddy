import datetime

from dotenv import load_dotenv

from langchain.agents import tool
from langchain_tavily import TavilySearch

from src.classes import AgentResponse

load_dotenv()

search_tool = TavilySearch(max_results=3)

@tool
def get_system_time(format: str = "%Y-%m-%d %H:%M:%S"):
    """ Returns the current date and time in the specified format """
    current_time = datetime.datetime.now()
    formatted_time = current_time.strftime(format)
    return formatted_time

TOOLS = [
    search_tool,
    get_system_time,
]
