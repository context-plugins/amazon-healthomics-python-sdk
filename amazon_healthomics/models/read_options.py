from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReadOptions(SdkBaseModel):
    sep: Optional[str] = UNSET
    """The file's field separator."""

    encoding: Optional[str] = UNSET
    """The file's encoding."""

    quote: Optional[str] = UNSET
    """The file's quote character."""

    quote_all: Optional[bool] = Field(default=UNSET, alias="quoteAll")
    """Whether all values need to be quoted, or just those that contain quotes."""

    escape: Optional[str] = UNSET
    """A character for escaping quotes in the file."""

    escape_quotes: Optional[bool] = Field(default=UNSET, alias="escapeQuotes")
    """Whether quotes need to be escaped in the file."""

    comment: Optional[str] = UNSET
    """The file's comment character."""

    header: Optional[bool] = UNSET
    """Whether the file has a header row."""

    line_sep: Optional[str] = Field(default=UNSET, alias="lineSep")
    """A line separator for the file."""


class ReadOptionsDict(TypedDict):
    sep: NotRequired[str]
    encoding: NotRequired[str]
    quote: NotRequired[str]
    quote_all: NotRequired[bool]
    escape: NotRequired[str]
    escape_quotes: NotRequired[bool]
    comment: NotRequired[str]
    header: NotRequired[bool]
    line_sep: NotRequired[str]
