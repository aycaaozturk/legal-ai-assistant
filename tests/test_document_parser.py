from src.legal_ai.documents.document_ingestor import ingest_pdf
from src.legal_ai.documents.document_parser import parse_legal_sections
from src.legal_ai.documents.document_chunks import create_section_chunks


file_path = "data/documents/vertrag.pdf"

text = ingest_pdf(file_path)

sections = parse_legal_sections(text)

chunks = create_section_chunks(
    sections=sections,
    document_name="test_contract.pdf",
    document_type="Bauvertrag"
)

for chunk in chunks:
    print("\n--------------------")
    print(chunk)