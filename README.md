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
