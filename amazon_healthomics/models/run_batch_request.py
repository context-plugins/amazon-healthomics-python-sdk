from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_run_settings import BatchRunSettings, BatchRunSettingsDict
from .default_run_setting import DefaultRunSetting, DefaultRunSettingDict


class RunBatchRequest(SdkBaseModel):
    batch_name: Optional[str] = Field(default=UNSET, alias="batchName")
    """An optional user-friendly name for the run batch."""

    request_id: str = Field(alias="requestId")
    """A client token used to deduplicate retry requests and prevent duplicate batches from being created."""

    tags: Optional[dict[str, str]] = UNSET
    """Amazon Web Services tags to associate with the batch resource. These tags are not inherited by individual runs.
    To tag individual runs, use defaultRunSetting.runTags."""

    default_run_setting: DefaultRunSetting = Field(alias="defaultRunSetting")
    batch_run_settings: BatchRunSettings = Field(alias="batchRunSettings")
    """Exactly one member is set."""


class RunBatchRequestDict(TypedDict):
    batch_name: NotRequired[str]
    request_id: str
    tags: NotRequired[dict[str, str]]
    default_run_setting: DefaultRunSettingDict
    batch_run_settings: BatchRunSettingsDict
