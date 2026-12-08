from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.annotation_store import AnnotationStore
from .apis.annotation_stores import AnnotationStores
from .apis.configuration import Configuration
from .apis.import_api import ImportApi
from .apis.operations import Operations
from .apis.referencestore import Referencestore
from .apis.referencestores import Referencestores
from .apis.run import Run
from .apis.run_group import RunGroup
from .apis.runbatch import Runbatch
from .apis.runcache import Runcache
from .apis.s3_accesspolicy import S3Accesspolicy
from .apis.sequencestore import Sequencestore
from .apis.sequencestores import Sequencestores
from .apis.share import Share
from .apis.tags import Tags
from .apis.variant_store import VariantStore
from .apis.variant_stores import VariantStores
from .apis.version import Version
from .apis.workflow import Workflow
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonHealthomicsClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AmazonHealthomicsClient(BaseAmazonHealthomicsClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def annotation_store(self) -> AnnotationStore:
        return AnnotationStore(self._raw_client, self._server, self._auth)

    @cached_property
    def annotation_stores(self) -> AnnotationStores:
        return AnnotationStores(self._raw_client, self._server, self._auth)

    @cached_property
    def configuration(self) -> Configuration:
        return Configuration(self._raw_client, self._server, self._auth)

    @cached_property
    def import_api(self) -> ImportApi:
        return ImportApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def referencestore(self) -> Referencestore:
        return Referencestore(self._raw_client, self._server, self._auth)

    @cached_property
    def referencestores(self) -> Referencestores:
        return Referencestores(self._raw_client, self._server, self._auth)

    @cached_property
    def run(self) -> Run:
        return Run(self._raw_client, self._server, self._auth)

    @cached_property
    def run_group(self) -> RunGroup:
        return RunGroup(self._raw_client, self._server, self._auth)

    @cached_property
    def runbatch(self) -> Runbatch:
        return Runbatch(self._raw_client, self._server, self._auth)

    @cached_property
    def runcache(self) -> Runcache:
        return Runcache(self._raw_client, self._server, self._auth)

    @cached_property
    def s3_accesspolicy(self) -> S3Accesspolicy:
        return S3Accesspolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def sequencestore(self) -> Sequencestore:
        return Sequencestore(self._raw_client, self._server, self._auth)

    @cached_property
    def sequencestores(self) -> Sequencestores:
        return Sequencestores(self._raw_client, self._server, self._auth)

    @cached_property
    def share(self) -> Share:
        return Share(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    @cached_property
    def variant_store(self) -> VariantStore:
        return VariantStore(self._raw_client, self._server, self._auth)

    @cached_property
    def variant_stores(self) -> VariantStores:
        return VariantStores(self._raw_client, self._server, self._auth)

    @cached_property
    def version(self) -> Version:
        return Version(self._raw_client, self._server, self._auth)

    @cached_property
    def workflow(self) -> Workflow:
        return Workflow(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonHealthomicsClient
