from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartReadSetExportJobResponse(SdkBaseModel):
    id: str
    """The job's ID."""

    sequence_store_id: str = Field(alias="sequenceStoreId")
    """The read set's sequence store ID."""

    destination: str
    """The job's output location."""

    status: str
    """The job's status."""

    creation_time: str = Field(alias="creationTime")
    """When the job was created."""


class StartReadSetExportJobResponseDict(TypedDict):
    id: str
    sequence_store_id: str
    destination: str
    status: str
    creation_time: str
