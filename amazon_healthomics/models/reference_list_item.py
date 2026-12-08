from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReferenceListItem(SdkBaseModel):
    id: str
    """The reference's ID."""

    arn: str
    """The reference's ARN."""

    reference_store_id: str = Field(alias="referenceStoreId")
    """The reference's store ID."""

    md5: str
    """The reference's MD5 checksum."""

    status: Optional[str] = UNSET
    """The reference's status."""

    name: Optional[str] = UNSET
    """The reference's name."""

    description: Optional[str] = UNSET
    """The reference's description."""

    creation_time: str = Field(alias="creationTime")
    """When the reference was created."""

    update_time: str = Field(alias="updateTime")
    """When the reference was updated."""


class ReferenceListItemDict(TypedDict):
    id: str
    arn: str
    reference_store_id: str
    md5: str
    status: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    creation_time: str
    update_time: str
