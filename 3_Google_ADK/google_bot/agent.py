import os
from pathlib import Path
from dotenv import load_dotenv

from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm
from google.genai import types

# Get project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Explicitly locate .env
ENV_FILE = PROJECT_ROOT / ".env"

print(f"Loading environment file: {ENV_FILE}")
print(f"Environment file exists: {ENV_FILE.exists()}")

# Load environment variables
load_dotenv(dotenv_path=ENV_FILE, override=True)

# Validate API key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError(
        f"OPENAI_API_KEY not found. Check: {ENV_FILE}"
    )

print("OpenAI API key loaded successfully.")

root_agent = Agent(
    model=LiteLlm(
        model="openai/gpt-4o",
        api_key=OPENAI_API_KEY
    ),
    name="root_agent",
    description="A helpful assistant for user questions.",
    instruction="Answer user questions to the best of your knowledge.",
    generate_content_config=types.GenerateContentConfig(
        temperature=0.3,
        max_output_tokens=800,
    )
)
