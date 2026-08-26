print("Projeto SEMAD iniciado com sucesso")

from extractor import extract_text
from text_cleaner import clean_text
from text_preprocessor import preprocess_text


pdf_path = "entrada/teste.pdf"

raw = extract_text(pdf_path)

clean = clean_text(raw)

structured = preprocess_text(clean)


print(structured)