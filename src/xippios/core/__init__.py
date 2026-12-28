"""xippios-core: the shared foundation of the xippios Python SDK family.

The names re-exported here are the public API: what consumers import (ADR-0059,
decision 3). A helper core calls itself and no consumer imports, ``EnvKeyAuth`` say,
stays importable from its own module only. The optional adapters
live in their own subpackages and are imported explicitly: ``xippios.core.mcp``,
``xippios.core.http``, ``xippios.core.testing``.
"""

from xippios.core._loop import sync
from xippios.core._tasks import tool_functions, tool_name
from xippios.core._version import __version__
from xippios.core.client import (
    Answer,
    AsyncClient,
    BearerToken,
    ClientConfig,
    Downloaded,
    KeyAuth,
    MemoryCache,
    ParsedKeep,
    QuotaPolicy,
    RateLimit,
    RenewingBearerAuth,
    RetryPolicy,
    check_dest,
)
from xippios.core.contract import EnvVar
from xippios.core.errors import (
    BODY_LIMIT,
    AuthError,
    ConfigError,
    InvalidRequestError,
    NotFoundError,
    QueryTooLarge,
    RateLimitError,
    TransportError,
    UnknownCode,
    UpstreamError,
    ValidationError,
    XippiosError,
    error_from_response,
    parse_retry_after,
    request_description,
)
from xippios.core.models import (
    NamedBy,
    Result,
    ResultCap,
    ResultMeta,
    UpstreamModel,
    newer_than,
    parse,
    parse_decimal,
)
from xippios.core.pagination import fetch_counted, fetch_pages
from xippios.core.redaction import REDACTED
from xippios.core.reference import (
    PackagedCodes,
    PackagedList,
    closest,
    load_json,
    matches,
    names_codes,
    nearest,
)
from xippios.core.series import Ceiling, fetch_periods
from xippios.core.tenants import TenantLock, Tenants, bind_tasks, list_task, tenant_instructions

__all__ = [
    "BODY_LIMIT",
    "REDACTED",
    "Answer",
    "AsyncClient",
    "AuthError",
    "BearerToken",
    "Ceiling",
    "ClientConfig",
    "ConfigError",
    "Downloaded",
    "EnvVar",
    "InvalidRequestError",
    "KeyAuth",
    "MemoryCache",
    "NamedBy",
    "NotFoundError",
    "PackagedCodes",
    "PackagedList",
    "ParsedKeep",
    "QueryTooLarge",
    "QuotaPolicy",
    "RateLimit",
    "RateLimitError",
    "RenewingBearerAuth",
    "Result",
    "ResultCap",
    "ResultMeta",
    "RetryPolicy",
    "TenantLock",
    "Tenants",
    "TransportError",
    "UnknownCode",
    "UpstreamError",
    "UpstreamModel",
    "ValidationError",
    "XippiosError",
    "__version__",
    "bind_tasks",
    "check_dest",
    "closest",
    "error_from_response",
    "fetch_counted",
    "fetch_pages",
    "fetch_periods",
    "list_task",
    "load_json",
    "matches",
    "names_codes",
    "nearest",
    "newer_than",
    "parse",
    "parse_decimal",
    "parse_retry_after",
    "request_description",
    "sync",
    "tenant_instructions",
    "tool_functions",
    "tool_name",
]
