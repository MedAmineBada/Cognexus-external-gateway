import io
from PIL import Image, UnidentifiedImageError

import cloudinary.uploader

from api.v1.utils import CustomException



async def upload(file_bytes: bytes, folder: str, public_id: str) -> dict:
    """Uploads a file to Cloudinary with correct resource type."""
    try:
        res = cloudinary.uploader.upload(
            file=io.BytesIO(file_bytes),
            folder=folder,
            resource_type="image",
            public_id=public_id,
            type="private",
            sign_url=True
        )

    except CustomException:
        raise
    except Exception as e:
        raise CustomException(message=str(e))

    return res

def detect_file_type(file_bytes: bytes) -> str:
    if file_bytes.startswith(b"%PDF-"):
        return "pdf"

    try:
        with Image.open(io.BytesIO(file_bytes)) as img:
            img.verify()
        return "image"
    except (UnidentifiedImageError, OSError):
        return "unknown"

