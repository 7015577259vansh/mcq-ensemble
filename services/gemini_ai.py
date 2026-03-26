import os
import httpx
from services.utils import extract_option

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

async def ask_gemini(question: str, options: dict) -> str:
    prompt = f"""Answer this MCQ.
Reply ONLY with the option letter (A/B/C/D).

Question:
{question}

Options:
A. {options.get("A")}
B. {options.get("B")}
C. {options.get("C")}
D. {options.get("D")}
"""

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={GEMINI_API_KEY}"

    payload = {
        "contents": [
            {
                "parts": [{"text": prompt}]
            }
        ]
    }

    try:
        async with httpx.AsyncClient(timeout=30) as client:
         r = await client.post(url, json=payload)
         data = r.json()
         raw = data["candidates"][0]["content"]["parts"][0]["text"]
         return extract_option(raw)
    except Exception as e:
         print("GEMINI ERROR:", e)
         return "ERROR"