from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateMultipartReadSetUploadResponse(SdkBaseModel):
    sequence_store_id: str = Field(alias="sequenceStoreId")
    """The sequence store ID for the store that the read set will be created in."""

    upload_id: str = Field(alias="uploadId")
    """The ID for the initiated multipart upload."""

    source_file_type: str = Field(alias="sourceFileType")
    """The file type of the read set source."""

    subject_id: str = Field(alias="subjectId")
    """The source's subject ID."""

    sample_id: str = Field(alias="sampleId")
    """The source's sample ID."""

    generated_from: Optional[str] = Field(default=UNSET, alias="generatedFrom")
    """The source of the read set."""

    reference_arn: str = Field(alias="referenceArn")
    """The read set source's reference ARN."""

    name: Optional[str] = UNSET
    """The name of the read set."""

    description: Optional[str] = UNSET
    """The description of the read set."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags to add to the read set."""

    creation_time: str = Field(alias="creationTime")
    """The creation time of the multipart upload."""


class CreateMultipartReadSetUploadResponseDict(TypedDict):
    sequence_store_id: str
    upload_id: str
    source_file_type: str
    subject_id: str
    sample_id: str
    generated_from: NotRequired[str]
    reference_arn: str
    name: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    creation_time: str
