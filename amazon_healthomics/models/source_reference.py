from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SourceReference(SdkBaseModel):
    type_: str = Field(alias="type")
    """The type of source reference, such as branch, tag, or commit."""

    value: str
    """The value of the source reference, such as the branch name, tag name, or commit ID."""


class SourceReferenceDict(TypedDict):
    type_: str
    value: str
