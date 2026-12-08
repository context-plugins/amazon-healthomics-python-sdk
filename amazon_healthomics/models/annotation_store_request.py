from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reference_item import ReferenceItem, ReferenceItemDict
from .sse_config import SseConfig, SseConfigDict
from .store_options import StoreOptions, StoreOptionsDict


class AnnotationStoreRequest(SdkBaseModel):
    reference: Optional[ReferenceItem] = UNSET
    """Exactly one member is set."""

    name: Optional[str] = UNSET
    """A name for the store."""

    description: Optional[str] = UNSET
    """A description for the store."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags for the store."""

    version_name: Optional[str] = Field(default=UNSET, alias="versionName")
    """The name given to an annotation store version to distinguish it from other versions."""

    sse_config: Optional[SseConfig] = Field(default=UNSET, alias="sseConfig")
    store_format: str = Field(alias="storeFormat")
    """The annotation file format of the store."""

    store_options: Optional[StoreOptions] = Field(default=UNSET, alias="storeOptions")
    """Exactly one member is set."""


class AnnotationStoreRequestDict(TypedDict):
    reference: NotRequired[ReferenceItemDict]
    name: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    version_name: NotRequired[str]
    sse_config: NotRequired[SseConfigDict]
    store_format: str
    store_options: NotRequired[StoreOptionsDict]
