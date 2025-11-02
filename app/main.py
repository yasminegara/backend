# --- Imports ---
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import ollama

# importer les routeurs
from app.api.endpoints.route1 import router 

# --- Initialisation de l'app ---
app = FastAPI(
    title="Ollama Chat API",
    description="API backend pour interagir avec Ollama depuis le front React",
    version="1.0.0"
)

# --- Autorisation du front (CORS) ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # ton front React
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# inclure les routeurs 

app.include_router(router)


