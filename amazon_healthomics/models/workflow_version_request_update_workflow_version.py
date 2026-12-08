from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WorkflowVersionRequestUpdateWorkflowVersion(SdkBaseModel):
    description: Optional[str] = UNSET
    """Description of the workflow version."""

    storage_type: Optional[str] = Field(default=UNSET, alias="storageType")
    """The default storage type for runs that use this workflow version. The storageType can be overridden at run time.
    DYNAMIC storage dynamically scales the storage up or down, based on file system utilization. STATIC storage
    allocates a fixed amount of storage. For more information about dynamic and static storage types, see Run storage
    types in the in the Amazon Web Services HealthOmics User Guide ."""

    storage_capacity: Optional[int] = Field(default=UNSET, alias="storageCapacity")
    """The default static storage capacity (in gibibytes) for runs that use this workflow version. The storageCapacity
    can be overwritten at run time. The storage capacity is not required for runs with a DYNAMIC storage type."""

    readme_markdown: Optional[str] = Field(default=UNSET, alias="readmeMarkdown")
    """The markdown content for the workflow version's README file. This provides documentation and usage information
    for users of this specific workflow version."""


class WorkflowVersionRequestUpdateWorkflowVersionDict(TypedDict):
    description: NotRequired[str]
    storage_type: NotRequired[str]
    storage_capacity: NotRequired[int]
    readme_markdown: NotRequired[str]
