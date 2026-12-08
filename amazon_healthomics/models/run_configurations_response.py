from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_config_response import VpcConfigResponse, VpcConfigResponseDict


class RunConfigurationsResponse(SdkBaseModel):
    vpc_config: Optional[VpcConfigResponse] = Field(default=UNSET, alias="vpcConfig")


class RunConfigurationsResponseDict(TypedDict):
    vpc_config: NotRequired[VpcConfigResponseDict]
