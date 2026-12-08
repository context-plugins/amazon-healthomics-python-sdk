from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .read_set_batch_error import ReadSetBatchError, ReadSetBatchErrorDict


class BatchDeleteReadSetResponse(SdkBaseModel):
    errors: Optional[list[ReadSetBatchError]] = UNSET
    """Errors returned by individual delete operations."""


class BatchDeleteReadSetResponseDict(TypedDict):
    errors: NotRequired[list[ReadSetBatchErrorDict]]
