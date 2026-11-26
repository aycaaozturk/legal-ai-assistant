from src.legal_ai.legal_sources.legal_update_checker import (
    check_norm_update
)

from src.legal_ai.database.legal_repository import (
    insert_legal_source,
    insert_legal_chunk
)

from src.legal_ai.rag.embedding_client import (
    embed_text
)


def update_norm(
    law: str,
    reference: str
) -> dict:
    """
    Checks one legal norm for updates and applies the
    necessary change to the local database.

    Possible actions:

    UNCHANGED
        -> Nothing is written to the database.

    NEW
        -> The new norm is embedded and inserted.

    UPDATED
        -> The changed text is embedded and stored
           as a new version.
    """

    # First check the current API version with
    # the latest version in our local database.
    result = check_norm_update(
        law=law,
        reference=reference
    )

    status = result["status"]

    # --------------------------------------------------
    # CASE 1: UNCHANGED
    # --------------------------------------------------

    # If the text has not changed, there is nothing to do.
    #
    
    # - no new embedding
    # - no database insert
    if status == "UNCHANGED":

        print(
            f"{law} {result['section']} is unchanged."
        )

        return result

    # NEW and UPDATED both contain a new API version
    # that needs to be stored.
    api_norm = result["api_norm"]

    text = api_norm["text"]

    # Safety check:
    # empty legal text should not be embedded or inserted.
    if not text or not text.strip():
        raise ValueError(
            f"Cannot update {law} {result['section']}: "
            "API returned empty text."
        )

    # --------------------------------------------------
    # CASE 2 + 3: NEW or UPDATED
    # --------------------------------------------------

    # Only now we create an embedding.
    #
    # This is important because unchanged norms
    # should not waste embedding computation.
    embedding = embed_text(text)

    # Insert or reuse the metadata source.
    source_id = insert_legal_source(api_norm)

    # insert_legal_chunk uses the content hash.
    #
    # A NEW norm creates its first row.
    #
    # An UPDATED norm has a different content hash,
    # therefore it creates a new historical version
    # instead of overwriting the old text.
    chunk_id = insert_legal_chunk(
        legal_source_id=source_id,
        section=api_norm["section"],
        title=api_norm["title"],
        text=text,
        status=api_norm["status"],
        valid_from=api_norm["valid_from"],
        valid_to=api_norm["valid_to"],
        retrieved_at=api_norm["retrieved_at"],
        embedding=embedding
    )

    print(
        f"{status}: "
        f"{law} {api_norm['section']} "
        f"stored with chunk ID {chunk_id}"
    )

    return {
        **result,
        "chunk_id": chunk_id
    }