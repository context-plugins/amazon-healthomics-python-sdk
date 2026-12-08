from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class VersionDeleteError(SdkBaseModel):
    version_name: str = Field(alias="versionName")
    """The name given to an annotation store version."""

    message: str
    """The message explaining the error in annotation store deletion."""


class VersionDeleteErrorDict(TypedDict):
    version_name: str
    message: str
