from src.legal_ai.documents.document_ingestor import ingest_contract
from src.legal_ai.rag.legal_retriever import retrieve_legal_provisions
from src.legal_ai.llm.ollama_client import chat
from src.legal_ai.prompts.system_prompts import legal_system_prompt
from src.legal_ai.prompts.rag_prompts import build_contract_analysis_prompt


def test_contract_legal_retrieval():
    """
    Tests the complete contract-to-law retrieval pipeline.

    Pipeline:
    PDF
    -> contract ingestion
    -> contract clause
    -> context-enriched legal query
    -> embedding
    -> pgvector search
    -> relevant legal provisions
    """

    # Read the PDF and convert it into structured contract clauses.
    contract_chunks = ingest_contract(
        file_path="data/documents/vertrag.pdf",
        document_type="Bauvertrag"
    )

    # Select § 6 "Haftung und Kündigung".
    contract_clause = contract_chunks[5]

    print("\n--- CONTRACT CLAUSE ---")
    print("Document:", contract_clause["document"])
    print("Document type:", contract_clause["document_type"])
    print("Section:", contract_clause["section"])
    print("Title:", contract_clause["title"])
    print("Text:", contract_clause["text"])

    # Retrieve potentially relevant legal provisions.
    #
    # The production retriever automatically uses:
    # - document type
    # - clause title
    # - clause text
    legal_results = retrieve_legal_provisions(
        contract_clause=contract_clause,
        limit=10
    )

    print("\n--- RETRIEVED LEGAL PROVISIONS ---")

    for index, result in enumerate(legal_results, start=1):
        print(
            index,
            result["law"],
            result["section"],
            "|",
            result["title"],
            "| distance:",
            round(result["distance"], 4)
        )



def test_contract_qwen_analysis():

    # 1. Read and split the real contract.
    contract_chunks = ingest_contract(
        file_path="data/documents/vertrag.pdf",
        document_type="Bauvertrag"
    )

    # § 6 - Haftung und Kündigung
    contract_clause = contract_chunks[5]

    # 2. Retrieve potentially relevant legal provisions
    # from the PostgreSQL/pgvector legal corpus.
    legal_results = retrieve_legal_provisions(
        contract_clause=contract_clause,
        limit=10
    )

    # 3. Convert the retrieved database results into
    # readable legal context for Qwen.
    legal_context_parts = []

    for result in legal_results:

        legal_context_parts.append(
            f"""
Gesetz: {result["law"]}
Paragraph: {result["section"]}
Titel: {result["title"]}
Text:
{result["text"]}
""".strip()
        )

    legal_context = "\n\n---\n\n".join(
        legal_context_parts
    )

    # 4. Build the grounded contract-analysis prompt.
    prompt = build_contract_analysis_prompt(
        contract_clause=contract_clause,
        legal_context=legal_context
    )

    # 5. Prepare messages for Qwen.
    messages = [
        {
            "role": "system",
            "content": legal_system_prompt
        },
        {
            "role": "user",
            "content": prompt
        }
    ]

    # 6. Send the contract clause + retrieved law
    # to the local Qwen model.
    answer = chat(messages)

    # 7. Show exactly what was given to Qwen.
    print("\n--- CONTRACT CLAUSE ---")
    print(contract_clause)

    print("\n--- LEGAL CONTEXT ---")
    print(legal_context)

    # 8. Show Qwen's grounded legal analysis.
    print("\n--- QWEN ANALYSIS ---")
    print(answer)    


if __name__ == "__main__":
    test_contract_qwen_analysis()    