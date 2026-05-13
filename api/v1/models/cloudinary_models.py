from typing import List

from pydantic import BaseModel


class FilesUploadRequestModel(BaseModel):
    """Model for uploading multiple images to a specific Cloudinary folder."""

    folder: str
    filenames: List[str]
    files: List[str]


class MoveModel(BaseModel):
    public_id: str
    dest_folder: str


class DeleteRequest(BaseModel):
    public_id_list: List[str]
