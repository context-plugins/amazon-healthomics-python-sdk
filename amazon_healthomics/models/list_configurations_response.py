from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration_list_item import ConfigurationListItem, ConfigurationListItemDict


class ListConfigurationsResponse(SdkBaseModel):
    items: Optional[list[ConfigurationListItem]] = UNSET
    """List of configuration items."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Token for retrieving next page of results."""


class ListConfigurationsResponseDict(TypedDict):
    items: NotRequired[list[ConfigurationListItemDict]]
    next_token: NotRequired[str]
