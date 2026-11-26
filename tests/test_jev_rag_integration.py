from src.legal_ai.rag.embedding_client import embed_text
from src.legal_ai.database.legal_repository import search_legal_chunks
from src.legal_ai.decision.jev_reranker import rerank_with_jev


# ----------------------------------------------------------
# User question
# ----------------------------------------------------------

question = (
    "Welche Form braucht die Kündigung "
    "eines Bauvertrags?"
)


# ----------------------------------------------------------
# STEP 1: Create query embedding
# ----------------------------------------------------------

query_embedding = embed_text(question)


# ----------------------------------------------------------
# STEP 2: Retrieve candidates from PostgreSQL + pgvector
# ----------------------------------------------------------

retrieved_chunks = search_legal_chunks(
    query_embedding=query_embedding,
    limit=5
)


print("\n--- PGVECTOR RESULTS ---")

for chunk in retrieved_chunks:
    print(
        chunk["law"],
        chunk["section"],
        "| distance:",
        round(chunk["distance"], 4)
    )


# ----------------------------------------------------------
# STEP 3: Rerank the retrieved chunks with Jev
# ----------------------------------------------------------

reranked_chunks = rerank_with_jev(
    question=question,
    retrieved_chunks=retrieved_chunks
)


print("\n--- JEV RERANKED RESULTS ---")

for chunk in reranked_chunks:
    print(
        chunk["law"],
        chunk["section"],
        "| pgvector distance:",
        round(chunk["distance"], 4),
        "| Jev score:",
        round(chunk["jev_score"], 4)
    )