import base64
import binascii

from api.v1.models.upload_models import FilesUploadRequestModel
from api.v1.utils import upload, CustomException
from api.v1.utils.upload_utils import detect_file_type


async def upload_files(request: FilesUploadRequestModel):
    if len(request.files) != len(request.filenames):
        raise CustomException(message="files and filenames must have the same length.")

    results = []

    for i, file_b64 in enumerate(request.files):
        try:
            try:
                file_bytes = base64.b64decode(file_b64, validate=True)
            except (binascii.Error, ValueError):
                raise CustomException(message=f"File {i} is not valid base64.")

            kind = detect_file_type(file_bytes)
            if kind not in {"image", "pdf"}:
                raise CustomException(message=f"File {i} must be an image or a PDF.")

            res = await upload(
                file_bytes,
                request.folder,
                request.filenames[i]
            )

            results.append({
                "index": i,
                "type": kind,
                "url": res["secure_url"],
                "public_id": res["public_id"],
            })

        except Exception as e:
            results.append({"index": i, "error": str(e)})

    failed = [r for r in results if "error" in r]
    if failed and len(failed) == len(request.files):
        raise CustomException(message="All files failed to upload.")

    return {
        "uploaded": len(results) - len(failed),
        "failed": len(failed),
        "results": results
    }
