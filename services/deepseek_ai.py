import os
import httpx
from services.utils import extract_option

DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")

async def ask_deepseek(question: str, options: dict) -> str:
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
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0
    }

    try:
        async with httpx.AsyncClient(timeout=30) as client:
            r = await client.post(
                "https://api.deepseek.com/v1/chat/completions",
                headers=headers,
                json=payload
            )
            data = r.json()
            print("RAW:", data)
            raw = data["choices"][0]["message"]["content"]
            return extract_option(raw)
    except Exception as e:
        print("DEEPSEEK ERROR:", e)
        return "ERROR"