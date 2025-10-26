FROM python:3.11-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    libpq-dev \
    netcat-openbsd \
    && apt-get clean

WORKDIR /code

COPY requirements.txt .

RUN pip install -r requirements.txt