import os
import httpx
from services.utils import extract_option

COHERE_API_KEY = os.getenv("COHERE_API_KEY")

async def ask_cohere(question: str, options: dict) -> str:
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

    headers = {
        "Authorization": f"Bearer {COHERE_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "command-r-plus-08-2024",
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    try:
        async with httpx.AsyncClient(timeout=30) as client:
            r = await client.post(
                "https://api.cohere.com/v2/chat",
                headers=headers,
                json=payload
            )
            data = r.json()
            print("RAW:", data)
            raw = data["message"]["content"][0]["text"]
            return extract_option(raw)
    except Exception as e:
        print("COHERE ERROR:", e)
        return "ERROR"