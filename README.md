
# Agentic AI Weather Chatbot (Python Backend)

## Features
- Natural language weather questions
- Agent-based reasoning
- Uses OpenWeatherMap API
- FastAPI backend

## Setup
```bash
pip install fastapi uvicorn requests python-dotenv
```

Create a `.env` file:
```
OPENWEATHER_API_KEY=your_api_key_here
```

Run:
```bash
uvicorn main:app --reload
```

API:
POST /chat
{ "question": "What is the weather in Chennai today?" }
