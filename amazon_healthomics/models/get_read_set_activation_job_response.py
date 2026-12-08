from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .activate_read_set_source_item import ActivateReadSetSourceItem, ActivateReadSetSourceItemDict


class GetReadSetActivationJobResponse(SdkBaseModel):
    id: str
    """The job's ID."""

    sequence_store_id: str = Field(alias="sequenceStoreId")
    """The job's sequence store ID."""

    status: str
    """The job's status."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """The job's status message."""

    creation_time: str = Field(alias="creationTime")
    """When the job was created."""

    completion_time: Optional[str] = Field(default=UNSET, alias="completionTime")
    """When the job completed."""

    sources: Optional[list[ActivateReadSetSourceItem]] = UNSET
    """The job's source files."""


class GetReadSetActivationJobResponseDict(TypedDict):
    id: str
    sequence_store_id: str
    status: str
    status_message: NotRequired[str]
    creation_time: str
    completion_time: NotRequired[str]
    sources: NotRequired[list[ActivateReadSetSourceItemDict]]
