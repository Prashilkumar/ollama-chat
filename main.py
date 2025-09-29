from fastapi import FastAPI
from pydantic import BaseModel
import ollama
import os

app = FastAPI()

ollama_host = os.getenv("OLLAMA_HOST",'http://localhost:11434')
ollama_client = ollama.Client(host=ollama_host)

class Query(BaseModel):
    prompt:str
    model:str ='gemma3:1b'



@app.post("/chat")
def chat_with_ollama(query:Query):
    
    response = ollama_client.chat(
        model=query.model,   # use a model you have pulled, e.g., "gemma:2b" or "llama3"
        messages=[
            {"role": "user", "content": query.prompt},
        ],
    )
    return {'reply':response['message']['content']}
