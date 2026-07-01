import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # Loads variables from .env
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=OPENAI_API_KEY)
# client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])


def generate_financial_coaching(financial_summary: dict, user_message: str) -> str:
    prompt = f""""
you are an AI wealth coach.
use financial summary below to provide personalized advice.

Finacial Summary:
    {financial_summary}
User Question:
    {user_message}
Give practical, actionable, and easy-to-understand recommendations.
    """
    response = client.responses.create(model="gpt-5-mini", input=prompt)
    return response.output_text
