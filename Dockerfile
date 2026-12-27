FROM python:3.14-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install dependencies first so this layer is cached between code changes.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY main.py config.py schemas.py ./
COPY services ./services

# Run as an unprivileged user.
RUN useradd --create-home appuser
USER appuser

EXPOSE 8000

# Hosts such as Render provide PORT; default to 8000 elsewhere.
CMD ["sh", "-c", "exec uvicorn main:app --host 0.0.0.0 --port ${PORT:-8000}"]
