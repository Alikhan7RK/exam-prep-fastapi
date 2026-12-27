"""Generate fill-in-the-blank questions from lecture notes."""

import re

from schemas import QuizQuestion

BLANK = "_____"
MIN_WORDS = 3


def split_sentences(text: str) -> list[str]:
    """Split notes into clean, non-empty sentences."""
    # Split after ., ! or ? followed by whitespace, and at line breaks.
    parts = re.split(r"(?<=[.!?])\s+|\n+", text)
    # Drop bullet markers and surrounding whitespace from each part.
    sentences = [re.sub(r"^\s*[-*•]\s+", "", part).strip() for part in parts]
    return [sentence for sentence in sentences if sentence]


def make_question(sentence: str) -> QuizQuestion | None:
    """Blank out the longest word, or return None if the sentence is too short."""
    # Words are runs of letters, optionally joined by hyphens or apostrophes.
    words = re.findall(r"\b[^\W\d_]+(?:[-'’][^\W\d_]+)*\b", sentence)
    # Very short sentences, such as headings, do not give enough context.
    if len(words) < MIN_WORDS:
        return None
    answer = max(words, key=len)
    # Blank every occurrence so the answer is not visible elsewhere.
    question = re.sub(rf"\b{re.escape(answer)}\b", BLANK, sentence, flags=re.IGNORECASE)
    return QuizQuestion(question=question, answer=answer)


def build_quiz(text: str, num_questions: int) -> list[QuizQuestion]:
    """Build up to num_questions questions, in the order they appear in the notes."""
    questions: list[QuizQuestion] = []
    for sentence in split_sentences(text):
        if len(questions) >= num_questions:
            break
        question = make_question(sentence)
        if question is not None:
            questions.append(question)
    return questions
