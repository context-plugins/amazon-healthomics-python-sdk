from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Filter(SdkBaseModel):
    resource_arns: Optional[list[str]] = Field(default=UNSET, alias="resourceArns")
    """Filter based on the Amazon Resource Number (ARN) of the resource. You can specify up to 10 values."""

    status: Optional[list[str]] = UNSET
    """Filter based on the resource status. You can specify up to 10 values."""

    type_: Optional[list[str]] = Field(default=UNSET, alias="type")
    """The type of resources to be filtered. You can specify one or more of the resource types."""


class FilterDict(TypedDict):
    resource_arns: NotRequired[list[str]]
    status: NotRequired[list[str]]
    type_: NotRequired[list[str]]
