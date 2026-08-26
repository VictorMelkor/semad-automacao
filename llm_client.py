import time
import json
import re

from config import GEMINI_MODELS
from gemini_client import extract_with_gemini
from prompts import build_prompt
from openrouter_client import extract_with_openrouter


def _short_error(modelo: str, erro: Exception) -> str:
    """
    Converte erros comuns dos provedores de LLM em mensagens resumidas
    para exibição no terminal.

    Args:
        modelo: Identificação do modelo ou provedor que apresentou o erro.
        erro: Exceção gerada durante a tentativa de processamento.

    Returns:
        Mensagem resumida identificando o tipo de falha.
    """
    msg = str(erro)

    if "429" in msg:
        return f"{modelo} → QUOTA EXCEDIDA (429)"

    if "503" in msg:
        return f"{modelo} → SERVIDOR INDISPONÍVEL (503)"

    if "404" in msg:
        return f"{modelo} → ENDPOINT INVÁLIDO (404)"

    return f"{modelo} → ERRO DESCONHECIDO"


def _extract_json(raw: str) -> dict:
    """
    Extrai um objeto JSON de uma resposta textual da LLM.

    Funciona como mecanismo auxiliar de recuperação caso um provedor
    retorne texto contendo um objeto JSON em vez de fornecer diretamente
    a estrutura esperada.

    Args:
        raw: Resposta recebida da LLM.

    Returns:
        Dicionário resultante do JSON encontrado na resposta.

    Raises:
        Exception: Se a resposta for nula, possuir tipo inesperado ou
            não contiver um objeto JSON.
        json.JSONDecodeError: Se o trecho encontrado não for um JSON válido.
    """
    if raw is None:
        raise Exception("LLM retornou None")

    if isinstance(raw, dict):
        return raw

    if not isinstance(raw, str):
        raise Exception(f"Tipo inválido vindo da LLM: {type(raw)}")

    match = re.search(r"\{.*\}", raw, re.S)

    if not match:
        raise Exception("Resposta da LLM não contém JSON válido")

    return json.loads(match.group())


def extract_with_llm(text: str) -> str:
    """
    Orquestra as tentativas de extração utilizando os provedores de LLM.

    O texto recebido é incorporado ao prompt e enviado inicialmente aos
    modelos Gemini definidos em `GEMINI_MODELS`. Caso todos os modelos
    Gemini falhem, a função realiza uma tentativa através do OpenRouter.

    As falhas de um modelo Gemini não interrompem o processamento:
    o próximo modelo é tentado após uma pequena pausa. Se todos os
    provedores falharem, uma exceção é lançada com informações sobre
    o último erro ocorrido.

    Args:
        text: Texto extraído do processo ambiental.

    Returns:
        Resposta retornada pelo provedor de LLM utilizado com sucesso.

    Raises:
        Exception: Quando nenhum dos modelos ou provedores disponíveis
            consegue processar a solicitação.
    """
    prompt = build_prompt(text)
    ultimo_erro = None

    # =========================
    # 1. GEMINI (fallback por modelo)
    # =========================

    for modelo in GEMINI_MODELS:
        try:
            print(f"Tentando Gemini: {modelo}")

            resposta = extract_with_gemini(prompt, modelo)

            return resposta

        except Exception as erro:
            ultimo_erro = erro

            print(f"[LLM] {_short_error(modelo, erro)}")

            time.sleep(1)

    # =========================
    # 2. OPENROUTER
    # =========================

    try:
        print("Tentando OpenRouter")

        resposta = extract_with_openrouter(prompt)

        return resposta

    except Exception as erro:
        ultimo_erro = erro

        print("[LLM] OpenRouter → FALHA")
        print(f"[LLM] {_short_error('OpenRouter', erro)}")

    # =========================
    # FALHA TOTAL
    # =========================

    raise Exception(
        f"Nenhum provedor respondeu.\nÚltimo erro:\n{ultimo_erro}"
    )