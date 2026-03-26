import asyncio
from services.chatgpt_ai import ask_chatgpt

async def test():
    ans = await ask_chatgpt(
        "2 + 2 = ?",
        {"A": "3", "B": "4", "C": "5", "D": "6"}
    )
    print("ChatGPT Answer:", ans)

asyncio.run(test())

