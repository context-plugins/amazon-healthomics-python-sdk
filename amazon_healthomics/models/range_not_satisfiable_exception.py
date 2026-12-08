from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RangeNotSatisfiableException(SdkBaseModel):
    message: str


class RangeNotSatisfiableExceptionDict(TypedDict):
    message: str
