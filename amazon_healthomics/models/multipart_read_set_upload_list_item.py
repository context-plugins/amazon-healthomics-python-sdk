from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MultipartReadSetUploadListItem(SdkBaseModel):
    sequence_store_id: str = Field(alias="sequenceStoreId")
    """The sequence store ID used for the multipart upload."""

    upload_id: str = Field(alias="uploadId")
    """The ID for the initiated multipart upload."""

    source_file_type: str = Field(alias="sourceFileType")
    """The type of file the read set originated from."""

    subject_id: str = Field(alias="subjectId")
    """The read set source's subject ID."""

    sample_id: str = Field(alias="sampleId")
    """The read set source's sample ID."""

    generated_from: str = Field(alias="generatedFrom")
    """The source of an uploaded part."""

    reference_arn: str = Field(alias="referenceArn")
    """The source's reference ARN."""

    name: Optional[str] = UNSET
    """The name of a read set."""

    description: Optional[str] = UNSET
    """The description of a read set."""

    tags: Optional[dict[str, str]] = UNSET
    """Any tags you wish to add to a read set."""

    creation_time: str = Field(alias="creationTime")
    """The time stamp for when a direct upload was created."""


class MultipartReadSetUploadListItemDict(TypedDict):
    sequence_store_id: str
    upload_id: str
    source_file_type: str
    subject_id: str
    sample_id: str
    generated_from: str
    reference_arn: str
    name: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    creation_time: str
