from src.legal_ai.database.legal_repository import get_legal_chunk


# Get the locally stored version of BGB § 650h.
chunk = get_legal_chunk(
    law="BGB",
    section="§ 650h"
)


if chunk is None:
    print("Norm not found.")

else:
    print("Law:", chunk["law"])
    print("Section:", chunk["section"])
    print("Title:", chunk["title"])
    print("Text:", chunk["text"])
    print("Content hash:", chunk["content_hash"])
    print("Status:", chunk["status"])
    print("Valid from:", chunk["valid_from"])
    print("Valid to:", chunk["valid_to"])
    print("Retrieved at:", chunk["retrieved_at"])