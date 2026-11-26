from src.legal_ai.rag.text_splitter import split_text_by_paragraph
from src.legal_ai.rag.retriever import retrieve
from src.legal_ai.llm.ollama_client import chat
from src.legal_ai.prompts.system_prompts import legal_system_prompt
from src.legal_ai.prompts.rag_prompts import build_rag_prompt


legal_text = """
Der Auftragnehmer verpflichtet sich zur vertragsgemäßen Ausführung
der vereinbarten Bauleistung.

Der Auftraggeber verpflichtet sich zur Zahlung der vereinbarten
Vergütung innerhalb der festgelegten Frist.

Eine Kündigung des Vertrags kann unter bestimmten Voraussetzungen
durch eine Vertragspartei erfolgen.

Für Mängel der Bauleistung können Gewährleistungsansprüche bestehen.

Bei verspäteter Zahlung können zusätzliche rechtliche Folgen entstehen.
"""



chunks = split_text_by_paragraph(legal_text)



query = "Wann kann ein Bauvertrag gekündigt werden?"

# find closest answers
results = retrieve(
    query=query,
    chunks=chunks,
    top_k=3
)


# 4. Bulunan parçaları tek bir context haline getir
context = "\n\n".join(
    chunk
    for chunk, score in results
)


# 5. RAG prompt'unu oluştur
rag_prompt = build_rag_prompt(
    query=query,
    context=context
)


# 6. Qwen'e gönderilecek mesajları hazırla
messages = [
    {
        "role": "system",
        "content": legal_system_prompt
    },
    {
        "role": "user",
        "content": rag_prompt
    }
]


# 7. Qwen'den cevap al
answer = chat(messages)


# 8. Sonuçları ekrana yazdır
print("\n--- Retrieved Context ---")
print(context)

print("\n--- AI Answer ---")
print(answer)