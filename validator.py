import re

from typing import Dict, Any, List


# =========================
# HELPERS (contrato de tipo)
# =========================

def safe_str(value: Any) -> str:
    """
    Normaliza um valor para representação textual.

    Valores nulos ou strings vazias são convertidos para "NA".
    Outros tipos são convertidos para string.
    """
    if value is None:
        return "NA"

    if isinstance(value, str):
        value = value.strip()
        return value if value else "NA"

    return str(value)


def safe_float(value: Any):
    """
    Normaliza um valor numérico para float.

    Valores ausentes, iguais a "NA" ou que não possam ser convertidos
    são representados como "NA". Strings com vírgula decimal são
    convertidas para o formato aceito pelo Python.

    Args:
        value: Valor a ser convertido.

    Returns:
        Um `float` quando a conversão é possível ou `"NA"` caso contrário.
    """
    if value is None or value == "NA":
        return "NA"

    try:
        # Trata valores numéricos representados com vírgula decimal.
        if isinstance(value, str):
            value = value.replace(",", ".").strip()

        return float(value)

    except:
        return "NA"


def safe_list(value: Any) -> list:
    """
    Garante que o valor utilizado como lista seja realmente uma lista.

    Valores de outros tipos são substituídos por uma lista vazia.
    """
    if isinstance(value, list):
        return value

    return []


# =========================
# VALIDATOR PRINCIPAL
# =========================

def validate_output(data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Normaliza e realiza validações básicas sobre os dados extraídos pela LLM.

    A função padroniza tipos, valores ausentes e a estrutura dos autos,
    além de realizar verificações simples de formato. As validações são
    estruturais e de sanidade; não constituem uma validação semântica
    completa das informações extraídas do processo.

    Args:
        data: Dicionário contendo os dados retornados pela LLM.

    Returns:
        Dicionário contendo:
            - `data`: dados normalizados;
            - `errors`: lista de erros de validação identificados.
    """
    errors: List[str] = []

    # =========================
    # 1. CAMPOS OBRIGATÓRIOS (STRING)
    # =========================

    required_string_fields = [
        "codigo_alerta",
        "plataforma_alerta",
        "numero_acao_fiscalizacao",
        "orgao_fiscalizador",
        "data_acao",
        "car",
        "fitofisionomia",
        "unidade_conservacao",
        "tipo_acao",
        "descricao",
        "autuado_nome",
        "autuado_cpf",
        "municipio",
    ]

    for field in required_string_fields:
        data[field] = safe_str(data.get(field))

    # =========================
    # 2. CAMPOS FLOAT
    # =========================

    float_fields = [
        "area_fora_rl_app",
        "area_rl",
        "area_app",
        "area_danificar",
        "area_arvores_isoladas",
    ]

    for field in float_fields:
        data[field] = safe_float(data.get(field))

    # =========================
    # 3. FITOFISIONOMIA (normalização leve)
    # =========================

    valid_fitofisio = {
        "cerrado",
        "savânica",
        "florestal",
        "mata atlântica"
    }

    if data["fitofisionomia"] not in valid_fitofisio:
        data["fitofisionomia"] = "NA"

    # =========================
    # 4. AUTOS (estrutura rígida)
    # =========================

    autos = safe_list(data.get("autos"))
    cleaned_autos = []

    for auto in autos:
        if not isinstance(auto, dict):
            continue

        cleaned_auto = {
            "numero": safe_str(auto.get("numero")),
            "local": safe_str(auto.get("local")),
            "tamanho": safe_float(auto.get("tamanho")),
            "Processo": safe_str(auto.get("Processo")),
            "embargo": safe_str(auto.get("embargo")),
        }

        cleaned_autos.append(cleaned_auto)

    data["autos"] = cleaned_autos

    # =========================
    # 5. VALIDAÇÃO DE SANIDADE (leve, sem regra de negócio)
    # =========================

    if data["data_acao"] != "NA":
        if not re.match(r"\d{2}/\d{2}/\d{4}", data["data_acao"]):
            errors.append("Data fora do padrão DD/MM/AAAA")

    return {
        "data": data,
        "errors": errors
    }