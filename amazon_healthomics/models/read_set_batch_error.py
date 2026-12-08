from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ReadSetBatchError(SdkBaseModel):
    id: str
    """The error's ID."""

    code: str
    """The error's code."""

    message: str
    """The error's message."""


class ReadSetBatchErrorDict(TypedDict):
    id: str
    code: str
    message: str
