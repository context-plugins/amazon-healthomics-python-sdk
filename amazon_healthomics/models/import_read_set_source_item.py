from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .source_files import SourceFiles, SourceFilesDict


class ImportReadSetSourceItem(SdkBaseModel):
    source_files: SourceFiles = Field(alias="sourceFiles")
    source_file_type: str = Field(alias="sourceFileType")
    """The source's file type."""

    status: str
    """The source's status."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """The source's status message."""

    subject_id: str = Field(alias="subjectId")
    """The source's subject ID."""

    sample_id: str = Field(alias="sampleId")
    """The source's sample ID."""

    generated_from: Optional[str] = Field(default=UNSET, alias="generatedFrom")
    """Where the source originated."""

    reference_arn: Optional[str] = Field(default=UNSET, alias="referenceArn")
    """The source's genome reference ARN."""

    name: Optional[str] = UNSET
    """The source's name."""

    description: Optional[str] = UNSET
    """The source's description."""

    tags: Optional[dict[str, str]] = UNSET
    """The source's tags."""

    read_set_id: Optional[str] = Field(default=UNSET, alias="readSetId")
    """The source's read set ID."""


class ImportReadSetSourceItemDict(TypedDict):
    source_files: SourceFilesDict
    source_file_type: str
    status: str
    status_message: NotRequired[str]
    subject_id: str
    sample_id: str
    generated_from: NotRequired[str]
    reference_arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    read_set_id: NotRequired[str]
