FROM python:3.14-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PORT=7860

WORKDIR /app

COPY requirements.txt ./
RUN pip install --upgrade pip && pip install -r requirements.txt

COPY . .

EXPOSE 7860

# Hugging Face Spaces usa 7860; Render inyecta PORT automáticamente.
CMD ["sh", "-c", "shiny run app.py --host 0.0.0.0 --port ${PORT}"]
