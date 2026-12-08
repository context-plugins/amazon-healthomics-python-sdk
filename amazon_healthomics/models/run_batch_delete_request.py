from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RunBatchDeleteRequest(SdkBaseModel):
    batch_id: str = Field(alias="batchId")
    """The identifier portion of the run batch ARN."""


class RunBatchDeleteRequestDict(TypedDict):
    batch_id: str
