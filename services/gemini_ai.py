import os
import httpx
from services.utils import extract_option

async def ask_gemini(question: str, options: dict) -> str:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

    prompt = f"""Answer this MCQ.
Reply ONLY with the option letter (A/B/C/D).

Question:
{question}"""

    # Changed model to gemini-1.5-flash (better free quota)
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-lite-latest:generateContent?key={GEMINI_API_KEY}"

    payload = {
        "contents": [
            {
                "parts": [{"text": prompt}]
            }
        ],
        "generationConfig": {
            "temperature": 0.1,
            "maxOutputTokens": 10,  # We only need A/B/C/D
        }
    }

    try:
        async with httpx.AsyncClient(timeout=30) as client:
            r = await client.post(url, json=payload)
            data = r.json()
            print("Gemini RAW:", data)

            # Handle quota/rate limit errors gracefully
            if "error" in data:
                error_msg = data["error"].get("message", "Unknown error")
                error_code = data["error"].get("code", 0)
                print(f"Gemini error ({error_code}): {error_msg}")

                if error_code == 429:
                    print("Gemini quota exceeded. Skipping Gemini.")
                return "ERROR"

            if "candidates" in data:
                raw = data["candidates"][0]["content"]["parts"][0]["text"]
                return extract_option(raw)
            else:
                print("Gemini error:", data)
                return "ERROR"

    except Exception as e:
        print(f"Gemini exception: {e}")
        return "ERROR"