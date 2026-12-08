from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RunLogLocation(SdkBaseModel):
    engine_log_stream: Optional[str] = Field(default=UNSET, alias="engineLogStream")
    """The log stream ARN for the engine log."""

    run_log_stream: Optional[str] = Field(default=UNSET, alias="runLogStream")
    """The log stream ARN for the run log."""


class RunLogLocationDict(TypedDict):
    engine_log_stream: NotRequired[str]
    run_log_stream: NotRequired[str]
