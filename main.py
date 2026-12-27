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


@app.post("/generate-quiz", response_model=QuizResponse)
def generate_quiz(request: QuizRequest):
    questions = [
        QuizQuestion(question=f"Sample question {number}?", answer=f"Sample answer {number}")
        for number in range(1, request.num_questions + 1)
    ]
    return QuizResponse(questions=questions)
