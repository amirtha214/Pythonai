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

messages = [
    {
        "role": "system",
        "content": "You are a Python tutor for beginners. Explain simply."
    }
]

def chat(question):
    messages.append({
        "role": "user",
        "content": question
    })

    payload = {
        "model": "openai/gpt-oss-120b",
        "messages": messages
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    answer = response.json()["choices"][0]["message"]["content"]

    messages.append({
        "role": "assistant",
        "content": answer
    })

    return answer


# First question
turn_1 = chat(
    "How do I loop through ['apple', 'milk', 'rice', 'maggi', 'mushroom']?"
)

print("Chat Turn 1:")
print(turn_1)

# Follow-up question
turn_2 = chat(
    "How do I print only items starting with 'm'?"
)

print("\nChat Turn 2 (remembers Turn 1):")
print(turn_2)