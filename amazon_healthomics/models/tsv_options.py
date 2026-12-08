from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .read_options import ReadOptions, ReadOptionsDict


class TsvOptions(SdkBaseModel):
    read_options: Optional[ReadOptions] = Field(default=UNSET, alias="readOptions")


class TsvOptionsDict(TypedDict):
    read_options: NotRequired[ReadOptionsDict]
