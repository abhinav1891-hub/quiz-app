import os
import json
import time
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODELS = [
    "gemini-3.1-flash-lite",
    "gemini-3.5-flash-lite",
    "gemini-3.8-flash",
]


def build_prompt(topic, count):
    return f"""Create {count} multiple-choice questions about: {topic}
Each question must have exactly 4 options and exactly one correct answer.
Return JSON only, in this format:
{{"questions": [{{"question": "...", "options": ["...", "...", "...", "..."], "correct_index": 0, "explanation": "..."}}]}}"""


def validate(data):
    questions = data["questions"]
    if not isinstance(questions, list) or not questions:
        raise ValueError("No questions returned")
    for q in questions:
        if len(q["options"]) != 4:
            raise ValueError("A question does not have 4 options")
        if q["correct_index"] not in (0, 1, 2, 3):
            raise ValueError("A question has an invalid correct answer")


def generate_quiz(topic, count=5):
    prompt = build_prompt(topic, count)
    for model in MODELS:
        for attempt in range(2):
            try:
                response = client.models.generate_content(
                    model=model,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json"
                    ),
                )
                data = json.loads(response.text)
                validate(data)
                return data
            except errors.ServerError:
                time.sleep(3)
            except errors.ClientError:
                break
            except (ValueError, KeyError, TypeError):
                continue
    raise RuntimeError("Could not generate a valid quiz right now")