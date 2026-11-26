from src.legal_ai.rag.embedding_client import embed_text
from src.legal_ai.database.legal_repository import search_legal_chunks
from src.legal_ai.decision.jev_reranker import rerank_with_jev

from tests.evaluation.legal_questions import EVALUATION_QUESTIONS


TOP_K = 5


def find_rank(chunks, expected_law, expected_section):
    """
    Returns the rank of the expected legal provision.

    Example:
        rank 1 -> first result
        rank 3 -> third result
        None   -> not found in Top-K
    """

    for index, chunk in enumerate(chunks, start=1):

        if (
            chunk["law"] == expected_law
            and chunk["section"] == expected_section
        ):
            return index

    return None


def run_evaluation():

    results = []

    for item in EVALUATION_QUESTIONS:

        question = item["question"]
        expected_law = item["expected_law"]
        expected_section = item["expected_section"]

        print("\n" + "=" * 70)
        print("QUESTION:", question)
        print(
            "EXPECTED:",
            expected_law,
            expected_section
        )

        # --------------------------------------------------
        # 1. Create the query embedding
        # --------------------------------------------------

        query_embedding = embed_text(question)

        # --------------------------------------------------
        # 2. Retrieve Top-K candidates with pgvector
        # --------------------------------------------------

        retrieved_chunks = search_legal_chunks(
            query_embedding=query_embedding,
            limit=TOP_K
        )

        pgvector_rank = find_rank(
            chunks=retrieved_chunks,
            expected_law=expected_law,
            expected_section=expected_section
        )

        # --------------------------------------------------
        # 3. Rerank candidates with Jev
        # --------------------------------------------------

        reranked_chunks = rerank_with_jev(
            question=question,
            retrieved_chunks=retrieved_chunks
        )

        jev_rank = find_rank(
            chunks=reranked_chunks,
            expected_law=expected_law,
            expected_section=expected_section
        )

        # --------------------------------------------------
        # 4. Store evaluation result
        # --------------------------------------------------

        results.append({
            "question": question,
            "expected": f"{expected_law} {expected_section}",
            "pgvector_rank": pgvector_rank,
            "jev_rank": jev_rank,
        })

        print("PGVECTOR RANK:", pgvector_rank)
        print("JEV RANK:", jev_rank)

    return results


if __name__ == "__main__":

    results = run_evaluation()

    print("\n\n===== EVALUATION SUMMARY =====")

    for result in results:
        print(
            result["expected"],
            "| pgvector:",
            result["pgvector_rank"],
            "| pgvector + Jev:",
            result["jev_rank"]
        )