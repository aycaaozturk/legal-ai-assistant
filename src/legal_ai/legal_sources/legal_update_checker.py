from src.legal_ai.legal_sources.nulegal_client import get_norm

from src.legal_ai.legal_sources.legal_source_parser import (
    parse_norm
)

from src.legal_ai.database.legal_repository import (
    get_legal_chunk,
    create_content_hash
)


def compare_norm_versions(
    local_norm: dict | None,
    api_norm: dict
) -> str:
    """
    Compares a local legal norm with the current API norm.

    Returns:
        NEW
            -> norm does not exist in the local database

        UNCHANGED
            -> local and API texts are identical

        UPDATED
            -> API text differs from the local text
    """

    # If there is no local version,
    # the norm is new for our local database.
    if local_norm is None:
        return "NEW"

    # Create a hash from the current API text.
    api_hash = create_content_hash(
        api_norm["text"]
    )

    # The local hash was created during ingestion
    # and is already stored in PostgreSQL.
    local_hash = local_norm["content_hash"]

    # Same content -> same hash -> no update.
    if api_hash == local_hash:
        return "UNCHANGED"

    # Different content -> different hash -> update detected.
    return "UPDATED"


def check_norm_update(      # brings data from API and from the locak database
                            # uses compare norm versions() to compare them
    law: str,
    reference: str
) -> dict:
    """
    Gets a norm from the API and the local database,
    then checks whether it is new, unchanged or updated.
    """

    # 1. Get the current norm from the API.
    raw_norm = get_norm(
        law=law,
        reference=reference
    )

    # 2. Convert the raw API response into our standard format.
    api_norm = parse_norm(raw_norm)

    # Example:
    # reference="650h"
    # section="§ 650h"
    section = api_norm["section"]

    # 3. Get the currently stored local version.
    local_norm = get_legal_chunk(
        law=law,
        section=section
    )

    # 4. Let the comparison function decide
    # whether the norm is NEW, UNCHANGED or UPDATED.
    update_status = compare_norm_versions(
        local_norm=local_norm,
        api_norm=api_norm
    )

    # 5. Return all information that later steps may need.
    return {
        "status": update_status,
        "law": law,
        "section": section,
        "local_norm": local_norm,
        "api_norm": api_norm
    }