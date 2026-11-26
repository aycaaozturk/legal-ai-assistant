from src.legal_ai.decision.jev_client import evaluate_relevance

# pgvector = candidate retrieval
# Jev = second-stage relevance evaluation / reranking


def rerank_with_jev(
    question: str,
    retrieved_chunks: list[dict]
) -> list[dict]:
    """
    Evaluates retrieved legal chunks with Jev
    and sorts them by Jev relevance score.

    pgvector first retrieves semantically similar chunks.
    Jev then acts as a second-stage relevance evaluator.
    """

    reranked_chunks = []

    for chunk in retrieved_chunks:

        # Ask Jev whether this legal passage is relevant
        # for answering the user's question.
        jev_score = evaluate_relevance(
            question=question,
            law=chunk["law"],
            section=chunk["section"],
            title=chunk["title"],
            legal_passage=chunk["text"]
                 )            

        # Keep the original retrieval information
        # and add the Jev relevance score.
        chunk_with_score = {
            **chunk,
            "jev_score": jev_score
        }

        reranked_chunks.append(chunk_with_score)

    # Higher Jev score = more relevant.
    reranked_chunks.sort(
        key=lambda chunk: chunk["jev_score"],
        reverse=True
    )

    return reranked_chunks