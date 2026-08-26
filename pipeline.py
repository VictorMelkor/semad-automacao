from extractor import extract_text
from llm_client import extract_with_llm
from validator import validate_output
from html_renderer import render_html
from parser import parse_llm_output


def run_pipeline(pdf_path: str) -> str:
    """
    Executa o fluxo completo de processamento de um arquivo PDF.

    O pipeline extrai o texto do documento, envia o conteúdo para a LLM
    para obtenção dos dados estruturados, interpreta a resposta recebida,
    valida sua estrutura e, por fim, gera o HTML correspondente.

    Args:
        pdf_path: Caminho do arquivo PDF a ser processado.

    Returns:
        Conteúdo HTML gerado a partir dos dados extraídos e validados.

    Raises:
        Exception: Quando uma das etapas do pipeline falha ou retorna
            um resultado incompatível com o esperado pela etapa seguinte.
    """
    print("\n====================")
    print("PIPELINE INICIADO")
    print("====================\n")

    # 1. EXTRAÇÃO DE TEXTO
    print("[1] Extraindo texto do PDF...")
    text = extract_text(pdf_path)

    if not text:
        raise Exception("Extractor retornou texto vazio")

    print(f"OK - {len(text)} caracteres\n")

    # 2. LLM
    print("[2] Chamando LLM...")
    llm_result = extract_with_llm(text)

    if llm_result is None:
        raise Exception("LLM retornou None")

    print("OK - resposta recebida\n")

    # 3. PARSER
    # Converte a resposta da LLM para a estrutura de dados utilizada pelo pipeline.
    print("[3] Parseando saída da LLM...")
    parsed = parse_llm_output(llm_result)

    if not isinstance(parsed, dict):
        raise Exception(f"Parser inválido: {type(parsed)}")

    print("OK - JSON válido\n")

    # 4. VALIDAÇÃO
    # Verifica a estrutura dos dados antes de utilizá-los na geração do HTML.
    print("[4] Validando estrutura...")
    validated = validate_output(parsed)

    if "data" not in validated:
        raise Exception("Validator não retornou campo 'data'")

    data = validated["data"]

    print("OK - validação concluída\n")

    # 5. HTML
    print("[5] Renderizando HTML...")
    html = render_html(data)

    if not html:
        raise Exception("HTML vazio gerado")

    print("OK - HTML gerado\n")

    print("====================")
    print("PIPELINE CONCLUÍDO")
    print("====================\n")

    return html