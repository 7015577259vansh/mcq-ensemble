from dotenv import load_dotenv
load_dotenv()
import asyncio
from services.groq_ai import ask_groq
from services.utils import extract_option

question = "What is the capital of France?"
options = {
    "A": "Berlin",
    "B": "Madrid",
    "C": "Paris",
    "D": "Rome"
}

async def main():
    result = await ask_groq(question, options)
    print("Groq Answer:", result)

asyncio.run(main())