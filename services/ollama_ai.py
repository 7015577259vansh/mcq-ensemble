import httpx

async def ask_ollama(question: str, options: dict) -> str:
    prompt = f"""
Answer this MCQ. Reply ONLY with A, B, C, or D.

Question:
{question}

Options:
A. {options.get("A")}
B. {options.get("B")}
C. {options.get("C")}
D. {options.get("D")}
"""

    payload = {
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    }

    try:
        async with httpx.AsyncClient(timeout=60) as client:
            r = await client.post("http://localhost:11434/api/generate", json=payload)
            data = r.json()
        return data["response"].strip()[0]
    except:
        return "ERROR"
