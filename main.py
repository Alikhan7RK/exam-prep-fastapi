from fastapi import FastAPI, HTTPException

from schemas import QuizRequest, QuizResponse
from services.quiz import build_quiz

app = FastAPI(title="exam-prep-fastapi")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/generate-quiz", response_model=QuizResponse)
def generate_quiz(request: QuizRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text must not be empty.")
    return QuizResponse(questions=build_quiz(request.text, request.num_questions))
