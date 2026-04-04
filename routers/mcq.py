from fastapi import APIRouter
from models.mcq_model import MCQRequest
from services.ai_manager import get_final_answer
from services.groq_ai import ask_groq
from services.gemini_ai import ask_gemini
from services.cohere_ai import ask_cohere
from services.mistral_ai import ask_mistral
from services.judge_ai import judge_answer
from services.openrouter_ai import ask_openrouter

router = APIRouter(prefix="/mcq", tags=["MCQ"])

@router.post("/solve")
async def solve_mcq(data: MCQRequest):
    ai_tasks = [
        ask_gemini(data.question, data.options),
        ask_mistral(data.question, data.options),
        ask_groq(data.question, data.options),
        ask_cohere(data.question, data.options),
        ask_openrouter(data.question, data.options),
    ]

    final, answers = await get_final_answer(ai_tasks, debug=True)

    try:
        judge_result = await judge_answer(data.question, answers)
        final_answer = judge_result.get("final_answer", final)
        confidence = judge_result.get("confidence", "unknown")
        reasoning = judge_result.get("reasoning", "")
    except Exception as e:
        final_answer = final
        confidence = "fallback"
        reasoning = f"Judge failed: {str(e)}"

    return {
        "answers": answers,
        "final_answer": final_answer,
        "confidence": confidence,
        "reasoning": reasoning
    }