from src.legal_ai.documents.document_ingestor  import ingest_pdf

file_path = "data/documents/vertrag.pdf"

text = ingest_pdf(file_path)

print(text)