from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UploadReadSetPartResponse(SdkBaseModel):
    checksum: str
    """An identifier used to confirm that parts are being added to the intended upload."""


class UploadReadSetPartResponseDict(TypedDict):
    checksum: str
