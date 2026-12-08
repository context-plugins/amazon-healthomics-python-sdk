from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .version_delete_error import VersionDeleteError, VersionDeleteErrorDict


class DeleteAnnotationStoreVersionsResponse(SdkBaseModel):
    errors: Optional[list[VersionDeleteError]] = UNSET
    """Any errors that occur when attempting to delete an annotation store version."""


class DeleteAnnotationStoreVersionsResponseDict(TypedDict):
    errors: NotRequired[list[VersionDeleteErrorDict]]
