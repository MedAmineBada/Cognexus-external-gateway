from fastapi import APIRouter
from starlette import status

from api.v1.models.cloudinary_models import (
    FilesUploadRequestModel,
    MoveModel,
    DeleteRequest,
)
from api.v1.services.cloudinary_services import (
    upload_files,
    move_file,
    purge_old_files,
    delete_files,
)

router = APIRouter()


@router.post("/upload", status_code=status.HTTP_200_OK)
async def upload(request: FilesUploadRequestModel):
    """Endpoint to upload multiple images to Cloudinary."""
    return await upload_files(request)


@router.patch("/move", status_code=status.HTTP_200_OK)
async def move(request: MoveModel):
    return await move_file(request)


@router.delete("/purge/{folder}", status_code=status.HTTP_200_OK)
async def purge(folder: str, days: int = 7):
    return await purge_old_files(folder, days)


@router.post("/delete", status_code=status.HTTP_200_OK)
async def delete(request: DeleteRequest):
    return await delete_files(request)
