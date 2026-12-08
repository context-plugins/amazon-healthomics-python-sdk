from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportReferenceJobItem(SdkBaseModel):
    id: str
    """The job's ID."""

    reference_store_id: str = Field(alias="referenceStoreId")
    """The job's reference store ID."""

    role_arn: str = Field(alias="roleArn")
    """The job's service role ARN."""

    status: str
    """The job's status."""

    creation_time: str = Field(alias="creationTime")
    """When the job was created."""

    completion_time: Optional[str] = Field(default=UNSET, alias="completionTime")
    """When the job completed."""


class ImportReferenceJobItemDict(TypedDict):
    id: str
    reference_store_id: str
    role_arn: str
    status: str
    creation_time: str
    completion_time: NotRequired[str]
