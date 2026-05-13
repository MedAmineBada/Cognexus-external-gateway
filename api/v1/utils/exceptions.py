from http.client import HTTPException

from starlette import status
from starlette.responses import JSONResponse


class CustomException(HTTPException):
    """Base class for custom application exceptions."""
    def __init__(self, status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR, message: str = "Something went wrong."):
        self.status_code = status_code
        self.message = message
        super().__init__(self.message)

class UnprocessableContent(CustomException):
    """Raised when the content cannot be processed (422 Unprocessable Entity)."""
    def __init__(self,message: str = "Resource not found."):
        super().__init__(status.HTTP_422_UNPROCESSABLE_CONTENT, message)

class LLMServiceException(CustomException):
    """Raised when both LLM services (Gemini and Groq) fail."""
    def __init__(self, message: str = "Both Gemini and Groq failed after multiple attempts."):
        super().__init__(status.HTTP_503_SERVICE_UNAVAILABLE, message)

class CloudinaryAPIException(CustomException):
    """Raised when there's an error interacting with the Cloudinary API."""
    def __init__(self, message: str = "Error interacting with Cloudinary API."):
        super().__init__(status.HTTP_500_INTERNAL_SERVER_ERROR, message)


async def exception_handler(req, exc):
    """Global handler for unexpected generic exceptions."""
    return JSONResponse(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, content={"error": "Something went wrong."})

async def http_exception_handler(req, exc):
    """Global handler for HTTP-specific exceptions."""
    return JSONResponse(status_code=exc.status_code, content={"error": exc.message})
