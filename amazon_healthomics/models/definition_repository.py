from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .source_reference import SourceReference, SourceReferenceDict


class DefinitionRepository(SdkBaseModel):
    connection_arn: str = Field(alias="connectionArn")
    """The Amazon Resource Name (ARN) of the connection to the source code repository."""

    full_repository_id: str = Field(alias="fullRepositoryId")
    """The full repository identifier, including the repository owner and name. For example,
    'repository-owner/repository-name'."""

    source_reference: Optional[SourceReference] = Field(default=UNSET, alias="sourceReference")
    exclude_file_patterns: Optional[list[str]] = Field(default=UNSET, alias="excludeFilePatterns")
    """A list of file patterns to exclude when retrieving the workflow definition from the repository."""


class DefinitionRepositoryDict(TypedDict):
    connection_arn: str
    full_repository_id: str
    source_reference: NotRequired[SourceReferenceDict]
    exclude_file_patterns: NotRequired[list[str]]
