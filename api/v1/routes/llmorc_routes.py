from fastapi import APIRouter

from api.v1.models.request_models import QuestionRequest, AnswerResponse
from api.v1.services.llmorc_services import ask_question

router = APIRouter()

@router.post("/ask", response_model=AnswerResponse)
async def send(question: QuestionRequest):
    return await ask_question(question)