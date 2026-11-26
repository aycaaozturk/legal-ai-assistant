from src.legal_ai.legal_sources.nulegal_client import get_law


# Test which identifier nu:legal uses for BauGB.
law_data = get_law("BBauG")


print("Slug:", law_data.get("slug"))
print("JURABK:", law_data.get("jurabk"))
print("Title:", law_data.get("title"))
print("Short title:", law_data.get("short_title"))
print("Status:", law_data.get("status"))

# Number of norms contained in the law.
norms = law_data.get("norms", [])

print("Number of norms:", len(norms))