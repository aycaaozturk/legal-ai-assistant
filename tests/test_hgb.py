from src.legal_ai.legal_sources.nulegal_client import get_law


# Check whether nu:legal uses "HGB" as the identifier
# for the Handelsgesetzbuch.
law_data = get_law("HGB")


print("Slug:", law_data.get("slug"))
print("JURABK:", law_data.get("jurabk"))
print("Title:", law_data.get("title"))
print("Short title:", law_data.get("short_title"))
print("Status:", law_data.get("status"))

# Check how many norm entries the API provides.
norms = law_data.get("norms", [])

print("Number of norms:", len(norms))