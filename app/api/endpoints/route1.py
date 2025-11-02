from fastapi import APIRouter
from pydantic import BaseModel
import ollama
import os

router = APIRouter(prefix="/ollama", tags=["test"])
model = "llama3.2:latest"

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://ollama:11434")

class ChatRequest(BaseModel):
    message: str


@router.post("/chat", summary="Envoyer un message à Ollama")
async def chat_with_ai(body: ChatRequest):
    """
    Envoie un message à un modèle llama en local et il retourne la reponse générée
    """
    client = ollama.Client(host=OLLAMA_HOST)
    res = client.chat(model=model, messages=[
        {"role": "user", "content": body.message}
    ])
    return {"response": res["message"]["content"]}




