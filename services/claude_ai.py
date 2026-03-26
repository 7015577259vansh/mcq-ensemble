from services.openrouter_base import call_openrouter

async def ask_claude(question, options):
    prompt = f"""
Answer this MCQ. Reply ONLY with A, B, C, or D.

{question}
A. {options['A']}
B. {options['B']}
C. {options['C']}
D. {options['D']}
"""
    return await call_openrouter("anthropic/claude-3.5-sonnet", prompt)
