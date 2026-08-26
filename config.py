import os

from dotenv import load_dotenv


load_dotenv()


# Credenciais carregadas das variáveis de ambiente.
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")


# Modelos utilizados pelo processamento baseado em LLM.
GEMINI_MODELS = [
    "gemini-2.5-flash",
    "gemini-2.0-flash",
]