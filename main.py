from fastapi import FastAPI

from schemas import QuizQuestion, QuizRequest, QuizResponse

app = FastAPI(title="exam-prep-fastapi")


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
