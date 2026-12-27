"""Request and response models for the quiz API."""

from pydantic import BaseModel, Field


class QuizRequest(BaseModel):
    """Lecture notes and the number of questions to generate."""

    text: str
    num_questions: int = Field(ge=1, le=20)


class QuizQuestion(BaseModel):
    """A question with a blank and the word that fills it."""

    question: str
    answer: str


class QuizResponse(BaseModel):
    """The generated quiz."""

    questions: list[QuizQuestion]
