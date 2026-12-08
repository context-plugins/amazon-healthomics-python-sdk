from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reference_list_item import ReferenceListItem, ReferenceListItemDict


class ListReferencesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that's included if more results are available."""

    references: list[ReferenceListItem]
    """A list of references."""


class ListReferencesResponseDict(TypedDict):
    next_token: NotRequired[str]
    references: list[ReferenceListItemDict]
