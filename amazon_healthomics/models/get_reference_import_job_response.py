from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .import_reference_source_item import ImportReferenceSourceItem, ImportReferenceSourceItemDict


class GetReferenceImportJobResponse(SdkBaseModel):
    id: str
    """The job's ID."""

    reference_store_id: str = Field(alias="referenceStoreId")
    """The job's reference store ID."""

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

    sources: list[ImportReferenceSourceItem]
    """The job's source files."""


class GetReferenceImportJobResponseDict(TypedDict):
    id: str
    reference_store_id: str
    role_arn: str
    status: str
    status_message: NotRequired[str]
    creation_time: str
    completion_time: NotRequired[str]
    sources: list[ImportReferenceSourceItemDict]
