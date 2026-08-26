import sys
import os

from pipeline import run_pipeline


OUTPUT_DIR = "saida"
INPUT_DIR = "entrada"


def save_html(html: str, pdf_path: str) -> str:
    """
    Salva o HTML gerado pelo pipeline na pasta de saída.

    O nome do arquivo HTML é derivado do nome do arquivo PDF de entrada,
    mantendo a extensão original substituída por `.html`.

    Args:
        html: Conteúdo HTML a ser salvo.
        pdf_path: Caminho do arquivo PDF que originou o conteúdo.

    Returns:
        Caminho completo do arquivo HTML gerado.
    """
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    base_name = os.path.splitext(os.path.basename(pdf_path))[0]
    output_file = f"{base_name}.html"
    output_path = os.path.join(OUTPUT_DIR, output_file)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)

    return output_path


def process_file(pdf_path: str):
    """
    Processa um único arquivo PDF e gera o respectivo HTML de saída.

    O processamento propriamente dito é delegado ao pipeline. Esta função
    coordena a execução do pipeline, o salvamento do resultado e a exibição
    do status da operação no terminal.
    """
    print("\n====================")
    print(f"PROCESSANDO: {pdf_path}")
    print("====================\n")

    html = run_pipeline(pdf_path)
    output_path = save_html(html, pdf_path)

    print("\n====================")
    print("CONCLUÍDO")
    print("====================")
    print(f"HTML gerado: {output_path}\n")


def run_batch(paths: list[str]):
    """
    Processa uma coleção de arquivos individualmente.

    Exceções ocorridas durante o processamento de um arquivo são capturadas
    para que os demais arquivos do lote continuem sendo processados.
    """
    for path in paths:
        try:
            process_file(path)
        except Exception as e:
            print("\nERRO AO PROCESSAR:")
            print(path)
            print(e)
            print("\n--- CONTINUANDO BATCH ---\n")


def collect_pdfs_from_folder(folder: str):
    """
    Obtém os arquivos PDF diretamente contidos em uma pasta.

    A função considera apenas arquivos cuja extensão seja `.pdf`,
    independentemente de letras maiúsculas ou minúsculas.

    Args:
        folder: Caminho da pasta que será examinada.

    Returns:
        Lista com os caminhos dos arquivos PDF encontrados.
    """
    return [
        os.path.join(folder, f)
        for f in os.listdir(folder)
        if f.lower().endswith(".pdf")
    ]


if __name__ == "__main__":
    args = sys.argv[1:]

    # Sem argumentos: utiliza a pasta de entrada padrão.
    if len(args) == 0:
        files = collect_pdfs_from_folder(INPUT_DIR)
        run_batch(files)
        sys.exit(0)

    # Um único argumento que seja um diretório: processa os PDFs desse diretório.
    if len(args) == 1 and os.path.isdir(args[0]):
        files = collect_pdfs_from_folder(args[0])
        run_batch(files)
        sys.exit(0)

    # Caso contrário, trata os argumentos como caminhos de arquivos individuais.
    run_batch(args)