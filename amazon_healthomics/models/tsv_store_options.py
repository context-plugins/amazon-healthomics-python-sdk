from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TsvStoreOptions(SdkBaseModel):
    annotation_type: Optional[str] = Field(default=UNSET, alias="annotationType")
    """The store's annotation type."""

    format_to_header: Optional[dict[str, str]] = Field(default=UNSET, alias="formatToHeader")
    """The store's header key to column name mapping."""

    schema_value: Optional[list[str]] = Field(default=UNSET, alias="schema")
    """The store's schema."""


class TsvStoreOptionsDict(TypedDict):
    annotation_type: NotRequired[str]
    format_to_header: NotRequired[dict[str, str]]
    schema_value: NotRequired[list[str]]
