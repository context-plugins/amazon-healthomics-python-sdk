from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SseConfig(SdkBaseModel):
    type_: str = Field(alias="type")
    """The encryption type."""

    key_arn: Optional[str] = Field(default=UNSET, alias="keyArn")
    """An encryption key ARN."""


class SseConfigDict(TypedDict):
    type_: str
    key_arn: NotRequired[str]
