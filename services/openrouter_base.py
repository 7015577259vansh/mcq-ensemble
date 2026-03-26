import os
import httpx

async def call_openrouter(model: str, prompt: str) -> str:
    try:
        OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
        headers = {
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": model,
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }
        async with httpx.AsyncClient(timeout=60) as client:
            response = await client.post(
                "https://openrouter.ai/api/v1/chat/completions",
                headers=headers,
                json=payload
            )
            data = response.json()
            print("RAW:", data)
            return data["choices"][0]["message"]["content"].strip()
    except Exception as e:
        print("OpenRouter Error:", e)
        return "ERROR"