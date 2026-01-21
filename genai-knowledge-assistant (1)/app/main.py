from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="GenAI Knowledge Assistant")

class Query(BaseModel):
    question: str

@app.post("/ask")
def ask(q: Query):
    return {"answer": "This is a demo response"}
