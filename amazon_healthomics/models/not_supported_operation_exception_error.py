from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NotSupportedOperationExceptionError(SdkBaseModel):
    message: str


class NotSupportedOperationExceptionErrorDict(TypedDict):
    message: str
