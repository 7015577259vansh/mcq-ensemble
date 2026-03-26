import asyncio
from services.deepseek_ai import ask_deepseek

question = "What is the capital of France?"
options = {
    "A": "Berlin",
    "B": "Madrid",
    "C": "Paris",
    "D": "Rome"
}

async def main():
    result = await ask_deepseek(question, options)
    print("DeepSeek Answer:", result)

asyncio.run(main())