from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartReferenceImportJobResponse(SdkBaseModel):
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


class StartReferenceImportJobResponseDict(TypedDict):
    id: str
    reference_store_id: str
    role_arn: str
    status: str
    creation_time: str
