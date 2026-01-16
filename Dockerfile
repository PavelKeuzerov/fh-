
FROM mcr.microsoft.com/playwright/python:v1.52.0-noble

WORKDIR /app

COPY . /app

RUN pip install --upgrade pip
RUN pip install -r requirements.txt

RUN apt-get update && apt-get install -y \
    wget \
    curl \
    libnss3 \
    libatk1.0-0 \
    libcups2 \
    libxcomposite1 \
    libxdamage1 \
    libxrandr2 \
    libgbm1 \
    libpango-1.0-0 \
    fonts-liberation \
    fonts-dejavu \
    && rm -rf /var/lib/apt/lists/*

RUN playwright install

ENV PLAYWRIGHT_BROWSERS_PATH=/ms-playwright

CMD ["python", "run_quiz.py"]
