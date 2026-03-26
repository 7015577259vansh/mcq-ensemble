from dotenv import load_dotenv
load_dotenv()
import asyncio
from services.mistral_ai import ask_mistral

question = "What is the capital of France?"
options = {
    "A": "Berlin",
    "B": "Madrid",
    "C": "Paris",
    "D": "Rome"
}

async def main():
    result = await ask_mistral(question, options)
    print("Mistral Answer:", result)

asyncio.run(main())