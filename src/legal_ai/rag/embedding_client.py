# gives the text to the embedding model and returns a vector

import requests

# ollama_embedding_url = "http://localhost:11434/api/embed"
# model =  "all-minilm"

# def embed_text(text : str) ->list[float] :
#      data = {
#           "model" : model,
#           "input" : text
#      }
    
#      response = requests.post(ollama_embedding_url, json=data)
#      response.raise_for_status()
#      result = response.json()
#      return result["embeddings"][0]

#------------------------------------------------------------------------------------------------
# def embed_text(text: str) -> list[float]:

#     if not text or not text.strip():
#         raise ValueError("Cannot create embedding from empty text.")

#     data = {
#         "model": model,
#         "input": text
#     }

#     response = requests.post(
#         ollama_embedding_url,
#         json=data,
#         timeout=30
#     )

#     response.raise_for_status()

#     result = response.json()

#     embeddings = result.get("embeddings", [])

#     if not embeddings:
#         raise ValueError(
#             "Embedding model returned no embedding."
#         )

#     return embeddings[0]

#---------------------------------------------------------------------------------------------------




def embed_text(text: str) -> list[float]:
    """
    Converts text into an embedding vector using
    the local Ollama embedding model.
    """

    # Empty text cannot produce a useful embedding.
    if not text or not text.strip():
        raise ValueError("Cannot create embedding from empty text.")

    url = "http://localhost:11434/api/embed"

    data = {
        "model": "all-minilm",
        "input": text
    }

    response = requests.post(
        url,
        json=data,
        timeout=30
    )

    # Raises an error if the HTTP request was unsuccessful.
    response.raise_for_status()

    result = response.json()

    # The API normally returns:
    #
    # {
    #     "embeddings": [
    #         [0.01, -0.03, ...]
    #     ]
    # }
    embeddings = result.get("embeddings", [])

    # Protect against an unexpected empty response:
    # {"embeddings": []}
    if not embeddings:
        raise ValueError(
            "Embedding model returned no embedding."
        )

    # embeddings[0] is the actual embedding vector.
    return embeddings[0]
    