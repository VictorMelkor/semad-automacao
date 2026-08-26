import pdfplumber


def extract_text(pdf_path: str) -> str:
    """
    Extrai o conteúdo textual de um arquivo PDF e realiza uma limpeza inicial.

    Cada página é processada individualmente. Páginas sem texto extraível
    são ignoradas, e caracteres nulos são removidos antes da consolidação
    do conteúdo.

    Args:
        pdf_path: Caminho do arquivo PDF a ser processado.

    Returns:
        Texto extraído das páginas do PDF, separado por duas quebras de linha.
    """
    pages_text = []

    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages):
            text = page.extract_text(
                x_tolerance=2,
                y_tolerance=2
            )

            # Ignora páginas em que o extrator não encontrou conteúdo textual.
            if not text:
                continue

            # Remove caracteres nulos e espaços excedentes antes do processamento.
            text = text.replace("\x00", "")
            text = text.strip()

            pages_text.append(text)

    return "\n\n".join(pages_text)