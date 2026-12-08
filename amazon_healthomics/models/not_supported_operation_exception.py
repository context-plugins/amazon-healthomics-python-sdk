from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NotSupportedOperationException(SdkBaseModel):
    message: str


class NotSupportedOperationExceptionDict(TypedDict):
    message: str
