"""
This module provides the services for the LLMORC API, handling the interaction
with the underlying language model.
"""
from api.v1.models.llm_orc_models import PromptRequest, AnswerResponse
from config import llm
import json
import re

async def ask_question(request: PromptRequest):
    """
    Asks a question to the language model and processes the response.

    The function sends the user's prompt to the language model. It then cleans
    the response by removing any markdown JSON fences (e.g., ```json) before
    parsing the cleaned text into a JSON object.

    Args:
        request: A QuestionRequest object containing the user's prompt.

    Returns:
        An AnswerResponse object containing the parsed answer from the language model.
    """
    prompt = request.prompt
    response = await llm.acomplete(prompt)

    text = str(response)

    text = re.sub(r"```json|```", "", text).strip()

    parsed = json.loads(text)

    return AnswerResponse(
        answer=parsed
    )