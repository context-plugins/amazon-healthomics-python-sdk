from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RequestTimeoutExceptionError(SdkBaseModel):
    message: str


class RequestTimeoutExceptionErrorDict(TypedDict):
    message: str
