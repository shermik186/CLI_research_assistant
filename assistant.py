from dotenv import load_dotenv
from pathlib import Path
from openai import OpenAI
from pydantic import BaseModel
import os

load_dotenv(dotenv_path=Path(__file__).resolve().parent / ".env")
client = OpenAI(api_key=os.getenv("API_KEY"))

class Output(BaseModel):
    summary: str
    key_points:list[str]
    follow_ups :list[str]


def get_response(history):

    response =client.responses.parse(
        model="gpt-5.4-mini",
        input=history,
        store=False,
        include=["reasoning.encrypted_content"],
        text_format=Output,
    )
    return response