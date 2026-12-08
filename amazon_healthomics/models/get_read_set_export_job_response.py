from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export_read_set_detail import ExportReadSetDetail, ExportReadSetDetailDict


class GetReadSetExportJobResponse(SdkBaseModel):
    id: str
    """The job's ID."""

    sequence_store_id: str = Field(alias="sequenceStoreId")
    """The job's sequence store ID."""

    destination: str
    """The job's destination in Amazon S3."""

    status: str
    """The job's status."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """The job's status message."""

    creation_time: str = Field(alias="creationTime")
    """When the job was created."""

    completion_time: Optional[str] = Field(default=UNSET, alias="completionTime")
    """When the job completed."""

    read_sets: Optional[list[ExportReadSetDetail]] = Field(default=UNSET, alias="readSets")
    """The job's read sets."""


class GetReadSetExportJobResponseDict(TypedDict):
    id: str
    sequence_store_id: str
    destination: str
    status: str
    status_message: NotRequired[str]
    creation_time: str
    completion_time: NotRequired[str]
    read_sets: NotRequired[list[ExportReadSetDetailDict]]
