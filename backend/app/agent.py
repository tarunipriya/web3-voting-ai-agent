import os
from groq import Groq
from dotenv import load_dotenv
from app.prompts import SYSTEM_PROMPT

# Load .env from backend directory (absolute path)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
env_path = os.path.join(BASE_DIR, ".env")

load_dotenv(env_path)

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found. Check your .env file.")

client = Groq(api_key=api_key)


def ask_agent(mode, message):
    try:
        full_prompt = f"""
Mode: {mode}

User Request:
{message}

Respond STRICTLY in this JSON format:

{{
  "code": "PyTeal smart contract code here",
  "explanation": "Short explanation here",
  "deployment": "Deployment steps using AlgoKit"
}}

Only return valid JSON. No extra text.
"""

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": full_prompt}
            ],
            temperature=0.3
        )

        return response.choices[0].message.content

    except Exception as e:
        return {"error": str(e)}
