from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .e_tag import ETag, ETagDict
from .sequence_information import SequenceInformation, SequenceInformationDict


class ReadSetListItem(SdkBaseModel):
    id: str
    """The read set's ID."""

    arn: str
    """The read set's ARN."""

    sequence_store_id: str = Field(alias="sequenceStoreId")
    """The read set's sequence store ID."""

    subject_id: Optional[str] = Field(default=UNSET, alias="subjectId")
    """The read set's subject ID."""

    sample_id: Optional[str] = Field(default=UNSET, alias="sampleId")
    """The read set's sample ID."""

    status: str
    """The read set's status."""

    name: Optional[str] = UNSET
    """The read set's name."""

    description: Optional[str] = UNSET
    """The read set's description."""

    reference_arn: Optional[str] = Field(default=UNSET, alias="referenceArn")
    """The read set's genome reference ARN."""

    file_type: str = Field(alias="fileType")
    """The read set's file type."""

    sequence_information: Optional[SequenceInformation] = Field(default=UNSET, alias="sequenceInformation")
    creation_time: str = Field(alias="creationTime")
    """When the read set was created."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """The status for a read set. It provides more detail as to why the read set has a status."""

    creation_type: Optional[str] = Field(default=UNSET, alias="creationType")
    """The creation type of the read set."""

    etag: Optional[ETag] = UNSET


class ReadSetListItemDict(TypedDict):
    id: str
    arn: str
    sequence_store_id: str
    subject_id: NotRequired[str]
    sample_id: NotRequired[str]
    status: str
    name: NotRequired[str]
    description: NotRequired[str]
    reference_arn: NotRequired[str]
    file_type: str
    sequence_information: NotRequired[SequenceInformationDict]
    creation_time: str
    status_message: NotRequired[str]
    creation_type: NotRequired[str]
    etag: NotRequired[ETagDict]
