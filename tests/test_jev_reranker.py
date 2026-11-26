from unittest.mock import patch

from src.legal_ai.decision.jev_reranker import rerank_with_jev


# Fake pgvector results
retrieved_chunks = [
    {
        "law": "BGB",
        "section": "§ 650h",
        "text": "Die Kündigung des Bauvertrags bedarf der schriftlichen Form.",
        "distance": 0.18
    },
    {
        "law": "BGB",
        "section": "§ 594f",
        "text": "Test passage number two.",
        "distance": 0.33
    },
    {
        "law": "BGB",
        "section": "§ 1202",
        "text": "Test passage number three.",
        "distance": 0.38
    }
]


# We mock evaluate_relevance so that no real Jev API calls are made.
with patch(
    "src.legal_ai.decision.jev_reranker.evaluate_relevance"
) as mock_evaluate:

    # Jev should return these fake scores
    # in the same order as the chunks above.
    mock_evaluate.side_effect = [
        0.99,
        0.20,
        0.05
    ]

    result = rerank_with_jev(
        question="Welche Form braucht die Kündigung eines Bauvertrags?",
        retrieved_chunks=retrieved_chunks
    )


# ----------------------------------------------------------
# Check the result
# ----------------------------------------------------------

assert len(result) == 3

assert result[0]["section"] == "§ 650h"
assert result[0]["jev_score"] == 0.99

assert result[1]["section"] == "§ 594f"
assert result[1]["jev_score"] == 0.20

assert result[2]["section"] == "§ 1202"
assert result[2]["jev_score"] == 0.05

# Jev must have evaluated all three chunks.
assert mock_evaluate.call_count == 3


print("Jev reranker test passed.")

for chunk in result:
    print(
        chunk["law"],
        chunk["section"],
        "| pgvector distance:",
        chunk["distance"],
        "| Jev score:",
        chunk["jev_score"]
    )