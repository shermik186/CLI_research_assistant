from dotenv import load_dotenv
from pathlib import Path
from openai import OpenAI
import os

load_dotenv(dotenv_path=Path(__file__).resolve().parent / ".env")
client = OpenAI(api_key=os.getenv("API_KEY"))


def get_response(history):

    response =client.responses.create(
        model="gpt-5.4-mini",
        input=history,
        store=False,
        include=["reasoning.encrypted_content"],
    )
    return response