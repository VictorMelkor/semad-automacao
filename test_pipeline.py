from extractor import extract_text
from llm_client import extract_with_llm
from validator import validate_output
from parser import parse_llm_output


PDF_PATH = "entrada/teste.pdf"


def run_test():
    """
    Executa manualmente as principais etapas do processamento sobre um
    PDF de teste.

    O script permite acompanhar no terminal o texto extraído, a resposta
    bruta da LLM, o resultado do parser, os dados após a validação e,
    ao final, o HTML gerado.
    """
    print("\n====================")
    print("1. EXTRAINDO TEXTO")
    print("====================\n")

    text = extract_text(PDF_PATH)

    print(f"Tamanho do texto: {len(text)} caracteres\n")

    print("\n====================")
    print("2. LLM EXTRAÇÃO")
    print("====================\n")

    try:
        llm_result = extract_with_llm(text)

    except Exception as e:
        print("\nERRO NA LLM:\n")
        print(e)
        return

    if not llm_result:
        print("\nLLM retornou vazio ou None. Abortando pipeline.")
        return

    print("\nRAW LLM OUTPUT:\n")
    print(llm_result)

    print("\n====================")
    print("3. PARSER (NORMALIZAÇÃO)")
    print("====================\n")

    try:
        parsed = parse_llm_output(llm_result)

    except Exception as e:
        print("\nERRO NO PARSER:\n")
        print(e)
        return

    print("\n====================")
    print("4. VALIDAÇÃO")
    print("====================\n")

    try:
        validated = validate_output(parsed)

    except Exception as e:
        print("\nERRO NA VALIDAÇÃO:\n")
        print(e)
        return

    print("\nJSON FINAL VALIDADO:\n")
    print(validated["data"])

    print("\nERROS:\n")
    print(validated["errors"])

    from html_renderer import render_html

    html = render_html(validated["data"])

    with open("saida.html", "w", encoding="utf-8") as f:
        f.write(html)

    print("\nHTML gerado com sucesso: saida.html")


if __name__ == "__main__":
    run_test()