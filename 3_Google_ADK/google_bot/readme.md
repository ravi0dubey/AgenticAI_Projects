1. Create Virtual env -> 'python3 -m venv .venv'
2. Activate Virtual env -> source .venv/bin/activate
3. Install google adk -> pip install google-adk
4. Check adk version -> adk --version
5. Create agent for the project -> adk create google_bot
6. Get Gemini key -> Go to google play studio and create api key and paste it it .env folder
7. Run adk agent -> adk run google_bot
8. Run agent using web interface -> adk web
9. Run api service  ->  adk api_server
10. Replace google gemini model with open api models
    a. pip install litellm
    b. change model name -> model= LiteLlm(model="openai/gpt-4o")
    c. Go to https://platform.openai.com/api-keys and create openAi key and copy in .env folder
    