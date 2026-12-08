from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .import_read_set_source_item import ImportReadSetSourceItem, ImportReadSetSourceItemDict


class GetReadSetImportJobResponse(SdkBaseModel):
    id: str
    """The job's ID."""

    sequence_store_id: str = Field(alias="sequenceStoreId")
    """The job's sequence store ID."""

    role_arn: str = Field(alias="roleArn")
    """The job's service role ARN."""

    status: str
    """The job's status."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """The job's status message."""

    creation_time: str = Field(alias="creationTime")
    """When the job was created."""

    completion_time: Optional[str] = Field(default=UNSET, alias="completionTime")
    """When the job completed."""

    sources: list[ImportReadSetSourceItem]
    """The job's source files."""


class GetReadSetImportJobResponseDict(TypedDict):
    id: str
    sequence_store_id: str
    role_arn: str
    status: str
    status_message: NotRequired[str]
    creation_time: str
    completion_time: NotRequired[str]
    sources: list[ImportReadSetSourceItemDict]
