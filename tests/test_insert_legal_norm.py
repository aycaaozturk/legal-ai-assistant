from src.legal_ai.legal_sources.nulegal_client import get_norm
from src.legal_ai.legal_sources.legal_source_parser import parse_norm
from src.legal_ai.rag.embedding_client import embed_text
from src.legal_ai.database.legal_repository import (
    insert_legal_source,
    insert_legal_chunk
)


raw_norm = get_norm(
    law="BGB",
    reference="650h"
)

norm = parse_norm(raw_norm)

embedding = embed_text(norm["text"])

source_id = insert_legal_source(norm)

chunk_id = insert_legal_chunk(
    legal_source_id=source_id,
    section=norm["section"],
    title=norm["title"],
    text=norm["text"],
    status=norm["status"],
    valid_from=norm["valid_from"],
    valid_to=norm["valid_to"],
    retrieved_at=norm["retrieved_at"],
    embedding=embedding
)

print("Legal source inserted with ID:", source_id)
print("Legal chunk inserted with ID:", chunk_id)