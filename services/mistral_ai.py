import os
import httpx
from services.utils import extract_option

async def ask_mistral(question: str, options: dict) -> str:
    MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")
    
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
        "Authorization": f"Bearer {MISTRAL_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "mistral-small-latest",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0
    }

    try:
        async with httpx.AsyncClient(timeout=30) as client:
            r = await client.post(
                "https://api.mistral.ai/v1/chat/completions",
                headers=headers,
                json=payload
            )
            data = r.json()
            #print("RAW:", data)
            raw = data["choices"][0]["message"]["content"]
            return extract_option(raw)
    except Exception as e:
        print("MISTRAL ERROR:", e)
        return "ERROR"