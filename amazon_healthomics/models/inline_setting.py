from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InlineSetting(SdkBaseModel):
    run_setting_id: str = Field(alias="runSettingId")
    """A customer-provided unique identifier for this run configuration within the batch. After submission, use
    ListRunsInBatch to map each runSettingId to the HealthOmics-generated runId."""

    name: Optional[str] = UNSET
    """An optional user-friendly name for this run."""

    output_uri: Optional[str] = Field(default=UNSET, alias="outputUri")
    """Override the destination S3 URI for this run's outputs."""

    priority: Optional[int] = UNSET
    """Override the priority for this run."""

    parameters: Optional[dict[str, Any]] = UNSET
    """Per-run workflow parameters. Merged with defaultRunSetting.parameters; values in this object take precedence when
    keys overlap."""

    output_bucket_owner_id: Optional[str] = Field(default=UNSET, alias="outputBucketOwnerId")
    """The expected Amazon Web Services account ID of the owner of the output S3 bucket for this run."""

    run_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="runTags")
    """Per-run Amazon Web Services tags. Merged with defaultRunSetting.runTags; values in this object take precedence
    when keys overlap."""

    engine_settings: Optional[dict[str, Any]] = Field(default=UNSET, alias="engineSettings")
    """Per-run engine-specific settings. Use this field to specify configuration options that are specific to the
    workflow engine (for example, Nextflow profiles). Overrides defaultRunSetting.engineSettings for this run."""


class InlineSettingDict(TypedDict):
    run_setting_id: str
    name: NotRequired[str]
    output_uri: NotRequired[str]
    priority: NotRequired[int]
    parameters: NotRequired[dict[str, Any]]
    output_bucket_owner_id: NotRequired[str]
    run_tags: NotRequired[dict[str, str]]
    engine_settings: NotRequired[dict[str, Any]]
