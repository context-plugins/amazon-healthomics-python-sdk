from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_server_exception import InternalServerException
from ..models.request_timeout_exception import RequestTimeoutException
from ..models.throttling_exception import ThrottlingException
from ..models.validation_exception import ValidationException

ListReferenceStores2ErrorBody: TypeAlias = (
    ValidationException
    | AccessDeniedException
    | RequestTimeoutException
    | ThrottlingException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ListReferenceStores2Error:
    def map(self, status_code: int, content: bytes) -> ListReferenceStores2ErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 408:
                return decode_json[RequestTimeoutException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


list_reference_stores2_error_mapper: Final[ErrorMapper[ListReferenceStores2ErrorBody]] = _ListReferenceStores2Error()
