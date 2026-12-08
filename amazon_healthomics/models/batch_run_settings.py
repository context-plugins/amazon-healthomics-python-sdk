from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .inline_setting import InlineSetting, InlineSettingDict


class BatchRunSettings(SdkBaseModel):
    """Exactly one member is set."""

    inline_settings: Optional[list[InlineSetting]] = Field(default=UNSET, alias="inlineSettings")
    """A list of per-run configurations provided inline in the request. Each entry must include a unique runSettingId.
    Supports up to 100 entries. For batches with more than 100 runs, use s3UriSettings."""

    s3_uri_settings: Optional[str] = Field(default=UNSET, alias="s3UriSettings")
    """An Amazon S3 URI pointing to a JSON file containing per-run configurations. The file must be a JSON array in the
    same format as inlineSettings. Supports up to 100,000 run configurations. The maximum file size is 6 GB. The IAM
    service role in roleArn must have read access to this S3 object. HealthOmics validates access to the file during the
    synchronous API call and records the file's ETag. If the file is modified after submission, the batch fails."""


class BatchRunSettingsDict(TypedDict):
    inline_settings: NotRequired[list[InlineSettingDict]]
    s3_uri_settings: NotRequired[str]
