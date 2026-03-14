from fastapi import APIRouter

from api.v1.models.cloudinary_models import ImagesUploadRequestModel
from starlette import status

from api.v1.services.cloudinary_services import upload_images_to_cloudinary
from api.v1.utils.exceptions import CustomException

router = APIRouter(prefix="/cloudinary")


@router.post("/upload/images", status_code=status.HTTP_200_OK)
async def upload_images(request: ImagesUploadRequestModel):
    return await upload_images_to_cloudinary(request)
