# Google ADK – AI Agent Setup and Execution

This project demonstrates how to create, configure, and run AI agents using **Google Agent Development Kit (ADK)**. It also explains how to integrate OpenAI models using LiteLLM instead of the default Gemini models.

## 1. Prerequisites

Make sure you have the following installed:

- Python 3.10 or later
- pip (Python package manager)
- Google AI Studio API key (for Gemini models)
- OpenAI API key (if using OpenAI models)

Verify your Python installation:

```bash
python3 --version
pip --version
```

## 2. Create and Activate a Virtual Environment

Create a Python virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment:

**Linux / macOS:**
```bash
source .venv/bin/activate
```

**Windows:**
```bash
.venv\Scripts\activate
```

To deactivate the virtual environment:

```bash
deactivate
```

## 3. Install Google ADK

Install Google Agent Development Kit:

```bash
pip install google-adk
```

Verify the ADK installation:

```bash
adk --version
```

## 4. Create an AI Agent

Create a new Google ADK agent project:

```bash
adk create google_bot
```

This generates the initial agent project structure.

The project directory should look similar to:

```text
project/
│
├── .venv/
├── google_bot/
│   ├── __init__.py
│   ├── agent.py
│   └── .env
│
└── README.md
```

## 5. Configure Gemini API Key

To use Google's Gemini models:

1. Visit [Google AI Studio](https://aistudio.google.com/apikey).
2. Create an API key.
3. Copy the generated API key.
4. Add it to the `.env` file inside the `google_bot` directory.

Example `.env`:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

**Important:** Never commit your `.env` file or expose API keys in GitHub.

Add the following to your `.gitignore`:

```gitignore
.venv/
.env
__pycache__/
*.pyc
```

## 6. Run the Google ADK Agent

Google ADK provides multiple ways to execute and interact with your agent.

### Option 1: Run Agent in Terminal

```bash
adk run google_bot
```

This starts an interactive terminal session where you can communicate with your agent.

### Option 2: Run Agent Using Web Interface

```bash
adk web
```

This launches the ADK web interface, allowing you to interact with and test your agent through a browser.

### Option 3: Run Agent as an API Service

```bash
adk api_server
```

This starts the ADK API server, allowing external applications to interact with your agent through API endpoints.

## 7. Integrate OpenAI Models Using LiteLLM

Google ADK supports integration with other LLM providers through LiteLLM.

To replace the default Gemini model with an OpenAI model, follow these steps.

### Step 1: Install LiteLLM

```bash
pip install litellm
```

### Step 2: Generate an OpenAI API Key

1. Visit [OpenAI API Keys](https://platform.openai.com/api-keys).
2. Create a new secret API key.
3. Copy the generated key.

Add the key to the `google_bot/.env` file:

```env
OPENAI_API_KEY=your_openai_api_key
```

### Step 3: Update the Agent Configuration

Open `google_bot/agent.py` and import LiteLlm:

```python
from google.adk.models.lite_llm import LiteLlm
```

Replace the existing Gemini model configuration:

```python
model="gemini-2.5-flash"
```

With the OpenAI model:

```python
model=LiteLlm(model="openai/gpt-4o")
```

Example agent configuration:

```python
from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm

root_agent = Agent(
    name="google_bot",
    model=LiteLlm(model="openai/gpt-4o"),
    description="An AI agent powered by OpenAI",
    instruction="You are a helpful AI assistant."
)
```

**Note:** Ensure that your OpenAI API key is available in the environment where ADK runs.

## 8. Run the Agent with OpenAI

Once the configuration and API key are updated, execute the agent using any of the following commands:

```bash
# Terminal interface
adk run google_bot

# Web interface
adk web

# API server
adk api_server
```

Your Google ADK agent will now use OpenAI's GPT-4o model instead of Gemini.

## 9. Useful Commands – Quick Reference

| Task | Command |
|---|---|
| Create virtual environment | `python3 -m venv .venv` |
| Activate environment (Linux/macOS) | `source .venv/bin/activate` |
| Install Google ADK | `pip install google-adk` |
| Check ADK version | `adk --version` |
| Create agent | `adk create google_bot` |
| Run agent | `adk run google_bot` |
| Launch web interface | `adk web` |
| Start API server | `adk api_server` |
| Install LiteLLM | `pip install litellm` |
| Deactivate environment | `deactivate` |

## 10. Recommended Project Practices

- Always use a Python virtual environment.
- Store API keys in `.env` files.
- Never push API keys or credentials to GitHub.
- Add `.venv/`, `.env`, and Python cache files to `.gitignore`.
- Keep dependencies updated and maintain a `requirements.txt` file.

To generate a requirements file:

```bash
pip freeze > requirements.txt
```

To install dependencies from an existing requirements file:

```bash
pip install -r requirements.txt
```

---

## References

- [Google Agent Development Kit Documentation](https://google.github.io/adk-docs/)
- [Google AI Studio – API Keys](https://aistudio.google.com/apikey)
- [LiteLLM Documentation](https://docs.litellm.ai/)
- [OpenAI API Documentation](https://platform.openai.com/docs/)
- [OpenAI API Keys](https://platform.openai.com/api-keys)

---

**Technology Stack:** Python | Google ADK | Gemini | LiteLLM | OpenAI GPT-4o