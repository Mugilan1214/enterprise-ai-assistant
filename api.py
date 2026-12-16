from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from rag_engine import ask_question


app = FastAPI(title="Enterprise AI Knowledge Assistant")


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {"message": "Enterprise AI Assistant is running"}


@app.post("/ask")
def ask(request: QuestionRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    result = ask_question(request.question)

    if result["status"] == "error":
        raise HTTPException(
            status_code=503,
            detail=result["answer"]
        )

    return result