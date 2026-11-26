from src.legal_ai.rag.embedding_client import embed_text


text = "Kündigung eines Bauvertrags"

vector = embed_text(text)

print("Type:", type(vector))
print("Vector length:", len(vector))
print("First 10 values:", vector[:10])