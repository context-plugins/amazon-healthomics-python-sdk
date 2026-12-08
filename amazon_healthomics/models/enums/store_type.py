from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StoreType(str, Enum):
    """The type of store associated with the access point."""

    SEQUENCE_STORE = "SEQUENCE_STORE"
    REFERENCE_STORE = "REFERENCE_STORE"

    __str__ = str.__str__


StoreTypeOrStr: TypeAlias = Annotated[StoreType | str, open_enum_validator(StoreType)]
