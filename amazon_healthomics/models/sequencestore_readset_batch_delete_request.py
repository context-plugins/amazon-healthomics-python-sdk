from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SequencestoreReadsetBatchDeleteRequest(SdkBaseModel):
    ids: list[str]
    """The read sets' IDs."""


class SequencestoreReadsetBatchDeleteRequestDict(TypedDict):
    ids: list[str]
