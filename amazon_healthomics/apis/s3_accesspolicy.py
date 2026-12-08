from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_s3_access_policy_error import DeleteS3AccessPolicyErrorBody, delete_s3_access_policy_error_mapper
from ..errors.get_s3_access_policy_error import GetS3AccessPolicyErrorBody, get_s3_access_policy_error_mapper
from ..errors.put_s3_access_policy_error import PutS3AccessPolicyErrorBody, put_s3_access_policy_error_mapper
from ..models.get_s3_access_policy_response import GetS3AccessPolicyResponse
from ..models.put_s3_access_policy_response import PutS3AccessPolicyResponse
from ..models.s3_accesspolicy_request import S3AccesspolicyRequest, S3AccesspolicyRequestDict
from ..server.server import Server


class S3Accesspolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = S3AccesspolicyWithRawResponse(client, server, auth)

    def delete_s3_access_policy(
        self, s3_access_point_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an access policy for the specified store.

        Args:
            s3_access_point_arn: The S3 access point ARN that has the access policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException NotSupportedOperationException
                RequestTimeoutException ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                NotSupportedOperationException | RequestTimeoutException | ThrottlingException | InternalServerException
                | RawError``."""
        return unwrap(
            self._with_raw_response.delete_s3_access_policy(s3_access_point_arn, request_options=request_options)
        )

    def get_s3_access_policy(
        self, s3_access_point_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetS3AccessPolicyResponse:
        """Retrieves details about an access policy on a given store.

        Args:
            s3_access_point_arn: The S3 access point ARN that has the access policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException NotSupportedOperationException
                RequestTimeoutException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | NotSupportedOperationException |
                RequestTimeoutException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_s3_access_policy(s3_access_point_arn, request_options=request_options)
        )

    def put_s3_access_policy(
        self,
        s3_access_point_arn: str,
        *,
        body: S3AccesspolicyRequest | S3AccesspolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutS3AccessPolicyResponse:
        """Adds an access policy to the specified store.

        Args:
            s3_access_point_arn: The S3 access point ARN where you want to put the access policy.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException NotSupportedOperationException
                RequestTimeoutException ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                NotSupportedOperationException | RequestTimeoutException | ThrottlingException | InternalServerException
                | RawError``."""
        return unwrap(
            self._with_raw_response.put_s3_access_policy(
                s3_access_point_arn, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> S3AccesspolicyWithRawResponse:
        return self._with_raw_response


class AsyncS3Accesspolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncS3AccesspolicyWithRawResponse(client, server, auth)

    async def delete_s3_access_policy(
        self, s3_access_point_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an access policy for the specified store.

        Args:
            s3_access_point_arn: The S3 access point ARN that has the access policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException NotSupportedOperationException
                RequestTimeoutException ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                NotSupportedOperationException | RequestTimeoutException | ThrottlingException | InternalServerException
                | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_s3_access_policy(s3_access_point_arn, request_options=request_options)
        )

    async def get_s3_access_policy(
        self, s3_access_point_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetS3AccessPolicyResponse:
        """Retrieves details about an access policy on a given store.

        Args:
            s3_access_point_arn: The S3 access point ARN that has the access policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException NotSupportedOperationException
                RequestTimeoutException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | NotSupportedOperationException |
                RequestTimeoutException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_s3_access_policy(s3_access_point_arn, request_options=request_options)
        )

    async def put_s3_access_policy(
        self,
        s3_access_point_arn: str,
        *,
        body: S3AccesspolicyRequest | S3AccesspolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutS3AccessPolicyResponse:
        """Adds an access policy to the specified store.

        Args:
            s3_access_point_arn: The S3 access point ARN where you want to put the access policy.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException NotSupportedOperationException
                RequestTimeoutException ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                NotSupportedOperationException | RequestTimeoutException | ThrottlingException | InternalServerException
                | RawError``."""
        return unwrap(
            await self._with_raw_response.put_s3_access_policy(
                s3_access_point_arn, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncS3AccesspolicyWithRawResponse:
        return self._with_raw_response


class S3AccesspolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_s3_access_policy(
        self, s3_access_point_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteS3AccessPolicyErrorBody]:
        """Deletes an access policy for the specified store.

        Args:
            s3_access_point_arn: The S3 access point ARN that has the access policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/s3accesspolicy/{s3AccessPointArn}"),
            path_params=[param[str]("s3AccessPointArn", s3_access_point_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_s3_access_policy_error_mapper,
            request_options=request_options,
        )

    def get_s3_access_policy(
        self, s3_access_point_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetS3AccessPolicyResponse, GetS3AccessPolicyErrorBody]:
        """Retrieves details about an access policy on a given store.

        Args:
            s3_access_point_arn: The S3 access point ARN that has the access policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/s3accesspolicy/{s3AccessPointArn}"),
            path_params=[param[str]("s3AccessPointArn", s3_access_point_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetS3AccessPolicyResponse],
            error_mapper=get_s3_access_policy_error_mapper,
            request_options=request_options,
        )

    def put_s3_access_policy(
        self,
        s3_access_point_arn: str,
        *,
        body: S3AccesspolicyRequest | S3AccesspolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutS3AccessPolicyResponse, PutS3AccessPolicyErrorBody]:
        """Adds an access policy to the specified store.

        Args:
            s3_access_point_arn: The S3 access point ARN where you want to put the access policy.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/s3accesspolicy/{s3AccessPointArn}"),
            path_params=[param[str]("s3AccessPointArn", s3_access_point_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[S3AccesspolicyRequest | S3AccesspolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutS3AccessPolicyResponse],
            error_mapper=put_s3_access_policy_error_mapper,
            request_options=request_options,
        )


class AsyncS3AccesspolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_s3_access_policy(
        self, s3_access_point_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteS3AccessPolicyErrorBody]:
        """Deletes an access policy for the specified store.

        Args:
            s3_access_point_arn: The S3 access point ARN that has the access policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/s3accesspolicy/{s3AccessPointArn}"),
            path_params=[param[str]("s3AccessPointArn", s3_access_point_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_s3_access_policy_error_mapper,
            request_options=request_options,
        )

    async def get_s3_access_policy(
        self, s3_access_point_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetS3AccessPolicyResponse, GetS3AccessPolicyErrorBody]:
        """Retrieves details about an access policy on a given store.

        Args:
            s3_access_point_arn: The S3 access point ARN that has the access policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/s3accesspolicy/{s3AccessPointArn}"),
            path_params=[param[str]("s3AccessPointArn", s3_access_point_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetS3AccessPolicyResponse],
            error_mapper=get_s3_access_policy_error_mapper,
            request_options=request_options,
        )

    async def put_s3_access_policy(
        self,
        s3_access_point_arn: str,
        *,
        body: S3AccesspolicyRequest | S3AccesspolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutS3AccessPolicyResponse, PutS3AccessPolicyErrorBody]:
        """Adds an access policy to the specified store.

        Args:
            s3_access_point_arn: The S3 access point ARN where you want to put the access policy.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/s3accesspolicy/{s3AccessPointArn}"),
            path_params=[param[str]("s3AccessPointArn", s3_access_point_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[S3AccesspolicyRequest | S3AccesspolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutS3AccessPolicyResponse],
            error_mapper=put_s3_access_policy_error_mapper,
            request_options=request_options,
        )
