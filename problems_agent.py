import subprocess
import json
import re
from datetime import date
from problems_excel import add_problem

SYSTEM_PROMPT = """
Convert the user input into JSON ONLY.

Rules:
- Output ONLY a JSON object
- No explanations
- No markdown
- No extra text

Fields:
action (always "add")
date (YYYY-MM-DD, today if not mentioned)
platform (LeetCode | CodeChef | AtCoder | HackerRank)
problem_name
problem_difficulty (Easy | Medium | Hard)
topic
problem_link (empty string if not mentioned)
status ("Solved")
"""

def extract_json(text):
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        return match.group()
    return None

def ask_llm(user_input):
    prompt = SYSTEM_PROMPT + "\nUser input: " + user_input

    result = subprocess.run(
        ["ollama", "run", "phi3:mini"],
        input=prompt,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        encoding="utf-8",
        errors="ignore"
    )

    raw_output = result.stdout.strip()
    json_text = extract_json(raw_output)

    if not json_text:
        print("❌ Model did not return JSON. Try again.")
        return None

    try:
        data = json.loads(json_text)
    except json.JSONDecodeError:
        print("❌ JSON parsing failed. Try again.")
        return None

    if not data.get("date"):
        data["date"] = date.today().isoformat()

    return data


print("📘 Problems Tracker (type 'exit' to quit)")

while True:
    user_input = input("\nEnter problem: ")

    if user_input.lower() == "exit":
        print("👋 Exiting tracker.")
        break

    intent = ask_llm(user_input)

    if intent and intent.get("action") == "add":
        print(add_problem(intent))