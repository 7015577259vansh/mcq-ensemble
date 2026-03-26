from dotenv import load_dotenv
load_dotenv()
import asyncio
from services.cohere_ai import ask_cohere

question = "What is the capital of France?"
options = {
    "A": "Berlin",
    "B": "Madrid",
    "C": "Paris",
    "D": "Rome"
}

async def main():
    result = await ask_cohere(question, options)
    print("Cohere Answer:", result)

asyncio.run(main())