from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .source_reference import SourceReference, SourceReferenceDict


class DefinitionRepositoryDetails(SdkBaseModel):
    connection_arn: Optional[str] = Field(default=UNSET, alias="connectionArn")
    """The Amazon Resource Name (ARN) of the connection to the source code repository."""

    full_repository_id: Optional[str] = Field(default=UNSET, alias="fullRepositoryId")
    """The full repository identifier, including the repository owner and name. For example,
    'repository-owner/repository-name'."""

    source_reference: Optional[SourceReference] = Field(default=UNSET, alias="sourceReference")
    provider_type: Optional[str] = Field(default=UNSET, alias="providerType")
    """The provider type of the source code repository, such as Bitbucket, GitHub, GitHubEnterpriseServer, GitLab, and
    GitLabSelfManaged."""

    provider_endpoint: Optional[str] = Field(default=UNSET, alias="providerEndpoint")
    """The endpoint URL of the source code repository provider."""


class DefinitionRepositoryDetailsDict(TypedDict):
    connection_arn: NotRequired[str]
    full_repository_id: NotRequired[str]
    source_reference: NotRequired[SourceReferenceDict]
    provider_type: NotRequired[str]
    provider_endpoint: NotRequired[str]
