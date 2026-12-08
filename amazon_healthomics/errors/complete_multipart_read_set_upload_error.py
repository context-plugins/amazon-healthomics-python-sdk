from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_server_exception import InternalServerException
from ..models.not_supported_operation_exception import NotSupportedOperationException
from ..models.request_timeout_exception import RequestTimeoutException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException
from ..models.throttling_exception import ThrottlingException
from ..models.validation_exception import ValidationException

CompleteMultipartReadSetUploadErrorBody: TypeAlias = (
    ValidationException
    | ServiceQuotaExceededException
    | AccessDeniedException
    | ResourceNotFoundException
    | NotSupportedOperationException
    | RequestTimeoutException
    | ThrottlingException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CompleteMultipartReadSetUploadError:
    def map(self, status_code: int, content: bytes) -> CompleteMultipartReadSetUploadErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 402:
                return decode_json[ServiceQuotaExceededException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 405:
                return decode_json[NotSupportedOperationException](content)
            case 408:
                return decode_json[RequestTimeoutException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


complete_multipart_read_set_upload_error_mapper: Final[
    ErrorMapper[CompleteMultipartReadSetUploadErrorBody]
] = _CompleteMultipartReadSetUploadError()
