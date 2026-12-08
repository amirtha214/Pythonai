import requests
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

url = "https://api.groq.com/openai/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

def ask_ai(question):
    payload = {
        "model": "openai/gpt-oss-120b",
        "messages": [
            {
                "role": "system",
                "content": "You are a Python tutor for beginners."
            },
            {
                "role": "user",
                "content": question
            }
        ]
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    return response.json()["choices"][0]["message"]["content"]


# First API call
response_1 = ask_ai("What is a Python list?")

print("Call 1 (List):")
print(response_1)
print("-" * 40)

# Second API call
response_2 = ask_ai("What is a Python dictionary?")

print("Call 2 (Dictionary):")
print(response_2)
print("-" * 40)