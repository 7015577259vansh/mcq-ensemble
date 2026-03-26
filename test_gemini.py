from dotenv import load_dotenv
load_dotenv()
import asyncio
from services.gemini_ai import ask_gemini

question = "What is the capital of France?"
options = {
    "A": "Berlin",
    "B": "Madrid",
    "C": "Rome",
    "D": "Paris"
}

async def main():
    result = await ask_gemini(question, options)
    print("Gemini Answer:", result)

asyncio.run(main())