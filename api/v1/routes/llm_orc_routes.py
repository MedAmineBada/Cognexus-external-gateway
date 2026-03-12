"""
This module defines the routes for the LLMORC API.
"""
from fastapi import APIRouter

from api.v1.models.llm_orc_models import PromptRequest, AnswerResponse
from api.v1.services.llm_orc_services import ask_question

router = APIRouter(prefix="/llm")

@router.post("/prompt", response_model=AnswerResponse)
async def send(question: PromptRequest):
    """
    Receives a question, sends it to the LLMORC service, and returns the answer.
    """
    return await ask_question(question)