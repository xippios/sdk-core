"""The JSON writers ``post_json``, ``put_json`` and ``patch_json``, and a DELETE through
``request`` (#178, #473, #661)."""

import json
from collections.abc import Awaitable, Callable
from typing import Any, cast

import httpx
import pytest
import respx

from xippios.core.client import AsyncClient, ClientConfig, MemoryCache, RateLimit, RetryPolicy
from xippios.core.errors import (
    InvalidRequestError,
    RateLimitError,
    UpstreamError,
    ValidationError,
    XippiosError,
)

BASE = "https://api.example.test"

WRITERS = ("post_json", "put_json", "patch_json")
"""The client's JSON writers, one per method (ADR-0037, decision 7; ADR-0071, decision 1)."""


class Sleeper:
    def __init__(self) -> None:
        self.calls: list[float] = []

    async def __call__(self, seconds: float) -> None:
        self.calls.append(seconds)


def make_client(
    sleeper: Sleeper | None = None, *, auth: httpx.Auth | None = None, **changes: object
) -> AsyncClient:
    arguments: dict[str, object] = {
        "source": "example",
        "version": "1",
        "base_url": BASE,
        "retry": RetryPolicy(max_attempts=3, backoff_base=0.1, jitter=False),
    }
    arguments.update(changes)
    config = ClientConfig(**arguments)  # type: ignore[arg-type]
    return AsyncClient(config, auth=auth, sleep=sleeper or Sleeper())


def writer(client: AsyncClient, name: str) -> Callable[..., Awaitable[Any]]:
    """The writer ``name`` of ``client``, e.g. ``writer(client, "put_json")``."""
    return cast(Callable[..., Awaitable[Any]], getattr(client, name))


def method_of(name: str) -> str:
    """The method the writer ``name`` sends: ``"PUT"`` for ``"put_json"``."""
    return name.removesuffix("_json").upper()


@pytest.mark.anyio
@pytest.mark.parametrize("name", WRITERS)
async def test_a_writer_sends_its_method_and_a_json_body_and_decodes_the_answer(
    respx_mock: respx.MockRouter, name: str
) -> None:
    route = respx_mock.route(method=method_of(name), url=f"{BASE}/v1/drafts/r-1").respond(
        200, json={"id": "r-1"}
    )
    client = make_client()
    answer = await writer(client, name)(
        "/v1/drafts/r-1", json={"message": {"raw": "eA"}}, params={"alt": "json"}
    )
    assert answer == {"id": "r-1"}
    assert route.call_count == 1
    sent = route.calls.last.request
    assert sent.method == method_of(name)
    assert sent.url.params["alt"] == "json"
    assert sent.headers["content-type"] == "application/json"
    assert json.loads(sent.content) == {"message": {"raw": "eA"}}


@pytest.mark.anyio
@pytest.mark.parametrize("name", WRITERS)
async def test_a_writer_sends_a_form_with_its_headers(
    respx_mock: respx.MockRouter, name: str
) -> None:
    # A source whose writes take form fields, with the charset declared.
    route = respx_mock.route(method=method_of(name), url=f"{BASE}/v1/journal/update.json").respond(
        200, json={"success": True, "insertId": 51}
    )
    client = make_client()
    form = "application/x-www-form-urlencoded; charset=UTF-8"
    answer = await writer(client, name)(
        "/v1/journal/update.json", data={"title": "x y"}, headers={"Content-Type": form}
    )
    assert answer == {"success": True, "insertId": 51}
    assert route.calls.last.request.headers["content-type"] == form
    assert route.calls.last.request.content == b"title=x+y"


@pytest.mark.anyio
@pytest.mark.parametrize("name", WRITERS)
@pytest.mark.parametrize("status", [200, 202, 204])
async def test_a_bodiless_answer_returns_none(
    respx_mock: respx.MockRouter, name: str, status: int
) -> None:
    respx_mock.route(method=method_of(name), url=f"{BASE}/v1/messages/m1").respond(status)
    client = make_client()
    assert await writer(client, name)("/v1/messages/m1") is None


@pytest.mark.anyio
async def test_a_delete_goes_through_request_and_sends_no_body(
    respx_mock: respx.MockRouter,
) -> None:
    # delete_json leaves for request (https://github.com/xippios/sdk-core/issues/473).
    route = respx_mock.delete(f"{BASE}/v1/items/7").respond(204)
    client = make_client()
    response = await client.request("DELETE", "/v1/items/7", params={"force": "true"})
    assert response.status_code == 204
    sent = route.calls.last.request
    assert sent.url.params["force"] == "true"
    assert sent.content == b""


@pytest.mark.anyio
@pytest.mark.parametrize("name", WRITERS)
async def test_a_body_that_is_not_json_raises_naming_the_path(
    respx_mock: respx.MockRouter, name: str
) -> None:
    method = method_of(name)
    respx_mock.route(method=method, url=f"{BASE}/v1/drafts").respond(200, text="<html>oops</html>")
    respx_mock.route(method=method, url=f"{BASE}/v1/drafts/r-1/send").respond(200, text=" ")
    client = make_client()
    with pytest.raises(ValidationError) as info:
        await writer(client, name)("/v1/drafts", json={})
    assert info.value.message == (
        "example: response from /v1/drafts is not JSON: Expecting value at line 1 column 1 (char 0)"
    )
    assert info.value.raw == "<html>oops</html>"
    with pytest.raises(ValidationError, match=r"^example: response from /v1/drafts/r-1/send "):
        await writer(client, name)("/v1/drafts/r-1/send")  # a blank body is a body


@pytest.mark.anyio
async def test_get_answer_refuses_an_empty_body(respx_mock: respx.MockRouter) -> None:
    """``None`` for a bodiless answer is the writers' alone, never the reader's."""
    respx_mock.get(f"{BASE}/v1/x").respond(204)
    with pytest.raises(ValidationError, match=r"^example: response from /v1/x is not JSON: "):
        await make_client().get_answer("/v1/x")


@pytest.mark.anyio
@pytest.mark.parametrize("method", ["POST", "PUT", "PATCH", "DELETE"])
async def test_a_write_call_goes_through_classify_and_the_write_retry_rule(
    respx_mock: respx.MockRouter, method: str
) -> None:
    route = respx_mock.route(method=method, url=f"{BASE}/v1/x").mock(
        side_effect=[
            httpx.Response(429, headers={"Retry-After": "1"}),
            httpx.Response(503, text="busy"),
        ]
    )
    sleeper = Sleeper()
    client = make_client(sleeper)
    with pytest.raises(RateLimitError):
        await write(client, method, "/v1/x")
    assert route.call_count == 1  # a 429 to a write is not repeated (ADR-0011)
    with pytest.raises(
        UpstreamError,
        match=rf"^503 from {method} /v1/x: busy\. The request was sent once and its outcome is "
        r"unknown\.$",
    ):
        await write(client, method, "/v1/x")
    assert route.call_count == 2  # nor a 5xx
    assert sleeper.calls == []

    def classify(response: httpx.Response) -> XippiosError | None:
        if response.json().get("success") is False:
            return InvalidRequestError("refused", source="example")
        return None

    respx_mock.route(method=method, url=f"{BASE}/v1/y").respond(200, json={"success": False})
    with pytest.raises(InvalidRequestError, match=r"^refused$"):
        await write(make_client(classify=classify), method, "/v1/y")


async def write(client: AsyncClient, method: str, path: str) -> object:
    """The writer of ``method``, e.g. ``put_json(path)``, or ``request("DELETE", path)``."""
    if method == "DELETE":
        return await client.request("DELETE", path)
    return await writer(client, f"{method.lower()}_json")(path)


@pytest.mark.anyio
@pytest.mark.rate_limited
@pytest.mark.parametrize("name", WRITERS)
async def test_a_writer_goes_through_the_hooks_and_the_limiter(
    respx_mock: respx.MockRouter, name: str
) -> None:
    respx_mock.route(method=method_of(name), url=f"{BASE}/v1/x").respond(200, json={"ok": True})
    before: list[str] = []
    observed: list[int] = []
    sleeper = Sleeper()
    client = make_client(
        sleeper,
        before_request=lambda request: before.append(request.method),
        observe=lambda response: observed.append(response.status_code),
        rate_limit=RateLimit(per_minute=60, burst=1),
    )
    await writer(client, name)("/v1/x", json={})
    await writer(client, name)("/v1/x", json={})
    assert before == [method_of(name)] * 2
    assert observed == [200, 200]
    assert len(sleeper.calls) == 1  # the second write waited for the limiter
    assert 0.9 <= sleeper.calls[0] <= 1.0


@pytest.mark.anyio
@pytest.mark.parametrize("name", WRITERS)
async def test_a_writer_takes_auth_and_never_touches_the_cache(
    respx_mock: respx.MockRouter, name: str
) -> None:
    route = respx_mock.route(method=method_of(name), url=f"{BASE}/v1/x").respond(
        200, json={"ok": True}
    )
    delete = respx_mock.delete(f"{BASE}/v1/x").respond(204)
    cache = MemoryCache()
    client = make_client(auth=httpx.BasicAuth("user", "pw"), cache=cache)
    for _ in range(2):
        await writer(client, name)("/v1/x", json={})
        await client.request("DELETE", "/v1/x")
    assert (route.call_count, delete.call_count) == (2, 2)  # neither answered from the cache
    assert len(cache) == 0  # nor stored in it
    assert "authorization" in route.calls.last.request.headers
    await writer(client, name)("/v1/x", json={}, auth=None)
    await client.request("DELETE", "/v1/x", auth=None)
    assert "authorization" not in route.calls.last.request.headers
    assert "authorization" not in delete.calls.last.request.headers


@pytest.mark.anyio
@pytest.mark.parametrize("name", WRITERS)
async def test_json_and_data_together_are_refused_before_sending(
    respx_mock: respx.MockRouter, name: str
) -> None:
    route = respx_mock.route(method=method_of(name), url=f"{BASE}/v1/x").respond(200, json={})
    before: list[httpx.Request] = []
    client = make_client(before_request=before.append)
    with pytest.raises(ValueError, match="json= or data=, not both"):
        await writer(client, name)("/v1/x", json={"a": 1}, data={"a": 1})
    assert not route.called
    assert before == []  # not even the hook saw a request
