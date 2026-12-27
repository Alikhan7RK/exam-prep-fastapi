import re

from fastapi import FastAPI

from schemas import QuizQuestion, QuizRequest, QuizResponse

app = FastAPI(title="exam-prep-fastapi")

BLANK = "_____"
MIN_WORDS = 3


def split_sentences(text):
    # Split after ., ! or ? followed by whitespace, and at line breaks.
    parts = re.split(r"(?<=[.!?])\s+|\n+", text)
    # Drop bullet markers and surrounding whitespace from each part.
    sentences = [re.sub(r"^\s*[-*•]\s+", "", part).strip() for part in parts]
    return [sentence for sentence in sentences if sentence]


def make_question(sentence):
    # Words are runs of letters, optionally joined by hyphens or apostrophes.
    words = re.findall(r"\b[^\W\d_]+(?:[-'’][^\W\d_]+)*\b", sentence)
    # Very short sentences, such as headings, do not give enough context.
    if len(words) < MIN_WORDS:
        return None
    answer = max(words, key=len)
    # Blank every occurrence so the answer is not visible elsewhere.
    question = re.sub(rf"\b{re.escape(answer)}\b", BLANK, sentence, flags=re.IGNORECASE)
    return QuizQuestion(question=question, answer=answer)


def build_quiz(text, num_questions):
    questions = []
    for sentence in split_sentences(text):
        if len(questions) >= num_questions:
            break
        question = make_question(sentence)
        if question is not None:
            questions.append(question)
    return questions


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/generate-quiz", response_model=QuizResponse)
def generate_quiz(request: QuizRequest):
    return QuizResponse(questions=build_quiz(request.text, request.num_questions))
