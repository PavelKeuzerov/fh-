import os
import requests
from dotenv import load_dotenv

load_dotenv()

WEBHOOK_URL = os.getenv("WEBHOOK_URL")


def send_slack_message(text: str):
    if not WEBHOOK_URL:
        raise ValueError("WEBHOOK_URL not set in .env")

    payload = {"text": text}
    response = requests.post(WEBHOOK_URL, json=payload)
    response.raise_for_status()
