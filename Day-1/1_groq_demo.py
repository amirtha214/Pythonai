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

payload = {
    "model": "openai/gpt-oss-120b",
    "messages": [
        {
            "role": "user",
            "content": "Explain Artificial Intelligence in simple words"
        }
    ]
}

response = requests.post(
    url,
    headers=headers,
    json=payload
)

print(response.json()["choices"][0]["message"]["content"])