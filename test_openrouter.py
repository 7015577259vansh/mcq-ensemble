from dotenv import load_dotenv
load_dotenv()
import asyncio
from services.openrouter_ai import ask_openrouter

question = "What is the capital of France?"
options = {
    "A": "Berlin",
    "B": "Madrid",
    "C": "Rome",
    "D": "Paris"
}

async def main():
    result = await ask_openrouter(question, options)
    print("OpenRouter Answer:", result)

asyncio.run(main())