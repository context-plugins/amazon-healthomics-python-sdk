from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TsvVersionOptions(SdkBaseModel):
    annotation_type: Optional[str] = Field(default=UNSET, alias="annotationType")
    """The store version's annotation type."""

    format_to_header: Optional[dict[str, str]] = Field(default=UNSET, alias="formatToHeader")
    """The annotation store version's header key to column name mapping."""

    schema_value: Optional[list[str]] = Field(default=UNSET, alias="schema")
    """The TSV schema for an annotation store version."""


class TsvVersionOptionsDict(TypedDict):
    annotation_type: NotRequired[str]
    format_to_header: NotRequired[dict[str, str]]
    schema_value: NotRequired[list[str]]
