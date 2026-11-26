from unittest.mock import patch

from src.legal_ai.legal_sources.legal_updater import (
    update_norm
)


# ==========================================================
# TEST 1: UNCHANGED
# ==========================================================
#
# Expected behaviour:
# - no embedding should be created
# - nothing should be inserted into the database

with patch(
    "src.legal_ai.legal_sources.legal_updater.check_norm_update"
) as mock_check, patch(
    "src.legal_ai.legal_sources.legal_updater.embed_text"
) as mock_embed, patch(
    "src.legal_ai.legal_sources.legal_updater.insert_legal_source"
) as mock_insert_source, patch(
    "src.legal_ai.legal_sources.legal_updater.insert_legal_chunk"
) as mock_insert_chunk:

    # Pretend that the update checker returned UNCHANGED.
    mock_check.return_value = {
        "status": "UNCHANGED",
        "law": "BGB",
        "section": "§ 650h"
    }

    result = update_norm(
        law="BGB",
        reference="650h"
    )

    assert result["status"] == "UNCHANGED"

    # These functions must NOT be called.
    mock_embed.assert_not_called()
    mock_insert_source.assert_not_called()
    mock_insert_chunk.assert_not_called()

    print("UNCHANGED test passed.")


# ==========================================================
# TEST 2: NEW
# ==========================================================
#
# Expected behaviour:
# - create embedding
# - insert/reuse legal source
# - insert legal chunk

with patch(
    "src.legal_ai.legal_sources.legal_updater.check_norm_update"
) as mock_check, patch(
    "src.legal_ai.legal_sources.legal_updater.embed_text"
) as mock_embed, patch(
    "src.legal_ai.legal_sources.legal_updater.insert_legal_source"
) as mock_insert_source, patch(
    "src.legal_ai.legal_sources.legal_updater.insert_legal_chunk"
) as mock_insert_chunk:

    mock_check.return_value = {
        "status": "NEW",
        "law": "TEST",
        "section": "§ 1",
        "local_norm": None,
        "api_norm": {
            "law": "TEST",
            "section": "§ 1",
            "title": "Test norm",
            "text": "This is a new legal norm.",
            "status": "in_force",
            "valid_from": None,
            "valid_to": None,
            "retrieved_at": None,
            "source_name": "Test Source",
            "source_url": "test",
            "upstream_url": "test"
        }
    }

    # Pretend that the embedding model returned a vector.
    mock_embed.return_value = [0.1, 0.2, 0.3]

    # Pretend that PostgreSQL returned these IDs.
    mock_insert_source.return_value = 100
    mock_insert_chunk.return_value = 200

    result = update_norm(
        law="TEST",
        reference="1"
    )

    assert result["status"] == "NEW"
    assert result["chunk_id"] == 200

    mock_embed.assert_called_once()
    mock_insert_source.assert_called_once()
    mock_insert_chunk.assert_called_once()

    print("NEW test passed.")


# ==========================================================
# TEST 3: UPDATED
# ==========================================================
#
# Expected behaviour:
# - create a new embedding
# - insert the changed version as a new chunk
# - old database version is not modified by this function

with patch(
    "src.legal_ai.legal_sources.legal_updater.check_norm_update"
) as mock_check, patch(
    "src.legal_ai.legal_sources.legal_updater.embed_text"
) as mock_embed, patch(
    "src.legal_ai.legal_sources.legal_updater.insert_legal_source"
) as mock_insert_source, patch(
    "src.legal_ai.legal_sources.legal_updater.insert_legal_chunk"
) as mock_insert_chunk:

    mock_check.return_value = {
        "status": "UPDATED",
        "law": "TEST",
        "section": "§ 1",
        "local_norm": {
            "text": "Old legal text."
        },
        "api_norm": {
            "law": "TEST",
            "section": "§ 1",
            "title": "Updated test norm",
            "text": "New legal text.",
            "status": "in_force",
            "valid_from": None,
            "valid_to": None,
            "retrieved_at": None,
            "source_name": "Test Source",
            "source_url": "test",
            "upstream_url": "test"
        }
    }

    mock_embed.return_value = [0.4, 0.5, 0.6]

    mock_insert_source.return_value = 100
    mock_insert_chunk.return_value = 201

    result = update_norm(
        law="TEST",
        reference="1"
    )

    assert result["status"] == "UPDATED"
    assert result["chunk_id"] == 201

    mock_embed.assert_called_once()
    mock_insert_source.assert_called_once()
    mock_insert_chunk.assert_called_once()

    print("UPDATED test passed.")