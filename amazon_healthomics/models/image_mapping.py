from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImageMapping(SdkBaseModel):
    source_image: Optional[str] = Field(default=UNSET, alias="sourceImage")
    """Specifies the URI of the source image in the upstream registry."""

    destination_image: Optional[str] = Field(default=UNSET, alias="destinationImage")
    """Specifies the URI of the corresponding image in the private ECR registry."""


class ImageMappingDict(TypedDict):
    source_image: NotRequired[str]
    destination_image: NotRequired[str]
