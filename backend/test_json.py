# import os
# import time
# from dotenv import load_dotenv
# from google import genai
# from google.genai import errors

# load_dotenv()

# client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# MODELS = [
#     "gemini-3.1-flash-lite",
#     "gemini-3.5-flash-lite",
#     "gemini-3.8-flash",
# ]

# PROMPT = "Create 3 multiple-choice questions about the solar system."

# done = False
# for model in MODELS:
#     for attempt in range(1, 3):
#         try:
#             response = client.models.generate_content(model=model, contents=PROMPT)
#             print(f"Worked with: {model}\n")
#             print(response.text)
#             done = True
#             break
#         except errors.ServerError:
#             print(f"{model} busy (attempt {attempt}). Waiting...")
#             time.sleep(4)
#         except errors.ClientError as e:
#             print(f"{model} problem: {e}")
#             break
#     if done:
#         break

# if not done:
#     print("All models failed. Check the messages above.")



import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = "gemini-3.1-flash-lite"

PROMPT = """Create 3 multiple-choice questions about the solar system.
Each question must have exactly 4 options and exactly one correct answer.
Return JSON only, in this format:
{"questions": [{"question": "...", "options": ["...", "...", "...", "..."], "correct_index": 0, "explanation": "..."}]}"""

response = client.models.generate_content(
    model=MODEL,
    contents=PROMPT,
    config=types.GenerateContentConfig(response_mime_type="application/json"),
)

data = json.loads(response.text)

for number, q in enumerate(data["questions"], start=1):
    if len(q["options"]) != 4:
        raise ValueError(f"Question {number} does not have 4 options")
    if not 0 <= q["correct_index"] <= 3:
        raise ValueError(f"Question {number} has an invalid correct answer")

    print(f"{number}. {q['question']}")
    for letter, option in zip("ABCD", q["options"]):
        print(f"   {letter}) {option}")
    print(f"   Answer: {'ABCD'[q['correct_index']]}")
    print(f"   Why: {q['explanation']}\n")