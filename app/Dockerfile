FROM python:3.13 AS builder

ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN apt-get update && \
    apt-get install -y --no-install-recommends gcc build-essential netcat-openbsd dos2unix && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

COPY wait-for-all.sh .
RUN dos2unix wait-for-all.sh && chmod +x wait-for-all.sh

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src ./src
