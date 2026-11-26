from src.legal_ai.decision.jev_client import evaluate_relevance


question = (
    "Welche Form braucht die Kündigung "
    "eines Bauvertrags?"
)


# ----------------------------------------------------------
# Relevant passage
# ----------------------------------------------------------

relevant_score = evaluate_relevance(
    question=question,
    law="BGB",
    section="§ 650h",
    title="Schriftform der Kündigung",
    legal_passage=(
        "Die Kündigung des Bauvertrags bedarf "
        "der schriftlichen Form."
    )
)

print("Relevant passage score:", relevant_score)


# ----------------------------------------------------------
# Irrelevant passage
# ----------------------------------------------------------

irrelevant_score = evaluate_relevance(
    question=question,
    law="TEST",
    section="§ 1",
    title="Geschäftsführung",
    legal_passage=(
        "Die Gesellschaft hat einen oder mehrere Geschäftsführer."
    )
)

print("Irrelevant passage score:", irrelevant_score)