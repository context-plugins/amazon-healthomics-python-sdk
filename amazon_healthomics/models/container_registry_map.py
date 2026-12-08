from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_mapping import ImageMapping, ImageMappingDict
from .registry_mapping import RegistryMapping, RegistryMappingDict


class ContainerRegistryMap(SdkBaseModel):
    registry_mappings: Optional[list[RegistryMapping]] = Field(default=UNSET, alias="registryMappings")
    """The mappings between upstream container registries and repository prefixes in your Amazon Elastic Container
    Registry (Amazon ECR) private registry. The list can include both pull through cache mappings and mappings for
    registries that Amazon Web Services HealthOmics copies images from."""

    image_mappings: Optional[list[ImageMapping]] = Field(default=UNSET, alias="imageMappings")
    """Image mappings specify path mappings between the ECR private repository and their corresponding external
    repositories."""


class ContainerRegistryMapDict(TypedDict):
    registry_mappings: NotRequired[list[RegistryMappingDict]]
    image_mappings: NotRequired[list[ImageMappingDict]]
