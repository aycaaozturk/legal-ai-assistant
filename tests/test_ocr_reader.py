from src.legal_ai.documents.ocr_reader import extract_text_with_ocr


text = extract_text_with_ocr(
    "data/documents/vertrag.pdf"
)

print(text)