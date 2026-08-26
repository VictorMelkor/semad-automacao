import re


def clean_text(text: str) -> str:
    """
    Normaliza o texto extraído do PDF antes das etapas de processamento.

    A limpeza padroniza as quebras de linha, reduz espaços consecutivos,
    elimina excesso de linhas vazias e remove espaços no início e no final
    de cada linha.

    Args:
        text: Texto a ser normalizado.

    Returns:
        Texto limpo e com formatação de espaços e linhas padronizada.
    """
    # Normaliza diferentes representações de quebra de linha.
    text = text.replace("\r", "\n")

    # Remove múltiplos espaços e tabulações consecutivos.
    text = re.sub(r"[ \t]+", " ", text)

    # Reduz sequências muito longas de linhas vazias.
    text = re.sub(r"\n{3,}", "\n\n", text)

    # Remove espaços no início e no final de cada linha.
    lines = [line.strip() for line in text.split("\n")]

    # Remove linhas completamente vazias.
    cleaned = "\n".join([l for l in lines if l != ""])

    return cleaned