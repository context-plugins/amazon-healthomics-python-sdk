from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tsv_options import TsvOptions, TsvOptionsDict
from .vcf_options import VcfOptions, VcfOptionsDict


class FormatOptions(SdkBaseModel):
    """Exactly one member is set."""

    tsv_options: Optional[TsvOptions] = Field(default=UNSET, alias="tsvOptions")
    vcf_options: Optional[VcfOptions] = Field(default=UNSET, alias="vcfOptions")


class FormatOptionsDict(TypedDict):
    tsv_options: NotRequired[TsvOptionsDict]
    vcf_options: NotRequired[VcfOptionsDict]
