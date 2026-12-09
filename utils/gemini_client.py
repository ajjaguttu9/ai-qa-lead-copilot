
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
# MODEL = os.getenv("GEMINI_MODEL", "gemini-4-hydrogen")
MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)

print("Gemini model being used:", MODEL)

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing in .env")

client = genai.Client(api_key=API_KEY)


def ask_gemini(prompt: str, response_schema):
    """Send a prompt to Gemini and return structured JSON data."""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=response_schema,
            temperature=0.2
        )
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response")

    return response_schema.model_validate_json(response.text)
