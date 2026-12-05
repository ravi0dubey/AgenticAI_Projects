import os
from pathlib import Path
from dotenv import load_dotenv
from google.adk.agents.llm_agent import Agent
from google.adk.tools.langchain_tool import LangchainTool
from langchain_tavily import TavilySearch

# Get project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Explicitly locate .env
ENV_FILE = PROJECT_ROOT / ".env"

print(f"Loading environment file: {ENV_FILE}")
print(f"Environment file exists: {ENV_FILE.exists()}")

# Load environment variables
load_dotenv(dotenv_path=ENV_FILE, override=True)

# Validate API key
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

if not TAVILY_API_KEY:
    raise ValueError(
        f"TAVILY_API_KEY not found. Check: {ENV_FILE}"
    )

print("TAVILY API key loaded successfully.")

# 1. Create the LangChain Tavily tool
tavily_search = TavilySearch(max_results=5,topic="general",)

# 2. Wrap it so ADK can use it
tavily_tool = LangchainTool(tool=tavily_search)

# 3. Give it to the agent like any other tool

root_agent = Agent(
    model='gemini-3.5-flash',
    name='tavily_search_agents',
    description='A helpful assistant that can search the web.',
    instruction=(
        'Answer user questions accurately.'
        "Use the Tavily search tool when you need current inrformation or to verify the facts"
),
tools=[tavily_tool]
)