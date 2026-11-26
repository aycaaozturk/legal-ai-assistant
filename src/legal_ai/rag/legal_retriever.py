from src.legal_ai.rag.embedding_client import embed_text
from src.legal_ai.database.legal_repository import search_legal_chunks


def build_legal_query(
    contract_clause: dict
) -> str:
    """
    Builds a context-enriched retrieval query from a contract clause.

    The query contains:
    - document type
    - clause title
    - clause text

    Document-level context is included because it can improve
    retrieval of legally relevant provisions.
    """

    query_text = (
        "Dokumenttyp: "
        + contract_clause["document_type"]
        + "\n"
        + "Klausel: "
        + contract_clause["title"]
        + "\n"
        + contract_clause["text"]
    )

    return query_text


def retrieve_legal_provisions(
    contract_clause: dict,
    limit: int = 10
) -> list[dict]:
    """
    Retrieves potentially relevant legal provisions
    for a contract clause.

    Pipeline:
    contract clause
    -> context-enriched query
    -> embedding
    -> pgvector search
    -> Top-K legal provisions
    """

    # Build the retrieval query using both local clause information
    # and document-level context.
    query_text = build_legal_query(contract_clause)

    # Convert the query into an embedding.
    query_embedding = embed_text(query_text)

    # Search the legal database using pgvector.
    legal_results = search_legal_chunks(
        query_embedding=query_embedding,
        limit=limit
    )

    return legal_results