from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ShareDetails(SdkBaseModel):
    share_id: Optional[str] = Field(default=UNSET, alias="shareId")
    """The ID of the resource share."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The Arn of the shared resource."""

    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """The ID of the shared resource."""

    principal_subscriber: Optional[str] = Field(default=UNSET, alias="principalSubscriber")
    """The principal subscriber is the account that is sharing the resource."""

    owner_id: Optional[str] = Field(default=UNSET, alias="ownerId")
    """The account ID for the data owner. The owner creates the resource share."""

    status: Optional[str] = UNSET
    """The status of the share."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """The status message for a resource share. It provides additional details about the share status."""

    share_name: Optional[str] = Field(default=UNSET, alias="shareName")
    """The name of the resource share."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """The timestamp of when the resource share was created."""

    update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updateTime")
    """The timestamp of the resource share update."""


class ShareDetailsDict(TypedDict):
    share_id: NotRequired[str]
    resource_arn: NotRequired[str]
    resource_id: NotRequired[str]
    principal_subscriber: NotRequired[str]
    owner_id: NotRequired[str]
    status: NotRequired[str]
    status_message: NotRequired[str]
    share_name: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    update_time: NotRequired[RFC3339DateTime]
