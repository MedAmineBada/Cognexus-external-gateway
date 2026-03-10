from typing import Any

from pydantic import BaseModel

class QuestionRequest(BaseModel):
    prompt: str

class AnswerResponse(BaseModel):
    answer: Any