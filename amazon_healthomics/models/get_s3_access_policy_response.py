from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.store_type import StoreTypeOrStr


class GetS3AccessPolicyResponse(SdkBaseModel):
    s3_access_point_arn: Optional[str] = Field(default=UNSET, alias="s3AccessPointArn")
    """The S3 access point ARN that has the access policy."""

    store_id: Optional[str] = Field(default=UNSET, alias="storeId")
    """The Amazon Web Services-generated Sequence Store or Reference Store ID."""

    store_type: Optional[StoreTypeOrStr] = Field(default=UNSET, alias="storeType")
    """The type of store associated with the access point."""

    update_time: Optional[str] = Field(default=UNSET, alias="updateTime")
    """The time when the policy was last updated."""

    s3_access_policy: str = Field(alias="s3AccessPolicy")
    """The current resource policy that controls S3 access on the store."""


class GetS3AccessPolicyResponseDict(TypedDict):
    s3_access_point_arn: NotRequired[str]
    store_id: NotRequired[str]
    store_type: NotRequired[StoreTypeOrStr]
    update_time: NotRequired[str]
    s3_access_policy: str
