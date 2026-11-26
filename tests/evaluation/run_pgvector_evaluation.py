from src.legal_ai.rag.embedding_client import embed_text
from src.legal_ai.database.legal_repository import search_legal_chunks

from tests.evaluation.legal_questions import EVALUATION_QUESTIONS


TOP_K = 50


def find_rank(chunks, expected_law, expected_section):
    """
    Finds the rank of the expected legal provision.

    Returns:
        1, 2, 3, ... if the expected provision was found
        None if it was not found in Top-K
    """

    for index, chunk in enumerate(chunks, start=1):

        if (
            chunk["law"] == expected_law
            and chunk["section"] == expected_section
        ):
            return index

    return None


def run_evaluation():
    """
    Evaluates the pgvector retrieval baseline without Jev.
    """

    results = []

    for item in EVALUATION_QUESTIONS:

        question = item["question"]
        expected_law = item["expected_law"]
        expected_section = item["expected_section"]

        print("\n" + "=" * 70)
        print("QUESTION:", question)
        print("EXPECTED:", expected_law, expected_section)

        # --------------------------------------------------
        # 1. Embed the user question
        # --------------------------------------------------

        query_embedding = embed_text(question)

        # --------------------------------------------------
        # 2. Retrieve the Top-K legal chunks
        # --------------------------------------------------

        retrieved_chunks = search_legal_chunks(
            query_embedding=query_embedding,
            limit=TOP_K
        )

        # --------------------------------------------------
        # 3. Find the rank of the expected provision
        # --------------------------------------------------

        rank = find_rank(
            chunks=retrieved_chunks,
            expected_law=expected_law,
            expected_section=expected_section
        )

        print("\nRetrieved:")

        for index, chunk in enumerate(retrieved_chunks, start=1):

            print(
                index,
                chunk["law"],
                chunk["section"],
                "| distance:",
                round(chunk["distance"], 4)
            )

        print("\nEXPECTED RANK:", rank)

        results.append({
            "question": question,
            "expected_law": expected_law,
            "expected_section": expected_section,
            "rank": rank
        })

    return results


def calculate_metrics(results):
    """
    Calculates retrieval metrics:
    - Top-1 Accuracy
    - Top-3 Accuracy
    - Top-5 Accuracy
    - Mean Reciprocal Rank (MRR)
    """

    total = len(results)

    top_1_correct = 0
    top_3_correct = 0
    top_5_correct = 0
    top_10_correct = 0
    top_20_correct = 0
    top_50_correct = 0

    reciprocal_rank_sum = 0.0

    for result in results:

        rank = result["rank"]

        # Expected provision was not retrieved in Top-K
        if rank is None:
            continue

        if rank <= 1:
            top_1_correct += 1

        if rank <= 3:
            top_3_correct += 1
        if rank <= 5:
            top_5_correct += 1

        if rank <= 10:
            top_10_correct += 1

        if rank <= 20:
            top_20_correct += 1

        if rank <= 50:
            top_50_correct += 1    

        reciprocal_rank_sum += 1 / rank

    top_1_accuracy = top_1_correct / total
    top_3_accuracy = top_3_correct / total
    top_5_accuracy = top_5_correct / total
    top_10_accuracy = top_10_correct / total
    top_20_accuracy = top_20_correct / total
    top_50_accuracy = top_50_correct / total

    mrr = reciprocal_rank_sum / total

   
    return {
    "top_1_accuracy": top_1_accuracy,
    "top_3_accuracy": top_3_accuracy,
    "top_5_accuracy": top_5_accuracy,
    "top_10_accuracy": top_10_accuracy,
    "top_20_accuracy": top_20_accuracy,
    "top_50_accuracy": top_50_accuracy,
    "mrr": mrr
       }


if __name__ == "__main__":

    results = run_evaluation()

    metrics = calculate_metrics(results)

    print("\n")
    print("=" * 70)
    print("PGVECTOR BASELINE RESULTS")
    print("=" * 70)

    print("Questions:", len(results))
    print(
        "Top-1 Accuracy:",
        round(metrics["top_1_accuracy"], 3)
    )
    print(
        "Top-3 Accuracy:",
        round(metrics["top_3_accuracy"], 3)
    )
    print(
        "Top-5 Accuracy:",
        round(metrics["top_5_accuracy"], 3)
    )

    print(
    "Top-10 Accuracy:",
    round(metrics["top_10_accuracy"], 3)
)

    print(
    "Top-20 Accuracy:",
    round(metrics["top_20_accuracy"], 3)
)

    print(
    "Top-50 Accuracy:",
    round(metrics["top_50_accuracy"], 3)
)
    print(
        "MRR:",
        round(metrics["mrr"], 3)
    )