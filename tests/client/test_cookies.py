"""The client keeps no cookie of an upstream (https://github.com/xippios/sdk-core/issues/705).

Every answer of the test double sets a session's cookie, as an upstream that opens a session
for the first request does, and the double keeps the ``Cookie`` header of each request as it
arrived. A cookie that an answer set goes with no later request: not the next call's, not a
retry's, not one of an auth's own flow and not one on another event loop's pool. A ``Cookie``
header that the caller names is sent as it stands, and ``response.cookies`` still shows what
an answer set. A cookie that carries a credential goes by an ``httpx.Auth``, to the base URL's
origin alone.
"""

import asyncio
from collections.abc import Awaitable, Callable, Generator
from pathlib import Path
from typing import Any

import httpx
import pytest
from pydantic import SecretStr

from xippios.core import BearerToken, RenewingBearerAuth, sync
from xippios.core.client import AsyncClient, ClientConfig, RetryPolicy
from xippios.core.testing import send_once

BASE = "https://api.example.test/v1"
TOKEN_URL = "https://api.example.test/token"
"""On the base URL's origin, so a cookie of the token answer would reach the API's requests."""
SESSION = "JSESSIONID=made-up-session; Path=/; HttpOnly"
LOGIN = "login=made-up-login; Path=/"


class SetsCookies:
    """An upstream that sets a cookie with every answer, and keeps the ``Cookie`` it was sent.

    The API answers ``statuses`` in turn, then 200, each with ``SESSION``; ``TOKEN_URL``
    answers a made-up bearer with ``LOGIN``.
    """

    def __init__(self, *statuses: int) -> None:
        self.statuses = list(statuses)
        self.cookies: list[str | None] = []
        """The ``Cookie`` header of each request, ``None`` where it had none, oldest first."""

    def __call__(self, request: httpx.Request) -> httpx.Response:
        self.cookies.append(request.headers.get("cookie"))
        if str(request.url) == TOKEN_URL:
            token = {"access_token": "made-up-bearer", "expires_in": 3600}
            return httpx.Response(200, json=token, headers={"Set-Cookie": LOGIN})
        status = self.statuses.pop(0) if self.statuses else 200
        return httpx.Response(status, json={"ok": True}, headers={"Set-Cookie": SESSION})


async def no_sleep(_: float) -> None:
    return None


def make_client(
    upstream: SetsCookies, *, auth: httpx.Auth | None = None, **changes: object
) -> AsyncClient:
    arguments: dict[str, object] = {
        "source": "example",
        "version": "1",
        "base_url": BASE,
        "retry": RetryPolicy(max_attempts=3, jitter=False),
    }
    arguments.update(changes)
    config = ClientConfig(**arguments)  # type: ignore[arg-type]
    return AsyncClient(config, auth=auth, transport=httpx.MockTransport(upstream), sleep=no_sleep)


Call = Callable[[AsyncClient, Path], Awaitable[object]]

CALLS: dict[str, Call] = {
    "request": lambda client, _: client.request("GET", "/things"),
    "get_answer": lambda client, _: client.get_answer("/things"),
    "post_json": lambda client, _: client.post_json("/things", json={"name": "First thing"}),
    "download": lambda client, folder: client.download("/files/things.csv", folder / "a.csv"),
    "send_once": lambda client, _: send_once.async_fn(client, "/things"),
}
"""Each way a request leaves the client: a read, a decoded read, a write, a download that
streams to its file, and the recorder's request sent once."""


@pytest.mark.anyio
@pytest.mark.parametrize("call", CALLS)
async def test_a_cookie_that_an_answer_set_goes_with_no_later_request(
    call: str, tmp_path: Path
) -> None:
    upstream = SetsCookies()
    client = make_client(upstream)
    for _ in range(3):
        await CALLS[call](client, tmp_path)
    await client.aclose()
    assert upstream.cookies == [None, None, None]


@pytest.mark.anyio
async def test_an_answer_shows_the_cookies_it_set_and_they_go_no_further() -> None:
    upstream = SetsCookies()
    client = make_client(upstream)
    answer = await client.request("GET", "/things")
    await client.request("GET", "/things")
    await client.aclose()
    assert answer.cookies["JSESSIONID"] == "made-up-session"
    assert upstream.cookies == [None, None]


@pytest.mark.anyio
async def test_a_retry_carries_no_cookie_of_the_answer_it_repeats() -> None:
    upstream = SetsCookies(503, 503)
    client = make_client(upstream)
    await client.get_answer("/things")
    await client.aclose()
    assert upstream.cookies == [None, None, None], "two 503s, then the 200"


class LoginAuth(RenewingBearerAuth):
    """A login on the base URL's origin whose answer sets a cookie of its own."""

    def token_request(self, request: httpx.Request) -> httpx.Request:
        return httpx.Request("POST", TOKEN_URL, data={"grant_type": "client_credentials"})

    def read_token(self, response: httpx.Response) -> BearerToken:
        answer = response.json()
        return BearerToken(SecretStr(answer["access_token"]), answer["expires_in"])


@pytest.mark.anyio
async def test_no_request_of_an_auth_s_flow_carries_a_cookie() -> None:
    """The first call exchanges, then reads; the second is refused with a 401, renews and reads
    again: no request of the two calls, the token requests and the resend among them, carries
    the cookie of the token answer or of an API answer."""
    upstream = SetsCookies()
    client = make_client(upstream, auth=LoginAuth(source="example"))
    await client.get_answer("/things")
    upstream.statuses = [401]
    await client.get_answer("/things")
    await client.aclose()
    assert upstream.cookies == [None, None, None, None, None], (
        "exchange, read; read refused, exchange, resend"
    )


def test_no_pool_keeps_a_cookie_on_any_event_loop() -> None:
    """A sync facade's calls run on core's own loop, an async caller's on its loop: each loop
    has its pool, and neither sends a cookie that an answer set."""
    upstream = SetsCookies()
    client = make_client(upstream)

    async def fetch() -> None:
        await client.get_answer("/things")

    fetch_sync = sync(fetch)
    fetch_sync()
    fetch_sync()
    sync(client.aclose)()

    async def twice() -> None:
        await fetch()
        await fetch()
        await client.aclose()

    asyncio.run(twice())
    assert upstream.cookies == [None, None, None, None]


@pytest.mark.anyio
@pytest.mark.parametrize("where", ["configuration", "one request"])
async def test_a_cookie_that_the_caller_names_is_sent_as_it_stands(where: str) -> None:
    """A source whose upstream needs a cookie names it, in the client's headers or in one
    call's: that request carries it as written, and no answer's cookie is added to it or kept
    for the request after it."""
    upstream = SetsCookies()
    named = {"Cookie": "consent=made-up"}
    if where == "configuration":
        client = make_client(upstream, headers=named)
        for _ in range(3):
            await client.request("GET", "/things")
        expected: list[str | None] = ["consent=made-up"] * 3
    else:
        client = make_client(upstream)
        await client.request("GET", "/things")
        await client.request("GET", "/things", headers=named)
        await client.request("GET", "/things")
        expected = [None, "consent=made-up", None]
    await client.aclose()
    assert upstream.cookies == expected


class SessionAuth(httpx.Auth):
    """The session's cookie of a source whose upstream answers by one, sent as a credential."""

    def auth_flow(self, request: httpx.Request) -> Generator[httpx.Request, httpx.Response]:
        request.headers["Cookie"] = "session=made-up"
        yield request


@pytest.mark.anyio
@pytest.mark.parametrize(
    ("changes", "elsewhere"),
    [
        pytest.param({"auth": SessionAuth()}, None, id="an auth's"),
        pytest.param(
            {"headers": {"Cookie": "session=made-up"}}, "session=made-up", id="a header's"
        ),
    ],
)
async def test_only_an_auth_keeps_a_cookie_to_the_base_url_s_origin(
    changes: dict[str, Any], elsewhere: str | None
) -> None:
    """Why a cookie that carries a credential goes by an auth: the client sends its auth to the
    base URL's origin alone, and a header of its configuration to every origin
    (https://github.com/xippios/sdk-core/issues/715)."""
    upstream = SetsCookies()
    client = make_client(upstream, **changes)
    await client.request("GET", "/things")
    await client.request("GET", "https://files.example.test/things.csv")
    await client.aclose()
    assert upstream.cookies == ["session=made-up", elsewhere]
