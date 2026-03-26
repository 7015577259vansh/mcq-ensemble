import asyncio
from services.claude_ai import ask_claude

question = "What is the capital of France?"
options = {
    "A": "Berlin",
    "B": "Madrid",
    "C": "Paris",
    "D": "Rome"
}

async def main():
    result = await ask_claude(question, options)
    print("Claude Answer:", result)

asyncio.run(main())