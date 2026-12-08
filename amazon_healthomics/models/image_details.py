from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImageDetails(SdkBaseModel):
    image: Optional[str] = UNSET
    """The URI of the container image."""

    image_digest: Optional[str] = Field(default=UNSET, alias="imageDigest")
    """The container image digest. If the image URI was transformed, this will be the digest of the container image
    referenced by the transformed URI."""

    source_image: Optional[str] = Field(default=UNSET, alias="sourceImage")
    """URI of the source registry. If the URI is from a third-party registry, Amazon Web Services HealthOmics transforms
    the URI to the corresponding ECR path, using the pull-through cache mapping rules."""


class ImageDetailsDict(TypedDict):
    image: NotRequired[str]
    image_digest: NotRequired[str]
    source_image: NotRequired[str]
