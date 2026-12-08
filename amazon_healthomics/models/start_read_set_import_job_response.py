from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartReadSetImportJobResponse(SdkBaseModel):
    id: str
    """The job's ID."""

    sequence_store_id: str = Field(alias="sequenceStoreId")
    """The read set's sequence store ID."""

    role_arn: str = Field(alias="roleArn")
    """The job's service role ARN."""

    status: str
    """The job's status."""

    creation_time: str = Field(alias="creationTime")
    """When the job was created."""


class StartReadSetImportJobResponseDict(TypedDict):
    id: str
    sequence_store_id: str
    role_arn: str
    status: str
    creation_time: str
