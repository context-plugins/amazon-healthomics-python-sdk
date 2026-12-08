from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartReadSetActivationJobSourceItem(SdkBaseModel):
    read_set_id: str = Field(alias="readSetId")
    """The source's read set ID."""


class StartReadSetActivationJobSourceItemDict(TypedDict):
    read_set_id: str
