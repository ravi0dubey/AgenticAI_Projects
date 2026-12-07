import os
from pathlib import Path
from dotenv import load_dotenv

from datetime import datetime
from zoneinfo import ZoneInfo,ZoneInfoNotFoundError
from google.adk.agents.llm_agent import Agent
from google.adk.code_executors import BuiltInCodeExecutor
from google.adk.tools import google_search
from google.adk.tools.langchain_tool import LangchainTool
from google.genai import types
from langchain_tavily import TavilySearch

MODEL='gemini-3.5-flash'


# Get project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Explicitly locate .env
ENV_FILE = PROJECT_ROOT / ".env"

print(f"Loading environment file: {ENV_FILE}")
print(f"Environment file exists: {ENV_FILE.exists()}")

# Load environment variables
load_dotenv(dotenv_path=ENV_FILE, override=True)


# 1. Create Custom Function tool
def get_current_time(timezone: str)->dict:
    """
    get the current date and time in a given time zone.
    Use this whenever the user ask what time or date it is somewhere.

    Args:
        timezone: An IANA timezone name, e.g. "Asia/Kolkata",
        "America/New_York" or "Europe/London".

    Returns:
        A dict with "status" ("success" or "error"). On Success it also has
        "timezone", "date", "time" and "weekday". On error it has "error_message".
    """
    try:
        now = datetime.now(ZoneInfo(timezone))
    except ZoneInfoNotFoundError:
        return{
            "status": "error",
            "error_message": f"Unknown time zone '{timezone}'. Use an IANA name like 'Asia/Kolkata'."
        }
    return{
        "status": "success",
        "timezone": timezone,
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%H:%M"),
        "weekday": now.strftime("%A"),
    }

# 2. Create Third-party tool: LangChain's Tavily search, wrapped for ADK
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
if not TAVILY_API_KEY:
    raise ValueError(
        f"TAVILY_API_KEY not found. Check: {ENV_FILE}"
    )
print("TAVILY API key loaded successfully.")
tavily_tool = LangchainTool(tool=TavilySearch(max_results=5,topic="general",))





root_agent = Agent(

    name='combined_tool_agent',
    model = MODEL,
    description=(
        "A helpful assistant that can search the web, run Python code "
        "and tell the time anywhere."
    ),
    instruction=(
         "Answer user questions accurately.\n"
        "- Use Google Search for current information and quick fact checks.\n"
        "- Use the Tavily search tool when you need more detailed results, "
        "multiple sources, or when Google Search did not give enough.\n"
        "- Write and run Python code for calculations or data analysis.\n"
        "- Use get_current_time whenever the user asks for the time or date "
        "somewhere. Never guess the current time.\n"
        "Cite sources when you use search results."
    ),
    # tools have below listed calls
    # google_search -> built-in
    # tavily_tool -> third party tool
    # get_current_time -> custom function tool
    tools=[google_search, tavily_tool, get_current_time], 
    code_executor=BuiltInCodeExecutor(),# code execution goes here and not in tools
    generate_content_config=types.GenerateContentConfig(
        tool_config=types.ToolConfig(include_server_side_tool_invocations=True),
    )    
)