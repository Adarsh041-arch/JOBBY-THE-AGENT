# agent/llm_brain.py
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

import re
import json


def extract_json(text):
    print("RAW LLM OUTPUT:\n", text)

    # Clean markdown
    text = text.strip()
    text = re.sub(r"```json", "", text)
    text = text.replace("```", "").strip()

    # ✅ Try direct JSON parse
    try:
        parsed = json.loads(text)
        print("✅ Parsed directly")
        return parsed
    except Exception as e:
        print("⚠️ Direct parse failed:", e)

    # ✅ Extract JSON object safely
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        json_text = match.group(0)
        try:
            parsed = json.loads(json_text)
            print("✅ Parsed via regex")
            return parsed
        except Exception as e:
            print("❌ Regex parse failed:", e)

    # ❌ HARD FAIL (important)
    raise ValueError(f"Invalid JSON from LLM:\n{text}")


# agent/llm_brain.py


def decide_next_action(state, observation, profile):
    prompt = f"""
You are an autonomous browser agent.

Goal:
{state["goal"]}

Observation:
{observation}

Available inputs:
{observation["inputs"]}

IMPORTANT:
Use EXACT placeholder values from inputs.
Example:
input[placeholder="Username"]

History:
{state["history"]}

Profile:
{profile}

Return ONLY valid JSON.

Format:
{{
  "action": "type" or "click" or "done",
  "selector": "valid CSS selector",
  "value": "text or empty"
}}
If no button exists, use:
input[type="submit"]

Rules:
- Use double quotes ONLY
- No Python tuples
- No explanation
- No markdown
- If typing → include value
- If clicking → value = ""
"""

    response = llm.invoke(prompt)

    try:
        action = extract_json(response.content)
    except Exception as e:
        print("❌ JSON parse failed:", e)
        print("RAW OUTPUT:", response.content)
        raise e  # 🔥 DO NOT SILENTLY FAIL

    return action


def decide_actions(fields, profile):
    prompt = f"""
You are an AI agent controlling a browser.

Fields:
{fields}

Profile:
{profile}

Return ONLY a valid JSON list like:
[
  ["type", "input[placeholder=\\"Username\\"]", "value"],
  ["click", "button"]
]
Return ONLY valid JSON.
Do NOT use ```json or markdown.
Do NOT explain anything.
NO explanation. NO markdown.
"""

    response = llm.invoke(prompt)

    return extract_json(response.content)
