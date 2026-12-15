FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends alsa-utils tzdata && rm -rf /var/lib/apt/lists/*
WORKDIR /app
CMD ["python3", "-u", "/app/alarmd.py"]
