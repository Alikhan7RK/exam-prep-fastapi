from fastapi import FastAPI

app = FastAPI(title="exam-prep-fastapi")


@app.get("/health")
def health():
    return {"status": "ok"}
