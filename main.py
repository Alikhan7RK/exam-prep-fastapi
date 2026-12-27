"""FastAPI application and routes for the quiz service."""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from config import settings
from schemas import QuizRequest, QuizResponse
from services.quiz import build_quiz

app = FastAPI(title="exam-prep-fastapi")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_origin],
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> dict[str, str]:
    """Report that the service is running."""
    return {"status": "ok"}


@app.post("/generate-quiz", response_model=QuizResponse)
def generate_quiz(request: QuizRequest) -> QuizResponse:
    """Generate fill-in-the-blank questions from lecture notes."""
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text must not be empty.")
    return QuizResponse(questions=build_quiz(request.text, request.num_questions))
