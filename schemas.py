from pydantic import BaseModel, Field


class QuizRequest(BaseModel):
    text: str
    num_questions: int = Field(ge=1, le=20)


class QuizQuestion(BaseModel):
    question: str
    answer: str


class QuizResponse(BaseModel):
    questions: list[QuizQuestion]
