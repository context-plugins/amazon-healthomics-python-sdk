from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VpcConfigResponse(SdkBaseModel):
    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="securityGroupIds")
    """List of security group IDs."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="subnetIds")
    """List of subnet IDs."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="vpcId")
    """VPC ID computed from the provided subnet IDs."""

    vpc_owner_account_id: Optional[str] = Field(default=UNSET, alias="vpcOwnerAccountId")
    """The Amazon Web Services account ID of the cross-account VPC owner for RAM-shared VPC configurations."""


class VpcConfigResponseDict(TypedDict):
    security_group_ids: NotRequired[list[str]]
    subnet_ids: NotRequired[list[str]]
    vpc_id: NotRequired[str]
    vpc_owner_account_id: NotRequired[str]
