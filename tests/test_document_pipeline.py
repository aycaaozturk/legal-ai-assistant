from src.legal_ai.documents.document_parser import parse_legal_sections
from src.legal_ai.documents.document_chunks import create_section_chunks


def test_document_pipeline():

    # Synthetic contract used for testing
    contract_text = """
§ 1 Vertragsgegenstand
Der Auftragnehmer errichtet das vereinbarte Gebäude.

§ 2 Vergütung
Die Vergütung beträgt 100.000 Euro.

§ 3 Kündigung
Die Kündigung kann schriftlich erfolgen.
"""

    # Step 1:
    # Split the raw contract text into legal sections
    sections = parse_legal_sections(contract_text)

    # Step 2:
    # Convert the sections into structured document chunks
    chunks = create_section_chunks(
    sections=sections,
    document_name="test_contract.pdf",
    document_type="Bauvertrag"
)

    print("\n--- PARSED SECTIONS ---")

    for section in sections:
        print(section)

    print("\n--- DOCUMENT CHUNKS ---")

    for chunk in chunks:
        print(chunk)


if __name__ == "__main__":
    test_document_pipeline()