import json
import re


def parse_llm_output(raw: str) -> dict:
    """
    Converte a resposta da LLM em um dicionário Python.

    A função aceita diretamente um dicionário ou, quando recebe texto,
    procura o primeiro trecho delimitado por chaves que possa representar
    um objeto JSON e o converte para `dict`.

    Args:
        raw: Resposta retornada pela LLM, normalmente em formato textual.

    Returns:
        Dicionário resultante da resposta da LLM.

    Raises:
        Exception: Se a resposta for `None`, possuir tipo inesperado ou
            não contiver um objeto JSON.
        json.JSONDecodeError: Se o trecho encontrado entre chaves não
            puder ser interpretado como JSON válido.
    """
    if raw is None:
        raise Exception("LLM retornou None")

    if isinstance(raw, dict):
        return raw

    if not isinstance(raw, str):
        raise Exception(f"Tipo inválido: {type(raw)}")

    match = re.search(r"\{.*\}", raw, re.S)

    if not match:
        raise Exception("Resposta da LLM não contém JSON válido")

    return json.loads(match.group())