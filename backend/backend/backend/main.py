
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from engine import ZavenEngine

app = FastAPI(
    title="ZAVEN AI",
    description="Backend experimental da ZAVEN AI",
    version="0.1"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"]
)

ai = ZavenEngine()


class ChatRequest(BaseModel):
    message: str
    session_id: str


@app.get("/")
def home():
    return {
        "name": "ZAVEN AI",
        "status": "online",
        "version": "0.1"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/chat")
def chat(request: ChatRequest):
    message = request.message.strip()

    if not message:
        raise HTTPException(
            status_code=400,
            detail="A mensagem não pode estar vazia."
        )

    if len(message) > 4000:
        raise HTTPException(
            status_code=400,
            detail="A mensagem é muito grande."
        )

    answer = ai.respond(message)

    return {
        "response": answer,
        "session_id": request.session_id
    }
