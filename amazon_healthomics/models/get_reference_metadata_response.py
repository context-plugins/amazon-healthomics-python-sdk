from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reference_files import ReferenceFiles, ReferenceFilesDict


class GetReferenceMetadataResponse(SdkBaseModel):
    id: str
    """The reference's ID."""

    arn: str
    """The reference's ARN."""

    reference_store_id: str = Field(alias="referenceStoreId")
    """The reference's reference store ID."""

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

    files: Optional[ReferenceFiles] = UNSET
    creation_type: Optional[str] = Field(default=UNSET, alias="creationType")
    """The reference's creation type."""

    creation_job_id: Optional[str] = Field(default=UNSET, alias="creationJobId")
    """The reference's creation job ID."""


class GetReferenceMetadataResponseDict(TypedDict):
    id: str
    arn: str
    reference_store_id: str
    md5: str
    status: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    creation_time: str
    update_time: str
    files: NotRequired[ReferenceFilesDict]
    creation_type: NotRequired[str]
    creation_job_id: NotRequired[str]
