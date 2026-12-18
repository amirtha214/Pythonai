# Day 2 - Support Ticket Classifier using Groq AI

## Project Description
This project uses Groq AI to automatically classify customer support tickets into four categories: Billing, Technical, Account, and General.

It compares three prompting techniques:
- Zero-Shot Prompting
- Few-Shot Prompting
- ISON Prompting

## Technologies Used
- Python
- Groq API
- Requests
- Python-dotenv
- JSON

## Model Used
`openai/gpt-oss-120b`

## Features
- Classifies customer support tickets automatically.
- Uses three different prompting techniques.
- Generates structured JSON responses.
- Validates category and JSON format.
- Calculates routing accuracy and valid JSON scores.
- Handles API errors.

## Project Structure
```text
Day-2/
│
├── post_session_classifier.py
├── .env
└── README.md
```

## Installation

Install the required packages:

```bash
pip install requests python-dotenv
```

## API Configuration

Create a `.env` file and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

## How to Run

```bash
python post_session_classifier.py
```

## Output
The program displays:
- Zero-Shot Test Results
- Few-Shot Test Results
- ISON Test Results
- Routing Score
- Valid JSON Score
- Final Comparison Report

## Categories
1. Billing
2. Technical
3. Account
4. General

## Learning Outcomes
- Learned how to integrate Groq API with Python.
- Understood Zero-Shot and Few-Shot Prompting.
- Learned ISON Prompt Engineering.
- Practiced JSON parsing and validation.
- Compared AI classification performance.

## Limitation
The model may misunderstand unclear or complex customer support tickets.

## Conclusion
This project demonstrates how AI can classify customer support tickets using different prompting techniques and generate structured JSON responses.