import os
import httpx
from services.utils import extract_option



async def ask_groq(question: str, options: dict) -> str:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY", "flutter doctor --android-licenses").strip()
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
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0
    }

    try:
        async with httpx.AsyncClient(timeout=15) as client:
         r = await client.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers=headers,
            json=payload
        )
        data = r.json()
        #print("RAW RESPONSE:", data)
        raw = data["choices"][0]["message"]["content"]
        return extract_option(raw)
    except Exception as e:
     print("GROQ ERROR:", e)
     return "ERROR"
        