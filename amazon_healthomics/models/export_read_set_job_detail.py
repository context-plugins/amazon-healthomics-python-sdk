from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExportReadSetJobDetail(SdkBaseModel):
    id: str
    """The job's ID."""

    sequence_store_id: str = Field(alias="sequenceStoreId")
    """The job's sequence store ID."""

    destination: str
    """The job's destination in Amazon S3."""

    status: str
    """The job's status."""

    creation_time: str = Field(alias="creationTime")
    """When the job was created."""

    completion_time: Optional[str] = Field(default=UNSET, alias="completionTime")
    """When the job completed."""


class ExportReadSetJobDetailDict(TypedDict):
    id: str
    sequence_store_id: str
    destination: str
    status: str
    creation_time: str
    completion_time: NotRequired[str]
