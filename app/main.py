import os
from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI

client = OpenAI(base_url=os.getenv("LLM_BASE_URL"), api_key=os.getenv("LLM_API_KEY"))
MODEL, PROMPT_V = os.getenv("LLM_MODEL"), "v1"
SYSTEM = open(f"prompts/system_{PROMPT_V}.txt", encoding="utf-8").read()

app = FastAPI()

class ChatIn(BaseModel):
    message: str

@app.get("/health")
def health():
    return {"status": "ok", "model": MODEL, "prompt": PROMPT_V}

@app.post("/chat")
def chat(body: ChatIn):
    msgs = [{"role": "system", "content": SYSTEM},
            {"role": "user", "content": body.message}]
    r = client.chat.completions.create(model=MODEL, temperature=0.2, messages=msgs)
    return {"answer": r.choices[0].message.content, "prompt_version": PROMPT_V}