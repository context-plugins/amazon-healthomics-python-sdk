from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VcfOptions(SdkBaseModel):
    ignore_qual_field: Optional[bool] = Field(default=UNSET, alias="ignoreQualField")
    """The file's ignore qual field setting."""

    ignore_filter_field: Optional[bool] = Field(default=UNSET, alias="ignoreFilterField")
    """The file's ignore filter field setting."""


class VcfOptionsDict(TypedDict):
    ignore_qual_field: NotRequired[bool]
    ignore_filter_field: NotRequired[bool]
