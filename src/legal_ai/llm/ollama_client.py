import requests

ollama_url = "http://localhost:11434/api/chat"
model_name = "qwen3:1.7b"

def chat(messages : list[dict[str, str]]) -> str:
    data={
        "model" : model_name,
         "messages" : messages,
         "stream" : False
    }

    response = requests.post(ollama_url, json=data) # send data to this url
    response.raise_for_status() # raise error if not found etc.

    result = response.json()  # json into python object (dictionary)
    return result["message"]["content"] #returns value of content of message


  