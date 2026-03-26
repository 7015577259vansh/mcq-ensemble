import os
import httpx

OPENROUTER_KEY = os.getenv("OPENROUTER_API_KEY")

HEADERS = {
    "Authorization": f"Bearer {OPENROUTER_KEY}",
    "HTTP-Referer": "http://localhost",
    "X-Title": "MCQ-Ensemble",
    "Content-Type": "application/json"
}

async def call_openrouter(model: str, prompt: str) -> str:
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0
    }

    async with httpx.AsyncClient(timeout=30) as client:
        r = await client.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers=HEADERS,
            json=payload
        )
        data = r.json()

    try:
        return data["choices"][0]["message"]["content"].strip()[0]
    except:
        return "ERROR"
