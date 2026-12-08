from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RangeNotSatisfiableExceptionError(SdkBaseModel):
    message: str


class RangeNotSatisfiableExceptionErrorDict(TypedDict):
    message: str
