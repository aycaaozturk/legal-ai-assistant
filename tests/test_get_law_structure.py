from src.legal_ai.legal_sources.nulegal_client import get_law


result = get_law("BGB")

print("Top-level keys:")
print(result.keys())