import requests

from config import OPENROUTER_API_KEYS


OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


def extract_with_openrouter(prompt: str) -> str:

    if not OPENROUTER_API_KEYS:
        raise RuntimeError("Nenhuma chave do OpenRouter foi encontrada.")

    erros = []

    for indice, api_key in enumerate(OPENROUTER_API_KEYS, start=1):

        print(f"Tentando OpenRouter com a chave {indice} de {len(OPENROUTER_API_KEYS)}...")

        try:
            response = requests.post(
                OPENROUTER_URL,
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                    "HTTP-Referer": "http://localhost",
                    "X-Title": "semad-automacao"
                },
                json={
                    "model": "openai/gpt-4o-mini",
                    "messages": [
                        {
                            "role": "system",
                            "content": "Você é um sistema de extração estruturada. Responda apenas JSON."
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
                erro = f"Chave {indice}: HTTP {response.status_code}: {response.text}"
                erros.append(erro)

                print(f"Falha na chave {indice}: HTTP {response.status_code}")
                continue

            data = response.json()
            conteudo = data["choices"][0]["message"]["content"]

            if not conteudo:
                raise ValueError("Resposta vazia do OpenRouter.")

            print(f"Sucesso com a chave {indice}!")
            return conteudo

        except (requests.RequestException, ValueError, KeyError, IndexError, TypeError) as erro:
            erros.append(f"Chave {indice}: {erro}")
            print(f"Erro na chave {indice}: {erro}")

    raise RuntimeError(
        "Todas as quatro chaves falharam:\n" + "\n".join(erros)
    )