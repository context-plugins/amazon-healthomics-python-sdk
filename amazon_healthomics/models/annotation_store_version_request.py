from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .version_options import VersionOptions, VersionOptionsDict


class AnnotationStoreVersionRequest(SdkBaseModel):
    version_name: str = Field(alias="versionName")
    """The name given to an annotation store version to distinguish it from other versions."""

    description: Optional[str] = UNSET
    """The description of an annotation store version."""

    version_options: Optional[VersionOptions] = Field(default=UNSET, alias="versionOptions")
    """Exactly one member is set."""

    tags: Optional[dict[str, str]] = UNSET
    """Any tags added to annotation store version."""


class AnnotationStoreVersionRequestDict(TypedDict):
    version_name: str
    description: NotRequired[str]
    version_options: NotRequired[VersionOptionsDict]
    tags: NotRequired[dict[str, str]]
