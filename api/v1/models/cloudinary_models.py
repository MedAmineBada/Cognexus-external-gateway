from typing import List

from pydantic import BaseModel


class ImagesUploadRequestModel(BaseModel):
    """
    Represents a request to ask a question to the LLM.
    """
    folder: str
    images: List[str]
