from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .source_files import SourceFiles, SourceFilesDict


class StartReadSetImportJobSourceItem(SdkBaseModel):
    source_files: SourceFiles = Field(alias="sourceFiles")
    source_file_type: str = Field(alias="sourceFileType")
    """The source's file type."""

    subject_id: str = Field(alias="subjectId")
    """The source's subject ID."""

    sample_id: str = Field(alias="sampleId")
    """The source's sample ID."""

    generated_from: Optional[str] = Field(default=UNSET, alias="generatedFrom")
    """Where the source originated."""

    reference_arn: Optional[str] = Field(default=UNSET, alias="referenceArn")
    """The source's reference ARN."""

    name: Optional[str] = UNSET
    """The source's name."""

    description: Optional[str] = UNSET
    """The source's description."""

    tags: Optional[dict[str, str]] = UNSET
    """The source's tags."""


class StartReadSetImportJobSourceItemDict(TypedDict):
    source_files: SourceFilesDict
    source_file_type: str
    subject_id: str
    sample_id: str
    generated_from: NotRequired[str]
    reference_arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
