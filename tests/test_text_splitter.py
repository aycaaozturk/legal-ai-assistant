from src.legal_ai.rag.text_splitter import split_text

text = """
Ein Bauvertrag regelt die Rechte und Pflichten der Vertragsparteien.
Der Auftragnehmer verpflichtet sich zur vereinbarten Bauleistung.
Der Auftraggeber verpflichtet sich zur vereinbarten Vergütung.
Bei Unklarheiten sollten die Vertragsbedingungen geprüft werden.
"""

chunks = split_text(text,100,20)

for index, chunk in enumerate(chunks):
    
    print(f"\n--- Chunk {index + 1} ---")
    print(chunk)