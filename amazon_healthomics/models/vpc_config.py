from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VpcConfig(SdkBaseModel):
    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="securityGroupIds")
    """List of security group IDs. Maximum of 5 security groups allowed."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="subnetIds")
    """List of subnet IDs. Maximum of 16 subnets allowed."""

    vpc_owner_account_id: Optional[str] = Field(default=UNSET, alias="vpcOwnerAccountId")
    """The Amazon Web Services account ID of the cross-account VPC owner for RAM-shared VPC configurations."""


class VpcConfigDict(TypedDict):
    security_group_ids: NotRequired[list[str]]
    subnet_ids: NotRequired[list[str]]
    vpc_owner_account_id: NotRequired[str]
