from api.v1.models.request_models import QuestionRequest, AnswerResponse
from config.llm_config import llm
import json
import re

async def ask_question(request: QuestionRequest):
    prompt = request.prompt
    response = await llm.acomplete(prompt)

    text = str(response)

    # remove markdown fences
    text = re.sub(r"```json|```", "", text).strip()

    # convert to real JSON
    parsed = json.loads(text)

    return AnswerResponse(
        prompt=prompt,
        answer=parsed
    )