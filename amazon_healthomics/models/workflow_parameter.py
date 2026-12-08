from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WorkflowParameter(SdkBaseModel):
    description: Optional[str] = UNSET
    """The parameter's description."""

    optional: Optional[bool] = UNSET
    """Whether the parameter is optional."""


class WorkflowParameterDict(TypedDict):
    description: NotRequired[str]
    optional: NotRequired[bool]
