from src.legal_ai.rag.embedding_client import embed_text
from src.legal_ai.rag.similarity import cosine_similarity


text_a = "Kündigung eines Bauvertrags"
text_b = "Beendigung eines Vertrags durch den Auftragnehmer"
text_c = "Das Unternehmen verkauft neue Fahrzeuge"

vector_a = embed_text(text_a)
vector_b = embed_text(text_b)
vector_c = embed_text(text_c)

similarity_ab = cosine_similarity(vector_a, vector_b)
similarity_ac = cosine_similarity(vector_a, vector_c)

print("A-B similarity:", similarity_ab)
print("A-C similarity:", similarity_ac)