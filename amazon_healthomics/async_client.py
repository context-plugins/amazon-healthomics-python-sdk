from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.annotation_store import AsyncAnnotationStore
from .apis.annotation_stores import AsyncAnnotationStores
from .apis.configuration import AsyncConfiguration
from .apis.import_api import AsyncImportApi
from .apis.operations import AsyncOperations
from .apis.referencestore import AsyncReferencestore
from .apis.referencestores import AsyncReferencestores
from .apis.run import AsyncRun
from .apis.run_group import AsyncRunGroup
from .apis.runbatch import AsyncRunbatch
from .apis.runcache import AsyncRuncache
from .apis.s3_accesspolicy import AsyncS3Accesspolicy
from .apis.sequencestore import AsyncSequencestore
from .apis.sequencestores import AsyncSequencestores
from .apis.share import AsyncShare
from .apis.tags import AsyncTags
from .apis.variant_store import AsyncVariantStore
from .apis.variant_stores import AsyncVariantStores
from .apis.version import AsyncVersion
from .apis.workflow import AsyncWorkflow
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonHealthomicsClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAmazonHealthomicsClient(BaseAmazonHealthomicsClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonHealthomicsClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_HEALTHOMICS_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def annotation_store(self) -> AsyncAnnotationStore:
        return AsyncAnnotationStore(self._raw_client, self._server, self._auth)

    @cached_property
    def annotation_stores(self) -> AsyncAnnotationStores:
        return AsyncAnnotationStores(self._raw_client, self._server, self._auth)

    @cached_property
    def configuration(self) -> AsyncConfiguration:
        return AsyncConfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def import_api(self) -> AsyncImportApi:
        return AsyncImportApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def referencestore(self) -> AsyncReferencestore:
        return AsyncReferencestore(self._raw_client, self._server, self._auth)

    @cached_property
    def referencestores(self) -> AsyncReferencestores:
        return AsyncReferencestores(self._raw_client, self._server, self._auth)

    @cached_property
    def run(self) -> AsyncRun:
        return AsyncRun(self._raw_client, self._server, self._auth)

    @cached_property
    def run_group(self) -> AsyncRunGroup:
        return AsyncRunGroup(self._raw_client, self._server, self._auth)

    @cached_property
    def runbatch(self) -> AsyncRunbatch:
        return AsyncRunbatch(self._raw_client, self._server, self._auth)

    @cached_property
    def runcache(self) -> AsyncRuncache:
        return AsyncRuncache(self._raw_client, self._server, self._auth)

    @cached_property
    def s3_accesspolicy(self) -> AsyncS3Accesspolicy:
        return AsyncS3Accesspolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def sequencestore(self) -> AsyncSequencestore:
        return AsyncSequencestore(self._raw_client, self._server, self._auth)

    @cached_property
    def sequencestores(self) -> AsyncSequencestores:
        return AsyncSequencestores(self._raw_client, self._server, self._auth)

    @cached_property
    def share(self) -> AsyncShare:
        return AsyncShare(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    @cached_property
    def variant_store(self) -> AsyncVariantStore:
        return AsyncVariantStore(self._raw_client, self._server, self._auth)

    @cached_property
    def variant_stores(self) -> AsyncVariantStores:
        return AsyncVariantStores(self._raw_client, self._server, self._auth)

    @cached_property
    def version(self) -> AsyncVersion:
        return AsyncVersion(self._raw_client, self._server, self._auth)

    @cached_property
    def workflow(self) -> AsyncWorkflow:
        return AsyncWorkflow(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonHealthomicsClient
