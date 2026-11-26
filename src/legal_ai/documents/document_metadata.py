def create_document_metadata(
    document_name: str,
    document_type: str
) -> dict[str, str]:
    """
    Creates document-level metadata.

    This information describes the complete document rather than
    an individual section or clause.
    """

    return {
        "document": document_name,
        "document_type": document_type
    }