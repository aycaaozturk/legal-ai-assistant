# embeds text chunks (=info, document, data we gave),
# embeds the query as well (user question)
# calculates the similarity between query and chunks 
# returns the top-k most similar chunks (info bits)


from src.legal_ai.rag.embedding_client import embed_text
from src.legal_ai.rag.similarity import cosine_similarity

def get_score(item):  # takes tuple in our case
    return item[1]    # returns 1. index of tuple

def retrieve(                 #input 
        query : str,          # user question
        chunks : list[str],   # info
        top_k : int = 3      

) -> list[tuple[str,float]]:
    
        query_vector = embed_text(query)  # embeds question
        results = []

        for chunk in chunks:
           chunk_vector = embed_text(chunk) # embeds info

           score = cosine_similarity(   # computes similarity
            query_vector,
            chunk_vector
        )

           results.append((chunk, score))  # lists similarity scores tuple(str,float)

        results.sort(   # sorts from ascending
        key=get_score, # key : consider this while sorting
        # not get_score() because we dont give function's result
        # sort function gives every element into  get_score function (element/item: tuple)

        reverse=True
    )

        return results[:top_k] # stop at top_k. index 

