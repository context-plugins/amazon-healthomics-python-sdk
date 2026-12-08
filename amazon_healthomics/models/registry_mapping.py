from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegistryMapping(SdkBaseModel):
    upstream_registry_url: str = Field(alias="upstreamRegistryUrl")
    """The URI of the upstream registry."""

    ecr_repository_prefix: str = Field(alias="ecrRepositoryPrefix")
    """The repository prefix to use in the ECR private repository."""

    upstream_repository_prefix: Optional[str] = Field(default=UNSET, alias="upstreamRepositoryPrefix")
    """The repository prefix of the corresponding repository in the upstream registry."""

    ecr_account_id: Optional[str] = Field(default=UNSET, alias="ecrAccountId")
    """Account ID of the account that owns the upstream container image."""

    credential_arn: Optional[str] = Field(default=UNSET, alias="credentialArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that holds the credentials for
    the upstream registry. You must specify this value when Amazon Elastic Container Registry (Amazon ECR) doesn't
    support pull through cache for the upstream registry. HealthOmics supports only some of these registries. The
    workflow role must have permission to call the secretsmanager:GetSecretValue operation on the secret. For more
    information about the supported registries, see Container images in the Amazon Web Services HealthOmics User
    Guide."""


class RegistryMappingDict(TypedDict):
    upstream_registry_url: str
    ecr_repository_prefix: str
    upstream_repository_prefix: NotRequired[str]
    ecr_account_id: NotRequired[str]
    credential_arn: NotRequired[str]
