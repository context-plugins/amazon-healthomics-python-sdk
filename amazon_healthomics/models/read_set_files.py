from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .file_information import FileInformation, FileInformationDict


class ReadSetFiles(SdkBaseModel):
    source1: Optional[FileInformation] = UNSET
    source2: Optional[FileInformation] = UNSET
    index: Optional[FileInformation] = UNSET


class ReadSetFilesDict(TypedDict):
    source1: NotRequired[FileInformationDict]
    source2: NotRequired[FileInformationDict]
    index: NotRequired[FileInformationDict]
