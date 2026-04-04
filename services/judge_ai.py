import os
import json
import httpx
from dotenv import load_dotenv
load_dotenv(override=True)

async def judge_answer(question: str, model_answers: dict) -> dict:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

    answers_text = "\n".join([f"- {m}: {a}" for m, a in model_answers.items()])

    prompt = f"""You are an expert MCQ evaluator. Below is a complete MCQ question with options and answers from 4 AI models.

Full Question with Options:
{question}

Model Answers:
{answers_text}

Instructions:
1. Read the question and ALL options carefully
2. Use your knowledge to find the correct answer
3. Do NOT just follow majority - use reasoning
4. Reply ONLY with this JSON format (nothing else):
{{"final_answer": "A", "confidence": "high", "reasoning": "one line reason"}}"""

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-lite-latest:generateContent?key={GEMINI_API_KEY}"

    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.1, "maxOutputTokens": 200}
    }

    try:
        async with httpx.AsyncClient(timeout=30) as client:
            r = await client.post(url, json=payload)
            data = r.json()

            if "candidates" in data:
                text = data["candidates"][0]["content"]["parts"][0]["text"].strip()
                if "```" in text:
                    text = text.split("```")[1]
                    if text.startswith("json"):
                        text = text[4:]
                result = json.loads(text.strip())
                return result
            else:
                print("Judge error:", data)
                return {"final_answer": "ERROR", "confidence": "low", "reasoning": "API error"}

    except Exception as e:
        print(f"Judge exception: {e}")
        return {"final_answer": "ERROR", "confidence": "low", "reasoning": str(e)}