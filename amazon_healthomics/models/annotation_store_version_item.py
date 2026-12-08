from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class AnnotationStoreVersionItem(SdkBaseModel):
    store_id: str = Field(alias="storeId")
    """The store ID for an annotation store version."""

    id: str
    """The annotation store version ID."""

    status: str
    """The status of an annotation store version."""

    version_arn: str = Field(alias="versionArn")
    """The Arn for an annotation store version."""

    name: str
    """A name given to an annotation store version to distinguish it from others."""

    version_name: str = Field(alias="versionName")
    """The name of an annotation store version."""

    description: str
    """The description of an annotation store version."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time stamp for when an annotation store version was created."""

    update_time: RFC3339DateTime = Field(alias="updateTime")
    """The time stamp for when an annotation store version was updated."""

    status_message: str = Field(alias="statusMessage")
    """The status of an annotation store version."""

    version_size_bytes: int = Field(alias="versionSizeBytes")
    """The size of an annotation store version in Bytes."""


class AnnotationStoreVersionItemDict(TypedDict):
    store_id: str
    id: str
    status: str
    version_arn: str
    name: str
    version_name: str
    description: str
    creation_time: RFC3339DateTime
    update_time: RFC3339DateTime
    status_message: str
    version_size_bytes: int
