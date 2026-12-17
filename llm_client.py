
from prompts import build_prompt
from openrouter_client import extract_with_openrouter


def extract_with_llm(text: str) -> str:
    """
    Realiza a extração de dados exclusivamente pelo OpenRouter.
    """
    prompt = build_prompt(text)

    print("Tentando OpenRouter...")

    try:
        resposta = extract_with_openrouter(prompt)
        print("OpenRouter respondeu com sucesso.")
        return resposta

    except Exception as erro:
        print(f"[LLM] OpenRouter falhou: {erro}")
        raise
