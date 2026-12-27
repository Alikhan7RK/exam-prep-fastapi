# exam-prep-fastapi

A small FastAPI microservice that generates quizzes from lecture notes for the exam-prep app.

## Run locally

These steps are for Windows (PowerShell). You need Python 3.10 or newer.

1. Create and activate a virtual environment:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks the activation script, run `Set-ExecutionPolicy -Scope Process RemoteSigned` first, or use `venv\Scripts\activate.bat` in Command Prompt.

2. Install the dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Start the server:

   ```powershell
   uvicorn main:app --reload
   ```

The API runs at http://127.0.0.1:8000 and the interactive docs are at http://127.0.0.1:8000/docs.

## Endpoints

### `GET /health`

Checks that the service is running.

Response `200`:

```json
{"status": "ok"}
```

### `POST /generate-quiz`

Turns lecture notes into fill-in-the-blank questions by hiding the longest word in each sentence.

| Field | Type | Rules |
| --- | --- | --- |
| `text` | string | Must not be empty |
| `num_questions` | integer | From 1 to 20 |

Request:

```json
{
  "text": "Mitochondria produce energy. The cell membrane controls transport.",
  "num_questions": 2
}
```

Response `200`:

```json
{
  "questions": [
    {"question": "_____ produce energy.", "answer": "Mitochondria"},
    {"question": "The cell membrane controls _____.", "answer": "transport"}
  ]
}
```

Each sentence gives at most one question, and sentences with fewer than three words are skipped. The response can therefore contain fewer questions than requested.

Errors:

- `400` when `text` is empty or only whitespace: `{"detail": "Text must not be empty."}`
- `422` when a field is missing, has the wrong type, or `num_questions` is outside 1 to 20

Example call from PowerShell:

```powershell
$body = @{ text = "Mitochondria produce energy."; num_questions = 1 } | ConvertTo-Json
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/generate-quiz -ContentType "application/json" -Body $body
```
