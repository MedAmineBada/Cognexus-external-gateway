import base64
import binascii
from datetime import datetime, timedelta, timezone

import cloudinary

from api.v1.models.cloudinary_models import (
    FilesUploadRequestModel,
    MoveModel,
    DeleteRequest,
)
from api.v1.utils import upload, CustomException
from api.v1.utils.exceptions import CloudinaryAPIException
from api.v1.utils.upload_utils import detect_file_type, move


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

            res = await upload(file_bytes, request.folder, request.filenames[i])

            results.append(
                {
                    "index": i,
                    "type": kind,
                    "url": res["secure_url"],
                    "public_id": res["public_id"],
                }
            )

        except CustomException as e:
            results.append({"index": i, "error": str(e)})
        except Exception as e:  # Catch any other unexpected exceptions
            results.append(
                {"index": i, "error": f"An unexpected error occurred: {str(e)}"}
            )

    failed = [r for r in results if "error" in r]
    if failed and len(failed) == len(request.files):
        raise CustomException(message="All files failed to upload.")

    return {
        "uploaded": len(results) - len(failed),
        "failed": len(failed),
        "results": results,
    }


async def move_file(request: MoveModel):
    public_id = request.public_id
    dest_folder = request.dest_folder

    name = public_id[public_id.rfind("/") :]
    try:
        res = await move(public_id, dest_folder + name, dest_folder)
        return res
    except CustomException as e:
        raise e  # Re-raise the CustomException from move
    except Exception as e:
        raise CloudinaryAPIException(
            message=f"Failed to move file due to unexpected error: {str(e)}"
        )


async def purge_old_files(folder_name: str, days: int):
    try:
        resources = cloudinary.api.resources(
            type="private", prefix=folder_name + "/", max_results=500
        )
    except Exception as e:
        raise CloudinaryAPIException(
            message=f"Failed to retrieve Cloudinary resources: {str(e)}"
        )

    now = datetime.now(timezone.utc)
    expiry_date = now - timedelta(days=days)

    deleted = []
    failed = []

    for resource in resources.get("resources", []):
        created_at = datetime.fromisoformat(
            resource["created_at"].replace("Z", "+00:00")
        )

        if created_at <= expiry_date:
            try:
                cloudinary.uploader.destroy(
                    resource["public_id"],
                    type="private",  # Add this
                    resource_type=resource[
                        "resource_type"
                    ],  # Add this (usually "image")
                )
                deleted.append(resource["public_id"])
            except Exception as e:
                failed.append({"public_id": resource["public_id"], "error": str(e)})

    return {
        "folder": folder_name,
        "days": days,
        "deleted_count": len(deleted),
        "deleted": deleted,
        "failed_count": len(failed),
        "failed": failed,
        "total_checked": len(resources.get("resources", [])),
    }


async def delete_files(request: DeleteRequest):
    results = {}

    public_ids = request.public_id_list

    for public_id in public_ids:
        try:
            result = cloudinary.uploader.destroy(
                public_id, resource_type="image", type="private"
            )

            results[public_id] = {
                "success": result.get("result") == "ok",
                "result": result.get("result"),
            }

        except Exception as e:
            results[public_id] = {"success": False, "error": str(e)}

    return results
