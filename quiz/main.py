import os
import requests
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from quiz.schemas import ChatRequest

app = FastAPI()

# Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # You can restrict this later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



app.mount("/cwd/", StaticFiles(directory="static", html=True), name="static")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE_URL = "https://openrouter.ai/api/v1/chat/completions"



@app.post("/api/chat")
async def chat_with_Danik(request: ChatRequest):
    if not OPENROUTER_API_KEY:
        return {"error": "Missing OPENROUTER_API_KEY"}

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost:8000",
        "X-Title": "Chat with Danik"
    }

    data = {
        "model": "gpt-4o",
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": request.message}
        ],
    }

    response = requests.post(BASE_URL, headers=headers, json=data)

    if response.status_code != 200:
        return {"error": response.text}
    result = response.json()
    reply = result["choices"][0]["message"]["content"]
    return {"reply": reply}





