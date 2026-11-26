# from src.legal_ai.legal_sources.nulegal_client import search_laws


# result = search_laws(
#     query="Bauvertrag",
#     limit=5
# )

# print(result)

# from src.legal_ai.legal_sources.nulegal_client import search_laws
# from src.legal_ai.legal_sources.legal_source_parser import parse_search_results


# result = search_laws(
#     query="Bauvertrag",
#     limit=5
# )

# sources = parse_search_results(result)

# for source in sources:
#     print("\n--------------------")
#     print(source)

# from src.legal_ai.legal_sources.nulegal_client import get_norm


# result = get_norm(
#     law="BGB",
#     reference="650h"
# )

# print(result)





from src.legal_ai.legal_sources.nulegal_client import get_norm
from src.legal_ai.legal_sources.legal_source_parser import parse_norm


raw_norm = get_norm(
    law="BGB",
    reference="650h"
)

norm = parse_norm(raw_norm)

print(norm)

# CONTRACT CHUNKS
# {
#   document,
#   section,
#   title,
#   text,
#   type
# }

# LEGAL CHUNKS
# {
#   law,
#   section,
#   title,
#   text,
#   status,
#   source_url,
#   ...
# }