from fastapi import APIRouter

from api.v1.models.upload_models import FilesUploadRequestModel
from starlette import status

from api.v1.services.upload_services import upload_files

router = APIRouter()


@router.post("/upload", status_code=status.HTTP_200_OK)
async def upload(request: FilesUploadRequestModel):
    """Endpoint to upload multiple images to Cloudinary."""
    return await upload_files(request)
