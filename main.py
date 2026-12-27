from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="exam-prep-fastapi")


class QuizRequest(BaseModel):
    text: str
    num_questions: int


class QuizQuestion(BaseModel):
    question: str
    answer: str


class QuizResponse(BaseModel):
    questions: list[QuizQuestion]


@app.get("/health")
def health():
    return {"status": "ok"}
