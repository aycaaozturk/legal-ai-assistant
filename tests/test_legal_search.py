# from src.legal_ai.rag.embedding_client import embed_text
# from src.legal_ai.database.legal_repository import search_legal_chunks


# query = "Welche Form braucht die Kündigung eines Bauvertrags?"

# query_embedding = embed_text(query)

# results = search_legal_chunks(
#     query_embedding=query_embedding,
#     limit=5
# )

# for result in results:
#     print("\n--------------------")
#     print("Section:", result["section"])
#     print("Title:", result["title"])
#     print("Text:", result["text"])
#     print("Distance:", result["distance"])


from src.legal_ai.rag.embedding_client import embed_text
from src.legal_ai.database.legal_repository import search_legal_chunks


def test_legal_search():

    # Normal semantic-search test.
    query = "Was regelt ein Bebauungsplan?"

    query_embedding = embed_text(query)

    results = search_legal_chunks(
        query_embedding=query_embedding,
        limit=5
    )

    print("\n--- LEGAL SEARCH RESULTS ---")

    for result in results:

        print("\n--------------------")
        print("ID:", result["id"])
        print("Law:", result["law"])
        print("Section:", result["section"])
        print("Title:", result["title"])
        print("Text:", result["text"])
        print("Distance:", result["distance"])


def test_historical_versions_are_excluded():

    """
    Checks that normal RAG retrieval uses only the latest
    version of each legal norm.

    BGB § 312j currently has two stored versions:

    old version:
        id = 796

    latest version:
        id = 3926

    The old version must never be part of normal
    semantic retrieval.
    """

    query = "elektronischer Geschäftsverkehr mit Verbrauchern"

    query_embedding = embed_text(query)

    # Use a large limit so that the latest § 312j version
    # should be included in the returned corpus.
    results = search_legal_chunks(
        query_embedding=query_embedding,
        limit=5000
    )

    result_ids = [
        result["id"]
        for result in results
    ]

    print("\n--- HISTORICAL VERSION TEST ---")
    print("Old § 312j ID 796 present:", 796 in result_ids)
    print("New § 312j ID 3926 present:", 3926 in result_ids)

    # Historical version must be excluded.
    assert 796 not in result_ids

    # Latest version must remain searchable.
    assert 3926 in result_ids

    print("Historical version filtering works correctly.")


if __name__ == "__main__":

    test_legal_search()

    test_historical_versions_are_excluded()