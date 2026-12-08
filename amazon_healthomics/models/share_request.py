from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ShareRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The ARN of the resource to be shared."""

    principal_subscriber: str = Field(alias="principalSubscriber")
    """The principal subscriber is the account being offered shared access to the resource."""

    share_name: Optional[str] = Field(default=UNSET, alias="shareName")
    """A name that the owner defines for the share."""


class ShareRequestDict(TypedDict):
    resource_arn: str
    principal_subscriber: str
    share_name: NotRequired[str]
