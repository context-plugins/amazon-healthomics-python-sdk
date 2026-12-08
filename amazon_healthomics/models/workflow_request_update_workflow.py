from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WorkflowRequestUpdateWorkflow(SdkBaseModel):
    name: Optional[str] = UNSET
    """A name for the workflow."""

    description: Optional[str] = UNSET
    """A description for the workflow."""

    storage_type: Optional[str] = Field(default=UNSET, alias="storageType")
    """The default storage type for runs that use this workflow. STATIC storage allocates a fixed amount of storage.
    DYNAMIC storage dynamically scales the storage up or down, based on file system utilization. For more information
    about static and dynamic storage, see Running workflows in the Amazon Web Services HealthOmics User Guide."""

    storage_capacity: Optional[int] = Field(default=UNSET, alias="storageCapacity")
    """The default static storage capacity (in gibibytes) for runs that use this workflow or workflow version."""

    readme_markdown: Optional[str] = Field(default=UNSET, alias="readmeMarkdown")
    """The markdown content for the workflow's README file. This provides documentation and usage information for users
    of the workflow."""


class WorkflowRequestUpdateWorkflowDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    storage_type: NotRequired[str]
    storage_capacity: NotRequired[int]
    readme_markdown: NotRequired[str]
