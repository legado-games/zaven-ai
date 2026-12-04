
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from engine import ZavenEngine
from collections import OrderedDict
import uuid

app = FastAPI(
    title="ZAVEN AI",
    version="0.1.0"
)

# Apenas para desenvolvimento local.
# Antes de publicar, restringir aos domínios oficiais.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5500",
                   "http://127.0.0.1:5500"],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"]
)

engine = ZavenEngine()

# Memória temporária. Não é um banco de dados permanente.
sessions = OrderedDict()
MAX_SESSIONS = 1000
MAX_MESSAGES = 30


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    session_id: str = Field(min_length=1, max_length=80)


@app.get("/")
def home():
    return {
        "name": "ZAVEN AI",
        "version": engine.version,
        "status": "online"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/chat")
def chat(data: ChatRequest):
    session_id = data.session_id.strip()

    if not session_id:
        raise HTTPException(400, "Sessão inválida")

    history = sessions.get(session_id, [])

    response = engine.respond(
        data.message,
        history
    )

    history.append({
        "role": "user",
        "content": data.message
    })

    history.append({
        "role": "assistant",
        "content": response
    })

    sessions[session_id] = history[-MAX_MESSAGES:]
    sessions.move_to_end(session_id)

    while len(sessions) > MAX_SESSIONS:
        sessions.popitem(last=False)

    return {
        "name": "ZAVEN AI",
        "response": response,
        "session_id": session_id
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
