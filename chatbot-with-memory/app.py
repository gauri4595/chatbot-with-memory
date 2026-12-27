from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from pathlib import Path
import json, re

app = FastAPI(title="Chatbot with Memory")
BASE = Path(__file__).parent

@app.get("/health")
def health(): return {"ok": True, "app": "Chatbot with Memory"}

class Message(BaseModel): message: str
history=[]; facts=[]
@app.get("/api/memory")
def memory(): return {"facts": facts[-8:], "turns": len(history)}
@app.post("/api/chat")
def chat(data: Message):
    text=data.message.strip(); history.append({"role":"user","text":text})
    for pat in [r"\bmy name is ([^,.!?]+)", r"\bi like ([^,.!?]+)", r"\bi am learning ([^,.!?]+)"]:
        m=re.search(pat,text,re.I)
        if m:
            fact=m.group(0).strip().capitalize()
            if fact not in facts: facts.append(fact)
    if len(history)>40: del history[:-40]
    reply=("I'll remember that: "+facts[-1] if facts and facts[-1].lower() in text.lower() else "I have your recent conversation in context. What would you like to explore next?")
    history.append({"role":"assistant","text":reply})
    return {"reply":reply,"memory":facts[-8:]}

app.mount("/", StaticFiles(directory=BASE / "static", html=True), name="static")
