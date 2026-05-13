import io
from PIL import Image, UnidentifiedImageError

import cloudinary.uploader
from cloudinary.api import resource_types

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


async def move(old_pid, new_pid, folder):
    try:
        res = cloudinary.uploader.rename(
            old_pid,
            new_pid,
            resource_type="image",
            type="private"
        )
        cloudinary.api.update(
            new_pid,
            asset_folder=folder,
            resource_type="image",
            type="private"
        )
        return {
            "public_id": res["public_id"],
            "url": res["secure_url"]
        }
    except cloudinary.exceptions.NotFound as e:
        print(f"Resource not found: {old_pid}")
        raise CustomException(
            status_code=404,
            message=f"File not found: {old_pid}"
        )
    except Exception as e:
        print(f"Error moving file: {e}")
        raise CustomException(
            status_code=500,
            message=f"Failed to move file: {str(e)}"
        )


def detect_file_type(file_bytes: bytes) -> str:
    if file_bytes.startswith(b"%PDF-"):
        return "pdf"

    try:
        with Image.open(io.BytesIO(file_bytes)) as img:
            img.verify()
        return "image"
    except (UnidentifiedImageError, OSError):
        return "unknown"
