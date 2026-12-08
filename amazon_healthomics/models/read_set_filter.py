from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReadSetFilter(SdkBaseModel):
    name: Optional[str] = UNSET
    """A name to filter on."""

    status: Optional[str] = UNSET
    """A status to filter on."""

    reference_arn: Optional[str] = Field(default=UNSET, alias="referenceArn")
    """A genome reference ARN to filter on."""

    created_after: Optional[str] = Field(default=UNSET, alias="createdAfter")
    """The filter's start date."""

    created_before: Optional[str] = Field(default=UNSET, alias="createdBefore")
    """The filter's end date."""

    sample_id: Optional[str] = Field(default=UNSET, alias="sampleId")
    """The read set source's sample ID."""

    subject_id: Optional[str] = Field(default=UNSET, alias="subjectId")
    """The read set source's subject ID."""

    generated_from: Optional[str] = Field(default=UNSET, alias="generatedFrom")
    """Where the source originated."""

    creation_type: Optional[str] = Field(default=UNSET, alias="creationType")
    """The creation type of the read set."""


class ReadSetFilterDict(TypedDict):
    name: NotRequired[str]
    status: NotRequired[str]
    reference_arn: NotRequired[str]
    created_after: NotRequired[str]
    created_before: NotRequired[str]
    sample_id: NotRequired[str]
    subject_id: NotRequired[str]
    generated_from: NotRequired[str]
    creation_type: NotRequired[str]
