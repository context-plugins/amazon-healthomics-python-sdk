from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .version_options import VersionOptions, VersionOptionsDict


class GetAnnotationStoreVersionResponse(SdkBaseModel):
    store_id: str = Field(alias="storeId")
    """The store ID for annotation store version."""

    id: str
    """The annotation store version ID."""

    status: str
    """The status of an annotation store version."""

    version_arn: str = Field(alias="versionArn")
    """The Arn for the annotation store."""

    name: str
    """The name of the annotation store."""

    version_name: str = Field(alias="versionName")
    """The name given to an annotation store version to distinguish it from others."""

    description: str
    """The description for an annotation store version."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time stamp for when an annotation store version was created."""

    update_time: RFC3339DateTime = Field(alias="updateTime")
    """The time stamp for when an annotation store version was updated."""

    tags: dict[str, str]
    """Any tags associated with an annotation store version."""

    version_options: Optional[VersionOptions] = Field(default=UNSET, alias="versionOptions")
    """Exactly one member is set."""

    status_message: str = Field(alias="statusMessage")
    """The status of an annotation store version."""

    version_size_bytes: int = Field(alias="versionSizeBytes")
    """The size of the annotation store version in Bytes."""


class GetAnnotationStoreVersionResponseDict(TypedDict):
    store_id: str
    id: str
    status: str
    version_arn: str
    name: str
    version_name: str
    description: str
    creation_time: RFC3339DateTime
    update_time: RFC3339DateTime
    tags: dict[str, str]
    version_options: NotRequired[VersionOptionsDict]
    status_message: str
    version_size_bytes: int
