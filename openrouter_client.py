import requests

from config import OPENROUTER_API_KEY


OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


def extract_with_openrouter(prompt: str) -> str:
    """
    Envia o prompt ao modelo configurado no OpenRouter e retorna sua resposta.

    Este módulo realiza somente a comunicação HTTP com o OpenRouter.
    A decisão de utilizar o OpenRouter como fallback é responsabilidade
    do `llm_client.py`.

    Args:
        prompt: Prompt contendo as instruções e o texto do processo.

    Returns:
        Conteúdo textual retornado pelo modelo.

    Raises:
        Exception: Se o OpenRouter retornar um código HTTP diferente de 200
            ou se a estrutura esperada da resposta não estiver disponível.
    """
    response = requests.post(
        OPENROUTER_URL,
        headers={
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost",
            "X-Title": "semad-automacao"
        },
        json={
            # Modelo utilizado como fallback. Pode ser alterado conforme
            # a disponibilidade e configuração do provedor.
            "model": "openai/gpt-4o-mini",
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "Você é um sistema de extração estruturada. "
                        "Responda apenas JSON."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0
        },
        timeout=60
    )

    if response.status_code != 200:
        raise Exception(
            f"OpenRouter error {response.status_code}: {response.text}"
        )

    data = response.json()

    return data["choices"][0]["message"]["content"]