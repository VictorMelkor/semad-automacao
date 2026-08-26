from bs4 import BeautifulSoup

import json
import re


HTML_FILE = (
    "dados/Lista das Promotorias de Justiça - Ministério Público de Goiás.html"
)

OUTPUT_JSON = "dados/promotorias.json"


def limpar(texto):
    """
    Normaliza espaços em um texto extraído do HTML.

    Args:
        texto: Texto que será normalizado.

    Returns:
        Texto sem espaços excedentes e sem espaços nas extremidades.
    """
    return re.sub(r"\s+", " ", texto).strip()


def build_database():
    """
    Constrói o arquivo JSON de Promotorias de Justiça a partir de um HTML.

    O HTML de origem é analisado por comarca. Para cada comarca são
    identificados os municípios relacionados e as Promotorias de Justiça,
    incluindo nome, titular e atribuição. Os dados estruturados são
    armazenados em `dados/promotorias.json`.
    """
    with open(HTML_FILE, "r", encoding="utf-8") as f:
        html = f.read()

    soup = BeautifulSoup(html, "html.parser")
    resultado = []

    comarcas = soup.find_all("div", class_="comarca")

    print(f"Comarcas encontradas: {len(comarcas)}")

    for comarca_div in comarcas:
        h2 = comarca_div.find("h2")

        if not h2:
            continue

        comarca_texto = limpar(h2.get_text())

        match = re.search(
            r"Comarca:\s*(.*?)\s*\(",
            comarca_texto
        )

        if not match:
            continue

        comarca_nome = match.group(1)

        municipio_tag = comarca_div.find("p", class_="municipio")
        municipios = []

        if municipio_tag:
            texto = municipio_tag.get_text()

            texto = texto.replace(
                "Município/Distrito:",
                ""
            ).strip()

            municipios = [
                limpar(x)
                for x in texto.split(",")
            ]

        promotorias = []

        cards = comarca_div.find_all("div", class_="card")

        for card in cards:
            nome_pj = ""
            titular = ""
            atribuicao = ""

            h3 = card.find("h3")

            if h3:
                nome_pj = limpar(h3.get_text())

            p_tags = card.find_all("p")

            for p in p_tags:
                texto = limpar(p.get_text())

                if texto.startswith("Titular:"):
                    titular = texto.replace(
                        "Titular:",
                        ""
                    ).strip()

                if texto.startswith("Atribuição:"):
                    atribuicao = texto.replace(
                        "Atribuição:",
                        ""
                    ).strip()

            promotorias.append(
                {
                    "nome": nome_pj,
                    "titular": titular,
                    "atribuicao": atribuicao
                }
            )

        resultado.append(
            {
                "comarca": comarca_nome,
                "municipios": municipios,
                "promotorias": promotorias
            }
        )

    with open(
        OUTPUT_JSON,
        "w",
        encoding="utf-8"
    ) as f:
        json.dump(
            resultado,
            f,
            ensure_ascii=False,
            indent=2
        )

    print(
        f"Banco criado com {len(resultado)} comarcas."
    )


if __name__ == "__main__":
    build_database()