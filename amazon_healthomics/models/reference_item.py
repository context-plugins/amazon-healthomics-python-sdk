from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReferenceItem(SdkBaseModel):
    """Exactly one member is set."""

    reference_arn: Optional[str] = Field(default=UNSET, alias="referenceArn")
    """The reference's ARN."""


class ReferenceItemDict(TypedDict):
    reference_arn: NotRequired[str]
