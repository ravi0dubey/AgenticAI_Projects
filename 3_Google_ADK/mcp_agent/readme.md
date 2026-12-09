
# Google MCP – AI Agent Setup and Execution

This project demonstrates how to create, configure, and run AI agents using **Google Agent Development Kit (ADK)**. It also explains how to integrate OpenAI models using LiteLLM instead of the default Gemini models.

## 1. Prerequisites

Make sure you have the following installed:

- Python 3.10 or later
- pip (Python package manager)
- nodejs installed 
- Install google-adk mcp
- Install mcp
- Google AI Studio API key (for Gemini models)
- Generate GITHUB_Token and copy it in .env folder

Verify your Python installation:

```bash
python3 --version
pip --version
node -v
nmp -v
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

## 3. Install Google ADK MCP

Install Google Agent Development Kit:

```bash
pip install "google-adk[mcp]
```

Verify the ADK installation:

```bash
adk --version
```
## 4. Install MCP

Install MCP

```bash
pip install mcp
```

Verify the ADK installation:

```bash
adk --version
```

## 5. Install nodejs

Install Google Agent Development Kit:

```bash
sudo install nodejs
```

Verify the ADK installation:

```bash
adk --version
```

## 5. Run the MCP agent

We can check what all tool access does the agent has:
It should show tools related to file systems and the Github. 
![alt text](<Screenshot From 2026-12-09 07-39-41.png>)

We can check which repos under my github account has maximum commit:
![alt text](<Screenshot From 2026-12-09 07-41-37.png>)
