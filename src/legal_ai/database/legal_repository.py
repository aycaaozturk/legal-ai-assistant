from src.legal_ai.database.connection import get_connection
import hashlib

# cursor:
# An object used to execute SQL commands and read/write data
# through an existing database connection.
#
# Example:
# cursor = connection.cursor()
#
# The connection manages the transaction:
# - commit   -> save changes
# - rollback -> undo changes if an error occurs
# - close    -> close the database connection


# "with" is a context manager.
# It manages a resource during the block and handles cleanup properly.
#
# with connection:
#     -> if everything is successful: commit
#     -> if an exception occurs: rollback
#
# with connection.cursor() as cursor:
#     -> creates a cursor
#     -> closes the cursor automatically after the block


def create_content_hash(text: str) -> str:
    """
    Creates a SHA-256 hash from the legal text.

    The hash is used to detect whether the content
    of a legal norm has changed.
    """

    return hashlib.sha256(
        text.encode("utf-8")
    ).hexdigest()


def insert_legal_source(source: dict) -> int:
    """
    Inserts a legal source.

    If the same law + source_name already exists,
    the existing source is reused/updated.

    Returns the source ID.
    """

    connection = get_connection()

    with connection:
        with connection.cursor() as cursor:

            cursor.execute(
                """
                INSERT INTO legal_sources (
                    law,
                    source_name,
                    source_url,
                    upstream_url
                )
                VALUES (%s, %s, %s, %s)

                ON CONFLICT (law, source_name)
                DO UPDATE SET
                    source_url = EXCLUDED.source_url,
                    upstream_url = EXCLUDED.upstream_url

                RETURNING id;
                """,
                (
                    source["law"],
                    source["source_name"],
                    source["source_url"],
                    source["upstream_url"]
                )
            )

            source_id = cursor.fetchone()[0]

    connection.close()

    return source_id


def insert_legal_chunk(
    legal_source_id: int,
    section: str,
    title: str,
    text: str,
    status: str,
    valid_from,
    valid_to,
    retrieved_at,
    embedding: list[float]
) -> int:
    """
    Inserts one version of a legal norm.

    If the exact same source + section + content_hash
    already exists, the existing row is reused/updated.

    A changed text produces a new hash and therefore
    a new historical version.
    """

    connection = get_connection()

    content_hash = create_content_hash(text)

    with connection:
        with connection.cursor() as cursor:

            cursor.execute(
                """
                INSERT INTO legal_chunks (
                    legal_source_id,
                    section,
                    title,
                    text,
                    status,
                    valid_from,
                    valid_to,
                    retrieved_at,
                    content_hash,
                    embedding
                )
                VALUES (
                    %s, %s, %s, %s, %s,
                    %s, %s, %s, %s, %s
                )

                ON CONFLICT (
                    legal_source_id,
                    section,
                    content_hash
                )
                DO UPDATE SET
                    title = EXCLUDED.title,
                    status = EXCLUDED.status,
                    valid_from = EXCLUDED.valid_from,
                    valid_to = EXCLUDED.valid_to,
                    retrieved_at = EXCLUDED.retrieved_at,
                    embedding = EXCLUDED.embedding

                RETURNING id;
                """,
                (
                    legal_source_id,
                    section,
                    title,
                    text,
                    status,
                    valid_from,
                    valid_to,
                    retrieved_at,
                    content_hash,
                    embedding
                )
            )

            chunk_id = cursor.fetchone()[0]

    connection.close()

    return chunk_id


 #takes the embedding of the user question
                                   # compares the embedding with the embeddings in the legal source database
                                   # brings the most related embedding



def search_legal_chunks(
    query_embedding: list[float],
    limit: int = 5
) -> list[dict]:
    """
    Searches only the latest stored version of each legal norm.

    Historical versions remain stored in legal_chunks,
    but they are excluded from normal RAG retrieval.
    """

    connection = get_connection()

    # Convert Python list into pgvector-compatible representation.
    query_vector = "[" + ",".join(
        str(value)
        for value in query_embedding
    ) + "]"

    with connection:
        with connection.cursor() as cursor:

            cursor.execute(
                """
                WITH latest_chunks AS (
                    SELECT DISTINCT ON (
                        lc.legal_source_id,
                        lc.section
                    )
                        lc.id,
                        lc.legal_source_id,
                        lc.section,
                        lc.title,
                        lc.text,
                        lc.embedding,
                        lc.valid_from,
                        lc.retrieved_at,
                        lc.created_at
                    FROM legal_chunks lc

                    ORDER BY
                        lc.legal_source_id,
                        lc.section,
                        lc.valid_from DESC NULLS LAST,
                        lc.retrieved_at DESC NULLS LAST,
                        lc.created_at DESC
                )

                SELECT
                    lc.id,
                    lc.legal_source_id,
                    ls.law,
                    lc.section,
                    lc.title,
                    lc.text,
                    lc.embedding <=> %s::vector AS distance

                FROM latest_chunks lc

                JOIN legal_sources ls
                    ON lc.legal_source_id = ls.id

                ORDER BY lc.embedding <=> %s::vector
                LIMIT %s;
                """,
                (
                    query_vector,
                    query_vector,
                    limit
                )
            )

            rows = cursor.fetchall()

    connection.close()

    results = []

    for row in rows:
        results.append({
            "id": row[0],
            "legal_source_id": row[1],
            "law": row[2],
            "section": row[3],
            "title": row[4],
            "text": row[5],
            "distance": row[6]
        })

    return results

def get_legal_chunk(
    law: str,
    section: str
) -> dict | None:
    """
    Gets one legal norm from the local database
    using its law and section.

    Example:
        law="BGB"
        section="§ 650h"

    Returns:
        dict -> if the norm exists
        None -> if the norm is not stored locally
    """

    connection = get_connection()

    with connection:
        with connection.cursor() as cursor:   # gets the most recent version

            cursor.execute(
                """
                SELECT
                    lc.id,
                    lc.legal_source_id,
                    ls.law,
                    lc.section,
                    lc.title,
                    lc.text,
                    lc.content_hash,
                    lc.status,
                    lc.valid_from,
                    lc.valid_to,
                    lc.retrieved_at
                FROM legal_chunks lc

                JOIN legal_sources ls
                    ON lc.legal_source_id = ls.id

                WHERE ls.law = %s                       
                    AND lc.section = %s

                ORDER BY
                    lc.valid_from DESC NULLS LAST,
                    lc.retrieved_at DESC NULLS LAST,
                    lc.created_at DESC
                LIMIT 1;
                """,
                (
                    law,
                    section
                )
            )

            row = cursor.fetchone()

    connection.close()

    # No matching norm exists in our local corpus.
    if row is None:
        return None

    return {
        "id": row[0],
        "legal_source_id": row[1],
        "law": row[2],
        "section": row[3],
        "title": row[4],
        "text": row[5],
        "content_hash": row[6],
        "status": row[7],
        "valid_from": row[8],
        "valid_to": row[9],
        "retrieved_at": row[10]
    }