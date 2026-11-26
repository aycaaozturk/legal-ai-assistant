def build_rag_prompt(query: str, context: str) -> str:
    return f"""
Beantworte die folgende Frage ausschließlich auf Grundlage
der bereitgestellten Informationen.

Frage:
{query}

Bereitgestellte Informationen:
{context}

Wichtige Regeln:

- Verwende ausschließlich Informationen, die ausdrücklich
  im bereitgestellten Kontext stehen.

- Leite keine neuen rechtlichen Voraussetzungen,
  Kausalzusammenhänge oder Schlussfolgerungen ab,
  wenn diese nicht ausdrücklich im Kontext genannt werden.

- Behandle verschiedene Textabschnitte nicht automatisch
  als miteinander zusammenhängend.

- Füge keine Beispiele, Gesetze, Paragraphen oder sonstige
  Informationen aus deinem eigenen Wissen hinzu.

- Wenn die Informationen nicht ausreichen, sage dies
  ausdrücklich und stelle keine Vermutungen an.
"""

def build_contract_analysis_prompt(
    contract_clause: dict,
    legal_context: str
) -> str:
    """
    Builds a grounded prompt for analyzing one contract clause
    using retrieved legal provisions.
    """

    return f"""
Analysiere die folgende Vertragsklausel ausschließlich auf Grundlage
der bereitgestellten gesetzlichen Bestimmungen.

Vertragsart:
{contract_clause["document_type"]}

Klausel:
{contract_clause["section"]} - {contract_clause["title"]}

Klauseltext:
{contract_clause["text"]}

Bereitgestellte gesetzliche Bestimmungen:
{legal_context}

Wichtige Regeln:

- Verwende ausschließlich die bereitgestellten gesetzlichen Bestimmungen.

- Verwende kein zusätzliches rechtliches Wissen aus deinem
  eigenen Wissen.

- Eine bereitgestellte gesetzliche Bestimmung ist nicht automatisch
  auf die Vertragsklausel anwendbar, nur weil sie durch die
  semantische Suche gefunden wurde.

- Stelle keine rechtliche Verbindung zwischen der Vertragsklausel
  und einer gesetzlichen Bestimmung her, wenn diese Verbindung
  aus den bereitgestellten Texten nicht ausreichend begründet
  werden kann.

- Erfinde keine Gesetze, Paragraphen, Urteile oder Tatsachen.

- Wenn die bereitgestellten Informationen für eine sichere
  Beurteilung nicht ausreichen, sage dies ausdrücklich.

Strukturiere die Antwort wie folgt:

1. Zusammenfassung

2. Auffällige oder mögliche riskante Punkte

3. Begründung anhand der bereitgestellten gesetzlichen Bestimmungen

4. Verbesserungsvorschläge

5. Fehlende oder unklare Informationen

6. Unsicherheit
"""