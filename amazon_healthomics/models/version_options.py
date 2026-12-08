from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tsv_version_options import TsvVersionOptions, TsvVersionOptionsDict


class VersionOptions(SdkBaseModel):
    """Exactly one member is set."""

    tsv_version_options: Optional[TsvVersionOptions] = Field(default=UNSET, alias="tsvVersionOptions")


class VersionOptionsDict(TypedDict):
    tsv_version_options: NotRequired[TsvVersionOptionsDict]
