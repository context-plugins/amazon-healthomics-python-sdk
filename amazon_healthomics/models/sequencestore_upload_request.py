from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SequencestoreUploadRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """An idempotency token that can be used to avoid triggering multiple multipart uploads."""

    source_file_type: str = Field(alias="sourceFileType")
    """The type of file being uploaded."""

    subject_id: str = Field(alias="subjectId")
    """The source's subject ID."""

    sample_id: str = Field(alias="sampleId")
    """The source's sample ID."""

    generated_from: Optional[str] = Field(default=UNSET, alias="generatedFrom")
    """Where the source originated."""

    reference_arn: Optional[str] = Field(default=UNSET, alias="referenceArn")
    """The ARN of the reference."""

    name: str
    """The name of the read set."""

    description: Optional[str] = UNSET
    """The description of the read set."""

    tags: Optional[dict[str, str]] = UNSET
    """Any tags to add to the read set."""


class SequencestoreUploadRequestDict(TypedDict):
    client_token: NotRequired[str]
    source_file_type: str
    subject_id: str
    sample_id: str
    generated_from: NotRequired[str]
    reference_arn: NotRequired[str]
    name: str
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
