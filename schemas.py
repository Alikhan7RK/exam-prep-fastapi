from pydantic import BaseModel


class QuizRequest(BaseModel):
    text: str
    num_questions: int


class QuizQuestion(BaseModel):
    question: str
    answer: str


class QuizResponse(BaseModel):
    questions: list[QuizQuestion]
