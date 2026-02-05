
from fastapi import FastAPI
from agent import weather_agent

app = FastAPI(title="Agentic Weather Bot")

@app.post("/chat")
def chat(payload: dict):
    question = payload.get("question")
    return {"answer": weather_agent(question)}
