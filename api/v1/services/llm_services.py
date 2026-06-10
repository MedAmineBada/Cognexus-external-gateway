"""
This module provides the services for the LLMORC API, handling the interaction
with the underlying language model.
"""

import asyncio

from api.v1.models.llm_models import PromptRequest, AnswerResponse
from api.v1.utils.exceptions import LLMServiceException
from config import llm_gemini, llm_groq


async def send_prompt(request: PromptRequest):
    prompt = request.prompt

    # Try Gemini first (3 attempts)
    for attempt in range(3):
        try:
            response = await llm_gemini.acomplete(prompt)
            return AnswerResponse(response=response.text)
        except Exception as e:
            # Extract just the error code and message, not the full details
            error_msg = str(e).split(".")[0] if "." in str(e) else str(e)[:100]
            print(f"Gemini attempt {attempt + 1}/3 failed: {error_msg}")
            if attempt < 2:
                await asyncio.sleep(1)

    print("Gemini failed after 3 attempts, switching to Groq")

    # Fallback to Groq (3 attempts)
    for attempt in range(3):
        try:
            response = await llm_groq.acomplete(prompt)
            return AnswerResponse(response=response.text)
        except Exception as e:
            error_msg = str(e).split(".")[0] if "." in str(e) else str(e)[:100]
            print(f"Groq attempt {attempt + 1}/3 failed: {error_msg}")
            if attempt < 2:
                await asyncio.sleep(5)

    # Both failed
    print("Both Gemini and Groq failed after 3 attempts each")
    raise LLMServiceException("Both Gemini and Groq failed after 3 attempts each")
