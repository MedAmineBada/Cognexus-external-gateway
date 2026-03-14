from datetime import datetime, timezone, timedelta
from typing import Any

import cloudinary.uploader

from api.v1.utils import CustomException


async def upload(file: Any, folder: str, public_id: str) -> dict:
    try:
        res = cloudinary.uploader.upload(file=file,
                                   folder=folder,
                                   resource_type="auto",
                                   public_id=f"{public_id}",
                                   type="private")
    except:
        raise CustomException

    return res
