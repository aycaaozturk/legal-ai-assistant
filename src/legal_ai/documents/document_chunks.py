
# chunks the data

# input : sections from the document parser
# output: structured chunks


# chunks the data

# input: sections from the document parser
# output: structured chunks

def create_section_chunks(
    sections: list[dict[str, str]],
    document_name: str,
    document_type: str
) -> list[dict[str, str]]:

    chunks = []

    for section in sections:
        chunk = {
            "document": document_name,

            # Document-level context.
            # Every clause of the same document receives this information.
            "document_type": document_type,

            "section": section["section"],
            "title": section["title"],
            "text": section["text"],
            "type": "contract_clause"
        }

        chunks.append(chunk)

    return chunks