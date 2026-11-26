from src.legal_ai.documents.document_ingestor import ingest_contract


def test_contract_ingestion():

    file_path = "data/documents/vertrag.pdf"

    chunks = ingest_contract(
    file_path="data/documents/vertrag.pdf",
    document_type="Bauvertrag"
)

    print("\n--- CONTRACT CHUNKS ---")

    print("Number of chunks:", len(chunks))

    for chunk in chunks:
        print("\n", chunk)


if __name__ == "__main__":
    test_contract_ingestion()