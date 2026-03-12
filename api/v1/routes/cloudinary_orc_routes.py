import base64
import io

from fastapi import APIRouter, HTTPException
import cloudinary.uploader

from api.v1.models.cloudinary_orc_models import ImagesUploadRequestModel
from starlette import status

router = APIRouter(prefix="/cloudinary")


@router.post("/upload/images", status_code=status.HTTP_200_OK)
async def upload_to_cloudinary(request: ImagesUploadRequestModel):
    results = []
    for i, img_b64 in enumerate(request.images):
        try:
            img_bytes = base64.b64decode(img_b64)
            res = cloudinary.uploader.upload(
                io.BytesIO(img_bytes),
                folder=request.folder,
                resource_type="image",
                public_id=f"{request.folder}/IMAGE_{i + 1}"

            )
            results.append({"index": i, "url": res["secure_url"], "public_id": res["public_id"]})
        except Exception as e:
            results.append({"index": i, "error": str(e)})

    failed = [r for r in results if "error" in r]
    if failed and len(failed) == len(request.images):
        raise HTTPException(status_code=400, detail={"message": "All uploads failed", "results": results})

    return {"uploaded": len(results) - len(failed), "failed": len(failed), "results": results}
