import os
import requests


JEV_API_URL = "https://jev-ai.org/api/v1/systemone/"
JEV_MODEL = "jev-1.13"


def evaluate_relevance(
    question: str,
    law: str,
    section: str,
    title: str,
    legal_passage: str
) -> float:
    """
    Uses Jev to evaluate whether a legal passage is directly relevant
    for answering a given legal question.

    Returns a value between 0 and 1:
    - close to 1 -> directly relevant
    - close to 0 -> not directly relevant
    """

    api_key = os.getenv("JEV_API_KEY")

    if not api_key:
        raise ValueError(
            "JEV_API_KEY environment variable is not set."
        )

    # Give Jev both the legal text and its metadata.
    state = (
        f"User question:\n{question}\n\n"
        f"Legal source:\n"
        f"Law: {law}\n"
        f"Section: {section}\n"
        f"Title: {title}\n"
        f"Text: {legal_passage}"
    )

    payload = {
        "model": JEV_MODEL,
        "state": state,
        "questions": {
            "is_relevant": {
                "type": "noul",
                "instructions": (
                    "Does this legal provision directly apply to the "
                    "specific legal situation described in the user's "
                    "question and provide evidence for answering it? "
                    "Do not consider a provision directly relevant merely "
                    "because it contains similar terminology."
                )
            }
        }
    }

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    response = requests.post(
        JEV_API_URL,
        headers=headers,
        json=payload,
        timeout=30
    )

    response.raise_for_status()

    result = response.json()

    return result["answers"]["is_relevant"]["noul"]