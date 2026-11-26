# from src.legal_ai.legal_sources.nulegal_client import (
#     get_law,   # gets general information about a law + its norm list
#     get_norm  # gets one specific norm/section with full text and metadata
# )
# from src.legal_ai.legal_sources.legal_source_parser import parse_norm # to format the API output in a human readable form
# from src.legal_ai.rag.embedding_client import embed_text # embeds for the vestor database
# from src.legal_ai.database.legal_repository import (
#     insert_legal_source, # insert the input in the database  # source: metadata
#     insert_legal_chunk                                      # chunk: actual content
# )




#     # Gets a law from the API, gets selected full norms,
#     # creates embeddings, and stores them in PostgreSQL + pgvector.
    


# def ingest_law(     # gets the law from API and saves into our database
#     law: str,
#     max_norms: int = 5  # how many norms
# ):
#     law_data = get_law(law)

#     norms = law_data["norms"]   # gets the norms list

#     paragraph_norms = []

#     for norm in norms:
#       if norm["ref_kind"] == "para":   # we want the "paragraph" content
#         paragraph_norms.append(norm)

#     selected_norms = paragraph_norms[:max_norms] # takes the first max_norms norms

#     for norm_info in selected_norms:

#         reference = norm_info["ref"].replace("§", "").strip()  # formats/cleans the reference of the norm

#         raw_norm = get_norm(
#             law=law,
#             reference=reference
#         )

#         norm = parse_norm(raw_norm)

#         print(
#           f"Processing {norm['law']} "
#           f"{norm['section']} - {norm['title']}"
#                           )

#         text = norm.get("text")

#         if not text or not text.strip():
#           print(
#                  f"Skipped {norm['law']} "
#                  f"{norm['section']}: empty text"
#                    )
#           continue

#         embedding = embed_text(norm["text"])

#         source_id = insert_legal_source(norm)

#         chunk_id = insert_legal_chunk(
#             legal_source_id=source_id,
#             section=norm["section"],
#             title=norm["title"],
#             text=norm["text"],
#             status=norm["status"],
#             valid_from=norm["valid_from"],
#             valid_to=norm["valid_to"],
#             retrieved_at=norm["retrieved_at"],
#             embedding=embedding
#         )

#         print(
#             f"Inserted {norm['law']} "
#             f"{norm['section']} "
#             f"with chunk ID {chunk_id}"
#         )


import logging
from pathlib import Path

from src.legal_ai.legal_sources.nulegal_client import (
    get_law,   # gets general information about a law + its norm list
    get_norm   # gets one specific norm with full text and metadata
)

from src.legal_ai.legal_sources.legal_source_parser import (
    parse_norm  # converts API output into our standard format
)

from src.legal_ai.rag.embedding_client import (
    embed_text  # converts legal text into a vector embedding
)

from src.legal_ai.database.legal_repository import (
    insert_legal_source,  # stores source metadata
    insert_legal_chunk    # stores the actual norm + embedding
)


# Directory where ingestion logs will be stored.
LOG_DIR = Path("logs")

# Create the directory if it does not exist.
LOG_DIR.mkdir(exist_ok=True)


# Configure logging.
#
# force=True:
# If Python or another module already configured logging,
# replace that configuration with this one.
logging.basicConfig(
    filename=LOG_DIR / "legal_ingestion.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    force=True
)

# Logger for this module.
logger = logging.getLogger(__name__)

def ingest_law(
    law: str,
    max_norms: int | None = 5
) -> None:
    
    """
    Gets the norm list of a law from the API,
    fetches the full text of each selected norm,
    creates embeddings and stores everything
    in PostgreSQL + pgvector.
    """

    # Get general information about the law.
    # The response also contains the list of norms.
    law_data = get_law(law)

    norms = law_data["norms"]

    # Keep only actual paragraph norms.
    paragraph_norms = []

    for norm in norms:
        if norm["ref_kind"] == "para":
            paragraph_norms.append(norm)

    # If max_norms is None, ingest all paragraph norms.
    # Otherwise, only take the first max_norms norms.
    
    if max_norms is None:
      selected_norms = paragraph_norms
    else:
      selected_norms = paragraph_norms[:max_norms]

    # Counters for the final ingestion summary.
    inserted_count = 0
    skipped_count = 0
    error_count = 0

    for norm_info in selected_norms:

        # Example:
        # "§ 650h" -> "650h"
        reference = norm_info["ref"].replace("§", "").strip()

        try:

            print(
                f"\nProcessing {law} "
                f"{norm_info['ref']} - "
                f"{norm_info.get('heading', '')}"
            )

            # Fetch the complete norm from the API.
            raw_norm = get_norm(
                law=law,
                reference=reference
            )

            # Convert the API response into our format.
            norm = parse_norm(raw_norm)

            # Get the actual legal text.
            text = norm.get("text")

            # Some norms may have no text
            # (for example removed entries).
            #
            # Empty text cannot produce an embedding,
            # so we skip that norm and continue with the next one.
            if not text or not text.strip():

                print(
                    f"Skipped {norm['law']} "
                    f"{norm['section']}: empty text"
                )

                logger.warning(
                    f"Skipped {norm['law']} "
                    f"{norm['section']}: empty text"
                )

                skipped_count += 1
                continue

            # Create the vector embedding.
            embedding = embed_text(text)

            # Insert or reuse source metadata.
            source_id = insert_legal_source(norm)

            # Store the actual norm/version and embedding.
            #
            # The repository also creates a content hash.
            # If exactly the same version already exists,
            # the database does not create a duplicate version.
            chunk_id = insert_legal_chunk(
                legal_source_id=source_id,
                section=norm["section"],
                title=norm["title"],
                text=text,
                status=norm["status"],
                valid_from=norm["valid_from"],
                valid_to=norm["valid_to"],
                retrieved_at=norm["retrieved_at"],
                embedding=embedding
            )

            inserted_count += 1

            print(
                f"Inserted {norm['law']} "
                f"{norm['section']} "
                f"with chunk ID {chunk_id}"
            )

            logger.info(
                f"Inserted {norm['law']} "
                f"{norm['section']} "
                f"chunk_id={chunk_id}"
            )

        except Exception as error:

            # One failed norm should not stop the full bulk ingestion.
            #
            # We record the error and continue with the next norm.
            error_count += 1

            print(
                f"ERROR while processing "
                f"{law} {norm_info['ref']}: {error}"
            )

            logger.error(
                f"Error processing "
                f"{law} {norm_info['ref']}: {error}"
            )

            continue

    # Final summary of the ingestion process.
    print("\n==============================")
    print("INGESTION SUMMARY")
    print("==============================")
    print("Law:", law)
    print("Selected:", len(selected_norms))
    print("Processed successfully:", inserted_count)
    print("Skipped:", skipped_count)
    print("Errors:", error_count)

    logger.info(
        f"Ingestion completed | "
        f"law={law} | "
        f"selected={len(selected_norms)} | "
        f"successful={inserted_count} | "
        f"skipped={skipped_count} | "
        f"errors={error_count}"
    )