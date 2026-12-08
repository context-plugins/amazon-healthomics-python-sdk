from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_config import VpcConfig, VpcConfigDict


class RunConfigurations(SdkBaseModel):
    vpc_config: Optional[VpcConfig] = Field(default=UNSET, alias="vpcConfig")


class RunConfigurationsDict(TypedDict):
    vpc_config: NotRequired[VpcConfigDict]
