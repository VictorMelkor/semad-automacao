import os
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEYS = []

for i in range(1, 5):
    chave = os.getenv(f"OPENROUTER_API_KEY_{i}")

    if chave and chave.strip():
        OPENROUTER_API_KEYS.append(chave.strip())

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

GEMINI_MODELS = [
    "gemini-2.5-flash",
    "gemini-2.0-flash",
]