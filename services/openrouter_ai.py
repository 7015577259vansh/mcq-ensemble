import os
import httpx
from dotenv import load_dotenv
load_dotenv(override=True)

async def ask_openrouter(question: str, options: dict) -> str:
    OPENROUTER_KEY = os.getenv("OPENROUTER_API_KEY")
    print("Using key:", OPENROUTER_KEY[:20] if OPENROUTER_KEY else "None")

    prompt = f"""Answer this MCQ. Reply ONLY with the option letter (A/B/C/D). Nothing else.

{question}"""

    payload = {
        "model": "google/gemma-3n-e2b-it:free",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0
    }

    headers = {
        "Authorization": f"Bearer {OPENROUTER_KEY}",
        "HTTP-Referer": "http://localhost:3000",
        "X-Title": "MCQ-Ensemble",
        "Content-Type": "application/json"
    }

    try:
        async with httpx.AsyncClient(timeout=60) as client:
            r = await client.post(
                "https://openrouter.ai/api/v1/chat/completions",
                headers=headers,
                json=payload
            )
            data = r.json()

            # Safe extraction
            if "choices" in data and len(data["choices"]) > 0:
                content = data["choices"][0]["message"]["content"].strip()
                for char in content:
                    if char.upper() in ["A", "B", "C", "D"]:
                        return char.upper()
            
            print("OpenRouter error:", data)
            return "ERROR"

    except Exception as e:
        print(f"OpenRouter error: {e}")
        return "ERROR"