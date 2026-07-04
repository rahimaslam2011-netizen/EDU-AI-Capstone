import os
import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

# Enable CORS for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load API keys from external file
API_KEYS = {}
if os.path.exists("api_keys.txt"):
    with open("api_keys.txt", "r") as f:
        for line in f:
            if "=" in line:
                key_name, key_val = line.strip().split("=", 1)
                API_KEYS[key_name.strip().upper()] = key_val.strip()

class QueryRequest(BaseModel):
    name: str
    email: str
    mode: str
    syllabus: str
    language: str
    text: str

def get_ai_response(role, instruction, provider="GEMINI"):
    # Select key based on provider
    api_key = API_KEYS.get(provider.upper())
    if not api_key:
        raise HTTPException(status_code=500, detail=f"{provider} key not found in api_keys.txt")
    
    # Logic for Gemini (modify similarly if adding Claude/GPT endpoints)
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={api_key}"
    payload = {
        "contents": [{"parts": [{"text": instruction}]}],
        "systemInstruction": {"parts": [{"text": role}]}
    }
    response = requests.post(url, json=payload)
    return response.json()["candidates"][0]["content"]["parts"][0]["text"]

@app.post("/api/process")
async def process(data: QueryRequest):
    # Strict Persona Guardrails
    if data.mode == "theory":
        role = f"You are a strict examiner for {data.syllabus}. Generate only the question."
        result = get_ai_response(role, f"Topic: {data.text}", "GEMINI")
    elif data.mode == "mcq":
        role = f"You are an MCQ designer for {data.syllabus}. Output 4 options and the answer key only."
        result = get_ai_response(role, f"Topic: {data.text}", "GEMINI")
    else: # Lesson Mode
        role = f"You are a lecturer for {data.syllabus}. Be concise, no fluff."
        result = get_ai_response(role, f"Topic: {data.text}", "GEMINI")
    
    return {"result": result}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)