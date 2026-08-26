from jinja2 import Environment, FileSystemLoader

import os


env = Environment(loader=FileSystemLoader("templates"))


def format_br(value):
    """
    Formata valores numéricos para representação decimal no padrão brasileiro.

    Valores ausentes ou iguais a "NA" são mantidos como "NA". Valores
    numéricos são apresentados com quatro casas decimais e vírgula como
    separador decimal.

    Args:
        value: Valor que será formatado.

    Returns:
        Valor formatado para apresentação ou o próprio valor quando
        não for possível realizar a conversão numérica.
    """
    if value is None or value == "NA":
        return "NA"

    try:
        return f"{float(value):.4f}".replace(".", ",")
    except:
        return value


env.filters["br_number"] = format_br


def render_html(data: dict) -> str:
    """
    Renderiza os dados estruturados utilizando o template HTML do sistema.

    O template `relatorio.html` é carregado a partir do diretório
    `templates` e recebe os dados extraídos como contexto para
    preenchimento do documento.

    Args:
        data: Dicionário com os dados validados do processo.

    Returns:
        Conteúdo HTML renderizado.
    """
    template = env.get_template("relatorio.html")

    return template.render(**data)