from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .file_information import FileInformation, FileInformationDict


class ReferenceFiles(SdkBaseModel):
    source: Optional[FileInformation] = UNSET
    index: Optional[FileInformation] = UNSET


class ReferenceFilesDict(TypedDict):
    source: NotRequired[FileInformationDict]
    index: NotRequired[FileInformationDict]
