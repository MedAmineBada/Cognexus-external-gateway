"""
This module defines the request and response models for the LLMORC API.
"""
from typing import Any

from pydantic import BaseModel

class PromptRequest(BaseModel):
    """
    Represents a request to ask a question to the LLM.
    """
    prompt: str

class AnswerResponse(BaseModel):
    """
    Represents the response from the LLM.
    """
    response: Any