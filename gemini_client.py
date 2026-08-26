from google import genai

from config import GEMINI_API_KEY


client = genai.Client(api_key=GEMINI_API_KEY)


def extract_with_gemini(text: str, model: str) -> str:
    """
    Envia o prompt para o modelo Gemini informado e retorna sua resposta.

    Este módulo realiza somente a chamada à API. A seleção de modelos,
    tratamento de falhas e estratégia de fallback são responsabilidade
    do `llm_client.py`.

    Args:
        text: Prompt a ser enviado ao modelo.
        model: Identificador do modelo Gemini utilizado na requisição.

    Returns:
        Texto retornado pelo modelo Gemini.

    Raises:
        Exception: Exceções geradas pelo cliente da API Gemini são
            propagadas para o chamador.
    """
    response = client.models.generate_content(
        model=model,
        contents=text
    )

    return response.text