from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .activate_read_set_filter import ActivateReadSetFilter, ActivateReadSetFilterDict


class SequencestoreActivationjobsRequest(SdkBaseModel):
    filter: Optional[ActivateReadSetFilter] = UNSET


class SequencestoreActivationjobsRequestDict(TypedDict):
    filter: NotRequired[ActivateReadSetFilterDict]
