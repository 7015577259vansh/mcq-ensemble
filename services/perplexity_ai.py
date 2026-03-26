from services.openrouter_base import call_openrouter

async def ask_perplexity(question, options):
    prompt = f"""
Answer this MCQ. Reply ONLY with A, B, C, or D.

{question}
A. {options['A']}
B. {options['B']}
C. {options['C']}
D. {options['D']}
"""
    return await call_openrouter("perplexity/llama-3.1-sonar-small-128k-online", prompt)
