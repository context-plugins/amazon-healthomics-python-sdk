from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SequenceInformation(SdkBaseModel):
    total_read_count: Optional[int] = Field(default=UNSET, alias="totalReadCount")
    """The sequence's total read count."""

    total_base_count: Optional[int] = Field(default=UNSET, alias="totalBaseCount")
    """The sequence's total base count."""

    generated_from: Optional[str] = Field(default=UNSET, alias="generatedFrom")
    """Where the sequence originated."""

    alignment: Optional[str] = UNSET
    """The sequence's alignment setting."""


class SequenceInformationDict(TypedDict):
    total_read_count: NotRequired[int]
    total_base_count: NotRequired[int]
    generated_from: NotRequired[str]
    alignment: NotRequired[str]
