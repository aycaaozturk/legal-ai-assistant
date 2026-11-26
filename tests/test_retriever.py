from src.legal_ai.rag.text_splitter import split_text_by_paragraph
from src.legal_ai.rag.retriever import retrieve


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

chunks = split_text_by_paragraph(  # list of chunks
    legal_text
)
query = "Wann kann ein Bauvertrag gekündigt werden?"


results = retrieve(
    query=query,
    chunks=chunks,
    top_k=3
)

for chunk, score in results:
    print("\n--- Result ---")
    print("Score:", score)
    print("Text:", chunk)