from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="exam-prep-fastapi")


class QuizRequest(BaseModel):
    text: str
    num_questions: int


@app.get("/health")
def health():
    return {"status": "ok"}
