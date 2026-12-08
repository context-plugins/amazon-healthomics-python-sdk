from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ETag(SdkBaseModel):
    algorithm: Optional[str] = UNSET
    """The algorithm used to calculate the read set’s ETag(s)."""

    source1: Optional[str] = UNSET
    """The ETag hash calculated on Source1 of the read set."""

    source2: Optional[str] = UNSET
    """The ETag hash calculated on Source2 of the read set."""


class ETagDict(TypedDict):
    algorithm: NotRequired[str]
    source1: NotRequired[str]
    source2: NotRequired[str]
