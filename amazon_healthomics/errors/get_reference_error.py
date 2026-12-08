from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_server_exception import InternalServerException
from ..models.range_not_satisfiable_exception import RangeNotSatisfiableException
from ..models.request_timeout_exception import RequestTimeoutException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.throttling_exception import ThrottlingException
from ..models.validation_exception import ValidationException

GetReferenceErrorBody: TypeAlias = (
    ValidationException
    | AccessDeniedException
    | ResourceNotFoundException
    | RequestTimeoutException
    | RangeNotSatisfiableException
    | ThrottlingException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetReferenceError:
    def map(self, status_code: int, content: bytes) -> GetReferenceErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 408:
                return decode_json[RequestTimeoutException](content)
            case 416:
                return decode_json[RangeNotSatisfiableException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


get_reference_error_mapper: Final[ErrorMapper[GetReferenceErrorBody]] = _GetReferenceError()
