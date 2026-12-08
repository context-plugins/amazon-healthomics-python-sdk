from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExportReadSet(SdkBaseModel):
    read_set_id: str = Field(alias="readSetId")
    """The set's ID."""


class ExportReadSetDict(TypedDict):
    read_set_id: str
