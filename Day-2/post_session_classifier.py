import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")
MODEL = "openai/gpt-oss-120b"

URL = "https://api.groq.com/openai/v1/chat/completions"

# Five fictional support tickets
tickets = [
    {
        "ticket": "Payment was deducted twice from my bank account.",
        "expected": "Billing"
    },
    {
        "ticket": "The website is not opening. It shows an error.",
        "expected": "Technical"
    },
    {
        "ticket": "I forgot my password and cannot log in.",
        "expected": "Account"
    },
    {
        "ticket": "I want a refund for my cancelled order.",
        "expected": "Billing"
    },
    {
        "ticket": "How can I contact customer support?",
        "expected": "General"
    }
]

categories = ["Billing", "Technical", "Account", "General"]

# Zero-shot prompt
zero_shot = """
You are a support ticket classifier.
Classify the customer ticket into one category:
Billing, Technical, Account, General.

Return only valid JSON in this format:
{"category": "Billing", "reason": "short reason"}
"""

# Few-shot prompt
few_shot = """
You are a support ticket classifier.

Examples:
Ticket: Payment failed but money was deducted.
Output: {"category":"Billing","reason":"Payment issue"}

Ticket: App crashes when opening.
Output: {"category":"Technical","reason":"App issue"}

Ticket: I cannot access my account.
Output: {"category":"Account","reason":"Login issue"}

Ticket: What are your office timings?
Output: {"category":"General","reason":"General enquiry"}

Classify the new ticket into:
Billing, Technical, Account, General.

Return only valid JSON:
{"category":"category name","reason":"short reason"}
"""

# ISON structured prompt
ison_prompt = """
I - INSTRUCTION:
You are a customer support ticket classifier.

S - SITUATION:
Customers submit different problems and need correct support routing.

O - OBJECTIVE:
Classify each ticket into Billing, Technical, Account or General.

N - OUTPUT:
Return only valid JSON with:
category and reason.

Example:
{"category":"Technical","reason":"Website error"}

Do not add markdown or extra text.
"""

def classify(prompt, ticket):
    if not API_KEY:
        raise ValueError("GROQ_API_KEY missing in .env file")

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": prompt},
            {"role": "user", "content": ticket}
        ],
        "temperature": 0
    }

    response = requests.post(
        URL, headers=headers, json=data, timeout=60
    )

    response.raise_for_status()

    result = response.json()
    answer = result["choices"][0]["message"]["content"]

    try:
        # Extract JSON even if the model adds extra text
        start = answer.find("{")
        end = answer.rfind("}") + 1
        if start == -1 or end == 0:
            raise ValueError("JSON not found")

        parsed = json.loads(answer[start:end])

        valid = (
            isinstance(parsed, dict)
            and isinstance(parsed.get("category"), str)
            and parsed["category"] in categories
            and isinstance(parsed.get("reason"), str)
        )

        if not valid:
            return None, False

        return parsed, True

    except (ValueError, json.JSONDecodeError):
        return None, False


def run_test(name, prompt):
    print("\n==========", name, "==========")

    correct = 0
    valid_json = 0

    for i, item in enumerate(tickets, 1):
        result, valid = classify(prompt, item["ticket"])

        if valid:
            valid_json += 1
            predicted = result["category"]

            if predicted == item["expected"]:
                correct += 1
        else:
            predicted = "Invalid response"

        print(f"\nTicket {i}: {item['ticket']}")
        print("Expected:", item["expected"])
        print("Predicted:", predicted)

    print("\nRouting Score:", correct, "/ 5")
    print("Valid JSON Score:", valid_json, "/ 5")

    return correct, valid_json


if __name__ == "__main__":

    print("SUPPORT TICKET CLASSIFIER")
    print("Model:", MODEL)
    print("Temperature: 0")

    zero_score, zero_json = run_test(
        "ZERO-SHOT TEST", zero_shot
    )

    few_score, few_json = run_test(
        "FEW-SHOT TEST", few_shot
    )

    ison_score, ison_json = run_test(
        "ISON TEST", ison_prompt
    )

    print("\n========== FINAL REPORT ==========")

    print("Zero-shot routing:", zero_score, "/ 5")
    print("Few-shot routing:", few_score, "/ 5")
    print("ISON routing:", ison_score, "/ 5")

    print("Zero-shot JSON:", zero_json, "/ 5")
    print("Few-shot JSON:", few_json, "/ 5")
    print("ISON valid responses:", ison_json, "/ 5")

    print("\nLimitation:")
    print("The model may misunderstand unclear or complex tickets.")