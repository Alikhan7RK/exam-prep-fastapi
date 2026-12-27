import re

from fastapi import FastAPI

from schemas import QuizQuestion, QuizRequest, QuizResponse

app = FastAPI(title="exam-prep-fastapi")


def split_sentences(text):
    # Split after ., ! or ? followed by whitespace, and at line breaks.
    parts = re.split(r"(?<=[.!?])\s+|\n+", text)
    # Drop bullet markers and surrounding whitespace from each part.
    sentences = [re.sub(r"^\s*[-*•]\s+", "", part).strip() for part in parts]
    return [sentence for sentence in sentences if sentence]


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
