from fastapi import APIRouter
from models.mcq_model import MCQRequest
from services.ai_manager import get_final_answer
from services.groq_ai import ask_groq
from services.gemini_ai import ask_gemini
from services.cohere_ai import ask_cohere
from services.mistral_ai import ask_mistral

router = APIRouter(prefix="/mcq", tags=["MCQ"])

@router.post("/solve")
async def solve_mcq(data: MCQRequest):
    ai_tasks = [
    ask_gemini(data.question, data.options),
    ask_mistral(data.question, data.options),
    ask_groq(data.question, data.options),
    ask_cohere(data.question, data.options),
]

    final, answers = await get_final_answer(ai_tasks, debug=True)

    return {
        "answers": answers,
        "final_answer": final
    }