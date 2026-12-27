from fastapi import FastAPI

from schemas import QuizRequest, QuizResponse
from services.quiz import build_quiz

app = FastAPI(title="exam-prep-fastapi")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/generate-quiz", response_model=QuizResponse)
def generate_quiz(request: QuizRequest):
    return QuizResponse(questions=build_quiz(request.text, request.num_questions))
