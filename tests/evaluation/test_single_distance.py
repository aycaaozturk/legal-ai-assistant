from src.legal_ai.rag.embedding_client import embed_text
from src.legal_ai.database.connection import get_connection


#QUESTION = "Wer beschließt den Bebauungsplan als Satzung?"

QUESTION = "Wann wird eine Eintragung in das Handelsregister wirksam?"
def test_distance():

    # Create an embedding for the evaluation question
    query_embedding = embed_text(QUESTION)

    # Convert Python list into pgvector format
    query_vector = "[" + ",".join(
        str(value) for value in query_embedding
    ) + "]"

    connection = get_connection()

    try:
        with connection.cursor() as cursor:

            # Compare the question embedding directly
            # with the stored embedding of BBauG § 10
            cursor.execute(
                """
                SELECT
                    ls.law,
                    lc.section,
                    lc.title,
                    lc.embedding <=> %s::vector AS distance
                FROM legal_chunks lc
                JOIN legal_sources ls
                    ON lc.legal_source_id = ls.id
                WHERE ls.law = 'HGB'
                    AND lc.section = '§ 8a';
                """,
                (query_vector,)
            )

            result = cursor.fetchone()

            print("\nQUESTION:")
            print(QUESTION)

            print("\nRESULT:")
            print(result)

    finally:
        connection.close()


if __name__ == "__main__":
    test_distance()