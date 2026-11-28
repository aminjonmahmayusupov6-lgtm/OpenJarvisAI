FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

RUN apt-get update \
    && apt-get install -y --no-install-recommends ffmpeg \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY integrations/jarvis_uzbek/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY integrations/jarvis_uzbek /app/integrations/jarvis_uzbek
WORKDIR /app
CMD ["python", "integrations/jarvis_uzbek/main.py"]
