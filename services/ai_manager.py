import asyncio
from collections import defaultdict
from services.utils import extract_option

WEIGHTS = {
    "gemini": 0.30,
    "mistral": 0.25,
    "groq": 0.15,
    "cohere": 0.10,
    "openrouter": 0.20,
}

async def get_final_answer(ai_tasks, debug=False):
    results = await asyncio.gather(*ai_tasks, return_exceptions=True)

    names = list(WEIGHTS.keys())
    answers = {}
    scores = defaultdict(float)

    for name, res in zip(names, results):
        if isinstance(res, str) and res not in ["ERROR", ""]:
            answers[name] = res
            scores[res] += WEIGHTS[name]
        else:
            answers[name] = "ERROR"

    if not scores:
        final = "ERROR"
    else:
        final = max(scores, key=scores.get)

    if debug:
        return final, answers

    return final