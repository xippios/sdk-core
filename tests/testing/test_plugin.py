import importlib
import logging
import sys
from pathlib import Path

import httpcore
import pytest

from xippios.core import tenants
from xippios.core.client import QuotaPolicy
from xippios.core.client.auth import EnvKeyAuth, RenewingBearerAuth
from xippios.core.client.ratelimit import TokenBucket
from xippios.core.testing.plugin import LIVE_ENV, live_enabled

# The pytester runs below install the plugin's patches themselves, in process. The outer
# test lifts its own (the markers here, the placeholder pin by the override below), or
# a marker in an inner run would prove nothing.
pytestmark = [pytest.mark.network, pytest.mark.rate_limited]


@pytest.fixture
def placeholder_api_key() -> None:
    """The outer test pins no key; an inner run pins it itself."""


POOL_SEND = httpcore.ConnectionPool.handle_request
POOL_SEND_ASYNC = httpcore.AsyncConnectionPool.handle_async_request
ACQUIRE = TokenBucket.acquire
PAUSE = QuotaPolicy._pause
KEY = EnvKeyAuth.key
CREDENTIAL = RenewingBearerAuth.credential
TEST_FILE = """
import pytest

@pytest.mark.live
def test_live():
    assert True

def test_offline():
    assert True
"""


def test_live_enabled(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv(LIVE_ENV, raising=False)
    assert live_enabled() is False
    monkeypatch.setenv(LIVE_ENV, "1")
    assert live_enabled() is True
    monkeypatch.setenv(LIVE_ENV, "yes")
    assert live_enabled() is False


def test_live_tests_are_skipped_unless_the_gate_is_open(
    pytester: pytest.Pytester, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv(LIVE_ENV, raising=False)
    pytester.makepyfile(TEST_FILE)
    result = pytester.runpytest("-p", "xippios.core.testing.plugin", "--strict-markers")
    result.assert_outcomes(passed=1, skipped=1)
    monkeypatch.setenv(LIVE_ENV, "1")
    result = pytester.runpytest("-p", "xippios.core.testing.plugin", "--strict-markers")
    result.assert_outcomes(passed=2)


def test_the_gate_follows_the_marker_not_a_name(
    pytester: pytest.Pytester, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv(LIVE_ENV, raising=False)
    pytester.mkpydir("live")
    (pytester.path / "live" / "test_named_live.py").write_text(
        "import pytest\n\n"
        "class TestLive:\n"
        "    def test_offline(self):\n"
        "        assert True\n\n"
        "@pytest.mark.live\n"
        "def test_marked():\n"
        "    assert True\n"
    )
    result = pytester.runpytest("-p", "xippios.core.testing.plugin", "--strict-markers")
    result.assert_outcomes(passed=1, skipped=1)


def write_ep_case(pytester: pytest.Pytester) -> None:
    """``tests/fixtures/ep/case.json``: ``GET https://h.test/p`` answered ``{"a": 1}``."""
    fixtures: Path = pytester.mkdir("tests") / "fixtures" / "ep"
    fixtures.mkdir(parents=True)
    (fixtures / "case.json").write_text(
        '{"recorded_at": "2026-10-20T00:00:00Z", "request": {"method": "GET",'
        ' "url": "https://h.test/p"}, "response": {"status": 200, "headers": [],'
        ' "body": "{\\"a\\": 1}", "body_base64": false}}'
    )


def test_replay_fixture_helper(pytester: pytest.Pytester) -> None:
    write_ep_case(pytester)
    pytester.makepyfile(
        """
        import httpx

        def test_uses_fixture(replay_fixture):
            route = replay_fixture("ep", "case")
            assert httpx.get("https://h.test/p?any=thing").json() == {"a": 1}
            assert route.called
        """
    )
    result = pytester.runpytest("-p", "xippios.core.testing.plugin")
    result.assert_outcomes(passed=1)


OFFLINE_TESTS = """
import socket

import httpx
import pytest

from xippios.core.client import AsyncClient, ClientConfig

URL = "https://tenant.example.test/v1/series?key=SECRET"
TENANT = ClientConfig(source="example", version="1", base_url="https://tenant.example.test")


def closed_port():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


CLOSED = f"http://127.0.0.1:{closed_port()}/v1/closed"


def outcome(url):
    try:
        httpx.get(url, timeout=2.0)
    except RuntimeError as exc:
        return str(exc)
    except httpx.TransportError as exc:
        return type(exc).__name__
    return "answered"


AT_COLLECTION = outcome("https://tenant.example.test/v1/at-collection")


@pytest.fixture(scope="module")
def module_download():
    return outcome("https://tenant.example.test/v1/module")


@pytest.fixture(scope="session")
def session_download():
    return outcome("https://tenant.example.test/v1/session")


def test_an_unmocked_request_is_refused():
    with pytest.raises(RuntimeError) as info:
        httpx.get(URL)
    message = str(info.value)
    assert message.startswith("network access in an offline test: GET /v1/series; ")
    assert "tenant" not in message
    assert "SECRET" not in message


@pytest.mark.anyio
async def test_an_unmocked_async_request_is_refused():
    refused = "^network access in an offline test: POST /v1/series; "
    async with httpx.AsyncClient() as client:
        with pytest.raises(RuntimeError, match=refused):
            await client.post(URL, json={})


def test_requests_at_collection_and_in_wider_fixtures_are_refused(
    module_download, session_download
):
    refused = "network access in an offline test: GET /v1/"
    assert AT_COLLECTION.startswith(refused + "at-collection; ")
    assert module_download.startswith(refused + "module; ")
    assert session_download.startswith(refused + "session; ")


def test_a_mocked_request_is_answered(respx_mock):
    respx_mock.get("https://tenant.example.test/v1/series").respond(200, json={"ok": True})
    assert httpx.get(URL).json() == {"ok": True}


@pytest.mark.anyio
async def test_a_mocked_async_request_is_answered(respx_mock):
    respx_mock.post("https://tenant.example.test/v1/series").respond(201)
    async with httpx.AsyncClient() as client:
        assert (await client.post(URL, json={})).status_code == 201


@pytest.mark.anyio
async def test_an_unmocked_download_is_refused(tmp_path):
    # ADR-0040: download goes through the client's pool, which the guard covers.
    refused = "^network access in an offline test: GET /v1/files/qs.csv; "
    with pytest.raises(RuntimeError, match=refused):
        await AsyncClient(TENANT).download("/v1/files/qs.csv?key=SECRET", tmp_path / "qs.csv")
    assert list(tmp_path.iterdir()) == []


@pytest.mark.anyio
async def test_a_mocked_download_writes_the_file(respx_mock, tmp_path):
    respx_mock.get("https://tenant.example.test/v1/files/qs.csv").respond(200, text="a\\n1\\n")
    got = await AsyncClient(TENANT).download("/v1/files/qs.csv", tmp_path / "qs.csv")
    assert (got.bytes, (tmp_path / "qs.csv").read_text()) == (4, "a\\n1\\n")


def test_a_transport_of_the_test_is_untouched():
    transport = httpx.MockTransport(lambda request: httpx.Response(204))
    with httpx.Client(transport=transport) as client:
        assert client.get(URL).status_code == 204


def test_a_pass_through_route_is_refused(respx_mock):
    route = respx_mock.get(CLOSED).pass_through()
    assert outcome(CLOSED).startswith("network access in an offline test: GET /v1/closed; ")
    assert route.called


@pytest.mark.anyio
async def test_an_async_pass_through_route_is_refused(respx_mock):
    respx_mock.get(CLOSED).pass_through()
    async with httpx.AsyncClient() as client:
        with pytest.raises(RuntimeError, match="^network access in an offline test: GET "):
            await client.get(CLOSED, timeout=2.0)


@pytest.mark.network
def test_a_pass_through_route_reaches_the_network_when_marked(respx_mock):
    route = respx_mock.get(CLOSED).pass_through()
    assert outcome(CLOSED) == "ConnectError"
    assert route.called


@pytest.mark.network
def test_a_network_test_reaches_the_real_transport():
    assert outcome(CLOSED) == "ConnectError"


@pytest.mark.network
@pytest.mark.anyio
async def test_an_async_network_test_reaches_the_real_transport():
    async with httpx.AsyncClient() as client:
        with pytest.raises(httpx.ConnectError):
            await client.get(CLOSED, timeout=2.0)


@pytest.mark.live
def test_a_live_test_reaches_the_real_transport():
    assert outcome(CLOSED) == "ConnectError"


def test_the_refusal_is_back_after_marked_tests():
    assert outcome(CLOSED).startswith("network access in an offline test: GET /v1/closed; ")
"""


def test_offline_tests_cannot_reach_the_network(
    pytester: pytest.Pytester, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Nothing enforced "no network in the default test run".
    monkeypatch.setenv(LIVE_ENV, "1")
    pytester.makepyfile(OFFLINE_TESTS)
    result = pytester.runpytest("-p", "xippios.core.testing.plugin", "--strict-markers")
    result.assert_outcomes(passed=15)
    # The inner session gave back the two pool methods it patched: the outer session's guard.
    assert httpcore.ConnectionPool.handle_request is POOL_SEND
    assert httpcore.AsyncConnectionPool.handle_async_request is POOL_SEND_ASYNC


LIMITER_TESTS = """
import pytest

from xippios.core.client import AsyncClient, ClientConfig, RateLimit
from xippios.core.client.ratelimit import TokenBucket

ACQUIRE = TokenBucket.acquire
CONFIG = ClientConfig(
    source="example",
    version="1",
    base_url="https://h.test",
    rate_limit=RateLimit(per_minute=60, burst=1),
)


class Sleeper:
    def __init__(self):
        self.calls = []

    async def __call__(self, seconds):
        self.calls.append(seconds)


@pytest.mark.anyio
async def test_replayed_requests_do_not_wait(replay_fixture):
    route = replay_fixture("ep", "case")
    sleeper = Sleeper()
    client = AsyncClient(CONFIG, sleep=sleeper)
    for _ in range(2):
        assert (await client.get_answer("/p")).payload == {"a": 1}
    assert route.call_count == 2
    assert sleeper.calls == []
    assert TokenBucket.acquire is not ACQUIRE


@pytest.mark.anyio
async def test_the_bypass_takes_no_token():
    bucket = TokenBucket(RateLimit(per_minute=60, burst=1), clock=lambda: 0.0)
    for _ in range(3):
        assert (await bucket.acquire()) == 0.0
    assert bucket._tokens == 1.0  # untouched: the burst is still there
    assert bucket.reserve() == 0.0
    assert bucket.reserve() > 0.0


@pytest.mark.anyio
@pytest.mark.rate_limited
async def test_a_rate_limited_test_waits(replay_fixture):
    replay_fixture("ep", "case")
    sleeper = Sleeper()
    client = AsyncClient(CONFIG, sleep=sleeper)
    await client.get("/p")
    await client.get("/p")
    assert sleeper.calls == [pytest.approx(1.0, abs=0.1)]
    assert TokenBucket.acquire is ACQUIRE


@pytest.mark.live
def test_a_live_test_keeps_the_limiter():
    assert TokenBucket.acquire is ACQUIRE
"""


def test_offline_tests_never_wait_on_the_rate_limiter(
    pytester: pytest.Pytester, monkeypatch: pytest.MonkeyPatch
) -> None:
    # A burst=1 source waited 1 s per replay.
    monkeypatch.setenv(LIVE_ENV, "1")
    write_ep_case(pytester)
    pytester.makepyfile(LIMITER_TESTS)
    result = pytester.runpytest("-p", "xippios.core.testing.plugin", "--strict-markers")
    result.assert_outcomes(passed=4)
    assert TokenBucket.acquire is ACQUIRE


QUOTA_TESTS = """
import httpx
import pytest

from xippios.core import AsyncClient, ClientConfig, QuotaPolicy, RateLimitError, RetryPolicy

PAUSE = QuotaPolicy._pause
SLEPT = []


async def sleep(seconds):
    SLEPT.append(seconds)


POLICY = QuotaPolicy(window=3600.0, sleep=sleep)
CLIENT = AsyncClient(
    POLICY.install(
        ClientConfig(
            source="example",
            version="1",
            base_url="https://h.test",
            retry=RetryPolicy(max_attempts=1),
        )
    )
)


@pytest.mark.anyio
async def test_a_replayed_429_spends_the_quota(respx_mock):
    respx_mock.get("https://h.test/p").respond(429, headers={"Retry-After": "3151"})
    with pytest.raises(RateLimitError):
        await CLIENT.get("/p")
    assert POLICY.snapshot().remaining == 0


@pytest.mark.anyio
async def test_the_next_test_is_neither_refused_nor_paused(respx_mock):
    assert POLICY.snapshot() is None
    route = respx_mock.get("https://h.test/p").respond(200, json={"a": 1})
    assert (await CLIENT.get_answer("/p")).payload == {"a": 1}
    assert route.call_count == 1
    assert SLEPT == []


@pytest.mark.anyio
async def test_a_quota_spent_in_the_test_neither_refuses_nor_pauses(respx_mock):
    route = respx_mock.get("https://h.test/p").mock(
        side_effect=[httpx.Response(429, headers={"Retry-After": "20"}), httpx.Response(200)]
    )
    with pytest.raises(RateLimitError):
        await CLIENT.get("/p")
    assert POLICY.snapshot().remaining == 0  # observed all the same
    await CLIENT.get("/p")
    assert route.call_count == 2
    assert SLEPT == []
    assert QuotaPolicy._pause is not PAUSE


@pytest.mark.anyio
@pytest.mark.rate_limited
async def test_a_rate_limited_test_keeps_the_pause(respx_mock):
    assert POLICY.snapshot() is None
    route = respx_mock.get("https://h.test/p").respond(429, headers={"Retry-After": "3151"})
    with pytest.raises(RateLimitError):
        await CLIENT.get("/p")
    with pytest.raises(RateLimitError, match="nothing was sent"):
        await CLIENT.get("/p")
    assert route.call_count == 1
    assert QuotaPolicy._pause is PAUSE


@pytest.mark.live
def test_a_live_test_keeps_the_policy():
    assert QuotaPolicy._pause is PAUSE
    assert POLICY.snapshot() is None  # the rate_limited test's spent quota was reset after it
"""


def test_a_replayed_429_leaves_no_quota_spent_for_later_tests(
    pytester: pytest.Pytester, monkeypatch: pytest.MonkeyPatch
) -> None:
    # A source's module-level QuotaPolicy would refuse every test after a replayed 429.
    monkeypatch.setenv(LIVE_ENV, "1")
    pytester.makepyfile(QUOTA_TESTS)
    result = pytester.runpytest("-p", "xippios.core.testing.plugin", "--strict-markers")
    result.assert_outcomes(passed=5)
    assert QuotaPolicy._pause is PAUSE


KEEP_TESTS = """
from datetime import UTC, datetime

import pytest

from xippios.core.client import Answer, ParsedKeep

KEEP = ParsedKeep[list[str]](lifetime=3600.0, maxsize=2)  # module-level, as a source keeps it


def keep_one():
    KEEP.set("k", Answer(["AF"], datetime.now(UTC)))


def test_an_offline_test_keeps_a_value():
    keep_one()
    assert KEEP.get("k") is not None


def test_the_next_test_starts_without_it():
    assert KEEP.get("k") is None
    keep_one()


@pytest.mark.live
def test_a_live_test_starts_without_it_too_and_keeps_what_it_reads():
    assert KEEP.get("k") is None  # cleared after the test before, not before this one
    keep_one()


@pytest.mark.live
def test_so_the_next_live_test_finds_it():
    assert KEEP.get("k") is not None


def test_an_offline_test_after_them_starts_without_it():
    assert KEEP.get("k") is None
"""


def test_every_parsed_keep_is_empty_around_an_offline_test(
    pytester: pytest.Pytester, monkeypatch: pytest.MonkeyPatch
) -> None:
    # A value that one test parsed never answers for the route that the next one mounts, nor an
    # offline test's for a live one, before which nothing is cleared (ADR-0075, decision 5).
    monkeypatch.setenv(LIVE_ENV, "1")
    pytester.makepyfile(KEEP_TESTS)
    result = pytester.runpytest("-p", "xippios.core.testing.plugin", "--strict-markers")
    result.assert_outcomes(passed=5)


CACHE_TESTS = """
import pytest

from xippios.core.client import MemoryCache
from xippios.core.client.cache import CachedResponse

CACHE = MemoryCache(lifetimes={"/": None})  # module-level, as a source keeps its client's
ENTRY = CachedResponse(status=200, headers=(), content=b"{}", stored_at=0.0)


def test_an_offline_test_stores_an_entry():
    CACHE.set("k", ENTRY, path="/v1/k")
    assert len(CACHE) == 1


def test_the_next_test_starts_without_it():
    assert len(CACHE) == 0


@pytest.mark.live
def test_a_live_test_keeps_what_it_stores():
    CACHE.set("k", ENTRY, path="/v1/k")


@pytest.mark.live
def test_so_the_next_live_test_finds_it():
    assert len(CACHE) == 1


def test_an_offline_test_after_them_starts_without_it():
    assert len(CACHE) == 0
"""


def test_every_memory_cache_is_empty_around_an_offline_test(
    pytester: pytest.Pytester, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Each source cleared its caches by hand.
    monkeypatch.setenv(LIVE_ENV, "1")
    pytester.makepyfile(CACHE_TESTS)
    result = pytester.runpytest("-p", "xippios.core.testing.plugin", "--strict-markers")
    result.assert_outcomes(passed=5)


LOOK_UP_TESTS = """
import pytest

from xippios.core import Answer, PackagedList
from xippios.core.models import utcnow

RECORDS = [{"code": "R1"}, {"code": "R9"}]
REGIONS = PackagedList(
    param="regions", endpoint="listRegions", fetched="2026-10-23", records=RECORDS[:1]
).codes("code")  # module-level, as a source declares its lists
SENT = []


async def get_regions():
    SENT.append("listRegions")
    return Answer(RECORDS, utcnow())


@pytest.mark.anyio
async def test_an_offline_test_looks_a_code_up():
    await REGIONS.look_up("region_code", "R9", get_regions)
    await REGIONS.look_up("region_code", "R9", get_regions)
    assert len(SENT) == 1


@pytest.mark.anyio
async def test_the_next_test_reads_the_list_again():
    await REGIONS.look_up("region_code", "R9", get_regions)
    assert len(SENT) == 2


@pytest.mark.live
@pytest.mark.anyio
async def test_a_live_test_keeps_the_list_it_reads():
    await REGIONS.look_up("region_code", "R9", get_regions)
    assert len(SENT) == 3


@pytest.mark.live
@pytest.mark.anyio
async def test_so_the_next_live_test_sends_nothing():
    await REGIONS.look_up("region_code", "R9", get_regions)
    assert len(SENT) == 3


@pytest.mark.anyio
async def test_an_offline_test_after_them_reads_the_list_again():
    await REGIONS.look_up("region_code", "R9", get_regions)
    assert len(SENT) == 4
"""


def test_every_list_a_look_up_kept_is_forgotten_around_an_offline_test(
    pytester: pytest.Pytester, monkeypatch: pytest.MonkeyPatch
) -> None:
    # A kept list would hide from the next test the request that its look-up sends
    # (https://github.com/xippios/sdk-core/issues/686).
    monkeypatch.setenv(LIVE_ENV, "1")
    pytester.makepyfile(LOOK_UP_TESTS)
    pytester.makeconftest('pytest_plugins = ["xippios.core.testing.plugin"]')
    result = pytester.runpytest("--strict-markers")
    result.assert_outcomes(passed=5)


SUMMARY_TESTS = """
import httpx
import pytest

from xippios.core import QuotaPolicy

POLICY = QuotaPolicy(
    limit_header="x-ratelimit-limit",
    remaining_header="x-ratelimit-remaining",
    window=3600.0,
    source="example",
)
QUIET = QuotaPolicy(window=3600.0, source="unused")  # no reading: no line


@pytest.mark.live
def test_a_live_call_reads_the_quota():
    POLICY.observe(
        httpx.Response(
            200,
            headers={"x-ratelimit-limit": "1000", "x-ratelimit-remaining": "998"},
            request=httpx.Request("GET", "https://tenant.example.test/v1?key=SECRET"),
        )
    )


def test_an_offline_test_after_it_resets_the_snapshot():
    assert POLICY.snapshot() is None
"""


@pytest.mark.parametrize(("gate", "lines"), [("1", 1), ("0", 0)])
def test_a_live_run_ends_with_the_quota_left(
    pytester: pytest.Pytester, monkeypatch: pytest.MonkeyPatch, gate: str, lines: int
) -> None:
    # A release PR reports the quota a live run left.
    monkeypatch.setenv(LIVE_ENV, gate)
    pytester.makepyfile(SUMMARY_TESTS)
    result = pytester.runpytest("-p", "xippios.core.testing.plugin", "--strict-markers")
    printed = [line for line in result.outlines if line.startswith("quota after the live run")]
    assert len(printed) == lines
    if lines:
        assert printed[0].startswith(
            "quota after the live run: example: 998 of 1000 requests left as of "
        )
        assert "tenant" not in result.stdout.str()
        assert "SECRET" not in result.stdout.str()


SENT = "requests sent by the live run"
IN_MEMORY = """
import httpcore
import httpx
import pytest

OK = [b"HTTP/1.1 200 OK\\r\\n", b"Content-Length: 0\\r\\n", b"Connection: close\\r\\n", b"\\r\\n"]
MOVED = [
    b"HTTP/1.1 302 Found\\r\\n",
    b"Location: https://files.example.test/a.csv\\r\\n",
    b"Content-Length: 0\\r\\n",
    b"Connection: close\\r\\n",
    b"\\r\\n",
]


@pytest.fixture(autouse=True)
def answered_in_memory(monkeypatch):
    # httpcore's mock streams stand in for the network: a request reaches the pool, and no
    # socket is opened. old.example.test redirects; every other host answers 200. A proxy
    # that the shell names would take the first answer as its tunnel's.
    for name in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY"):
        monkeypatch.delenv(name, raising=False)
        monkeypatch.delenv(name.lower(), raising=False)

    def connect(self, host, *port_and_options, **options):
        return httpcore.MockStream(list(MOVED if host == "old.example.test" else OK))

    async def connect_async(self, host, *port_and_options, **options):
        return httpcore.AsyncMockStream(list(MOVED if host == "old.example.test" else OK))

    monkeypatch.setattr(httpcore.SyncBackend, "connect_tcp", connect)
    monkeypatch.setattr(httpcore.AnyIOBackend, "connect_tcp", connect_async)
"""
COUNT_TESTS = (
    IN_MEMORY
    + """

from xippios.core.client import AsyncClient, ClientConfig


@pytest.mark.live
def test_a_live_test_sends_and_follows_a_redirect():
    assert httpx.get("https://api.example.test/v1/series?api_key=SECRET").status_code == 200
    moved = httpx.get("https://old.example.test/v1/a.csv", follow_redirects=True)
    assert (moved.status_code, len(moved.history)) == (200, 1)


@pytest.mark.live
@pytest.mark.anyio
async def test_a_live_test_sends_through_the_family_client():
    config = ClientConfig(source="example", version="1", base_url="https://api.example.test")
    client = AsyncClient(config)
    assert (await client.request("GET", "/v1/series")).status_code == 200
    await client.aclose()


@pytest.mark.live
def test_a_replayed_request_is_not_sent(replay_fixture):
    replay_fixture("ep", "case")
    assert httpx.get("https://h.test/p").json() == {"a": 1}


def test_an_offline_test_sends_nothing(replay_fixture):
    replay_fixture("ep", "case")
    assert httpx.get("https://h.test/p").json() == {"a": 1}
"""
)


@pytest.mark.parametrize(
    ("gate", "options", "outcomes", "lines"),
    [
        (
            "1",
            (),
            {"passed": 4},
            [f"{SENT}: 4 (api.example.test: 2, files.example.test: 1, old.example.test: 1)"],
        ),
        ("0", (), {"passed": 1, "skipped": 3}, []),
        ("1", ("-m", "not live"), {"passed": 1, "deselected": 3}, []),
    ],
    ids=["live", "gate-closed", "live-deselected"],
)
def test_a_live_run_ends_with_the_requests_it_sent(
    pytester: pytest.Pytester,
    monkeypatch: pytest.MonkeyPatch,
    gate: str,
    options: tuple[str, ...],
    outcomes: dict[str, int],
    lines: list[str],
) -> None:
    # sdk-core#335: a release PR reads its count of live calls from the log of the run.
    # Each hop of a redirect is a request; a replayed one never left the process.
    monkeypatch.setenv(LIVE_ENV, gate)
    monkeypatch.setattr(tenants, "_declared", False)  # no registry but the inner run's
    write_ep_case(pytester)
    pytester.makepyfile(COUNT_TESTS)
    result = pytester.runpytest("-p", "xippios.core.testing.plugin", "--strict-markers", *options)
    result.assert_outcomes(**outcomes)
    assert [line for line in result.outlines if line.startswith(SENT)] == lines
    assert "SECRET" not in result.stdout.str()
    assert "/v1/" not in "".join(lines)


SKIPPED_TESTS = """
import pytest

@pytest.mark.live
@pytest.mark.skipif(True, reason="the key is not set")
def test_live():
    raise AssertionError("never runs")

def test_offline():
    assert True
"""


@pytest.mark.parametrize(
    ("tests", "outcomes"),
    [(TEST_FILE, {"passed": 2}), (SKIPPED_TESTS, {"passed": 1, "skipped": 1})],
    ids=["sends-nothing", "skips-at-setup"],
)
def test_a_live_run_that_sends_nothing_says_so(
    pytester: pytest.Pytester,
    monkeypatch: pytest.MonkeyPatch,
    tests: str,
    outcomes: dict[str, int],
) -> None:
    # A nightly whose live tests all skip, its key unset say, is green and prints 0, which
    # no run that is not live prints (finding 1 of sdk-core#358).
    monkeypatch.setenv(LIVE_ENV, "1")
    monkeypatch.setattr(tenants, "_declared", False)
    pytester.makepyfile(tests)
    result = pytester.runpytest("-p", "xippios.core.testing.plugin", "--strict-markers")
    result.assert_outcomes(**outcomes)
    assert [line for line in result.outlines if line.startswith(SENT)] == [f"{SENT}: 0"]


TENANT_COUNT_TESTS = (
    IN_MEMORY
    + """

from xippios.core.tenants import Tenants

TENANTS = Tenants("example", list_var="EXAMPLE_TENANTS", param="org", fields=["SUBDOMAIN"])


@pytest.mark.live
def test_a_live_test_sends_to_a_tenant_host():
    assert httpx.get("https://acme.example.test/api/v1/account").status_code == 200
"""
)


def test_a_run_that_declares_tenants_names_no_host(
    pytester: pytest.Pytester, monkeypatch: pytest.MonkeyPatch
) -> None:
    # ADR-0030, decision 4: a multi-tenant source's host names its tenant, and the plugin
    # cannot tell a tenant's host from another, so a run that builds a registry names none.
    monkeypatch.setenv(LIVE_ENV, "1")
    monkeypatch.setattr(tenants, "_declared", False)
    pytester.makepyfile(TENANT_COUNT_TESTS)
    result = pytester.runpytest("-p", "xippios.core.testing.plugin", "--strict-markers")
    result.assert_outcomes(passed=1)
    printed = [line for line in result.outlines if line.startswith(SENT)]
    assert printed == [f"{SENT}: 1 (hosts not named: tenants declared)"]
    assert "acme" not in result.stdout.str()


PLACEHOLDER_TESTS = """
import os

import httpx
import pytest

from xippios.core.client import KeyAuth
from xippios.core.client.auth import EnvKeyAuth
from xippios.core.testing.plugin import PLACEHOLDER_KEY

KEY = EnvKeyAuth.key
SHELL = dict(os.environ)  # at collection, before any fixture: what direnv loaded
TENANTS = {
    name: KeyAuth(f"TENANT_{name.upper()}_KEY", location="header", name="X-Key")
    for name in ("a", "b")
}


@pytest.mark.live
def test_a_live_test_reads_the_shell_and_caches_the_key(placeholder_api_key):
    assert placeholder_api_key is None
    assert EnvKeyAuth.key is KEY
    assert os.environ["EXAMPLE_API_KEY"] == SHELL["EXAMPLE_API_KEY"] != PLACEHOLDER_KEY
    assert TENANTS["a"].key() == SHELL["TENANT_A_KEY"]  # now cached on the object


def test_the_secret_variables_hold_the_placeholder(placeholder_api_key):
    assert placeholder_api_key == PLACEHOLDER_KEY
    assert os.environ["EXAMPLE_API_KEY"] == PLACEHOLDER_KEY
    assert os.environ["OTHER_TOKEN"] == PLACEHOLDER_KEY
    assert os.environ["EXAMPLE_REGION"] == SHELL["EXAMPLE_REGION"]  # declared, but no secret
    assert os.environ["TENANT_A_KEY"] == SHELL["TENANT_A_KEY"]  # not declared in ENV_VARS


def test_every_auth_object_sends_the_placeholder(respx_mock):
    header = respx_mock.get("https://h.test/h", headers={"X-Key": PLACEHOLDER_KEY}).respond(200)
    for auth in TENANTS.values():  # "a" holds the live key, "b" has no variable at all
        httpx.get("https://h.test/h", auth=auth)
    assert header.call_count == 2
    query = respx_mock.get("https://h.test/q", params={"key": PLACEHOLDER_KEY}).respond(200)
    auth = KeyAuth("EXAMPLE_API_KEY", location="query", name="key", source="example")
    httpx.get("https://h.test/q", auth=auth)
    assert query.called


@pytest.mark.live
def test_a_later_live_test_gets_everything_back(placeholder_api_key):
    assert placeholder_api_key is None
    assert EnvKeyAuth.key is KEY
    assert os.environ["EXAMPLE_API_KEY"] == SHELL["EXAMPLE_API_KEY"]
    assert TENANTS["a"].key() == SHELL["TENANT_A_KEY"]
"""


@pytest.fixture
def shell_keys(monkeypatch: pytest.MonkeyPatch) -> None:
    """What direnv would have loaded: keys an offline test must never send."""
    monkeypatch.setenv(LIVE_ENV, "1")
    monkeypatch.setenv("EXAMPLE_API_KEY", "shell-key")
    monkeypatch.setenv("OTHER_TOKEN", "shell-token")
    monkeypatch.setenv("EXAMPLE_REGION", "shell-region")
    monkeypatch.setenv("TENANT_A_KEY", "shell-tenant-a")
    monkeypatch.delenv("TENANT_B_KEY", raising=False)


PLUGIN_CONFTEST = 'pytest_plugins = ["xippios.core.testing.plugin"]\n'


WRITTEN_PACKAGES = (["xippios", "example"], ["xippios", "other"])
"""The packages that the inner runs below write, each imported afresh by the next run."""


def write_repository(pytester: pytest.Pytester, files: dict[str, str]) -> None:
    """A repository's files, each by its path from the root, with its ``src/`` importable."""
    for path, content in files.items():
        target = pytester.path / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
    pytester.syspathinsert(pytester.path / "src")
    for name in [m for m in sys.modules if m.split(".")[:2] in WRITTEN_PACKAGES]:
        del sys.modules[name]  # a second run in one test imports the changed files
    importlib.invalidate_caches()


def write_source(
    pytester: pytest.Pytester, client: str, tests: str, conftest: str = PLUGIN_CONFTEST
) -> None:
    """A source laid out as the template renders it: ``xippios.example`` and its tests.

    ``client`` is its ``_client.py``, which the plugin reads ``ENV_VARS`` from, ``tests``
    its ``tests/test_source.py`` and ``conftest`` its ``tests/conftest.py``.
    """
    write_repository(
        pytester,
        {
            "src/xippios/example/__init__.py": "",
            "src/xippios/example/tasks.py": "__all__: list[str] = []\n",
            "src/xippios/example/_client.py": client,
            "tests/conftest.py": conftest,
            "tests/test_source.py": tests,
        },
    )


def secret_client(*names: str) -> str:
    """A ``_client.py`` whose ``ENV_VARS`` declares each of ``names`` secret and required."""
    entries = "".join(f"    EnvVar({name!r}, secret=True, required=True),\n" for name in names)
    return f"from xippios.core import EnvVar\n\nENV_VARS = (\n{entries})\n"


KEY_CLIENT = """
from xippios.core import EnvVar

ENV_VARS = (
    EnvVar("EXAMPLE_API_KEY", secret=True, required=True),
    EnvVar("OTHER_TOKEN", secret=True, required=False),
    EnvVar("EXAMPLE_REGION", secret=False, required=False),
)
"""


@pytest.mark.usefixtures("shell_keys")
def test_offline_tests_send_the_placeholder_key(pytester: pytest.Pytester) -> None:
    # Every source carried this fixture by hand (sdk-template 0.1.5).
    # The variables are the secret ones of _client.ENV_VARS, which the source declares once
    # (https://github.com/xippios/sdk-core/issues/475, part 6).
    write_source(pytester, KEY_CLIENT, PLACEHOLDER_TESTS)
    result = pytester.runpytest("tests", "--strict-markers", "--strict-config")
    result.assert_outcomes(passed=4)
    assert EnvKeyAuth.key is KEY


TENANT_CLIENT = """
from xippios.core import EnvVar, Tenants

ENV_VARS = (
    EnvVar("EXAMPLE_TENANTS", secret=False, required=False),
    EnvVar("EXAMPLE_<NAME>_SUBDOMAIN", secret=True, required=True),
    EnvVar("EXAMPLE_<NAME>_API_KEY", secret=True, required=True),
)
TENANTS = Tenants(
    "example",
    list_var="EXAMPLE_TENANTS",
    param="org",
    fields=("SUBDOMAIN", "API_KEY"),
    reserved=("demo", "sandbox"),
)
"""

TENANT_CONFTEST = """
import pytest

from xippios.example._client import TENANTS

pytest_plugins = ["xippios.core.testing.plugin"]


@pytest.fixture(autouse=True)
def demo_subdomain(request, monkeypatch):
    # As a source sets the host its fixtures were recorded at, after the plugin's fixture.
    if request.node.get_closest_marker("live") is None:
        monkeypatch.setenv(TENANTS.var("demo", "SUBDOMAIN"), "demo")
"""

TENANT_TESTS = """
import os

import pytest

from xippios.core.testing.plugin import PLACEHOLDER_KEY
from xippios.example._client import TENANTS

SHELL = dict(os.environ)


def test_each_reserved_tenant_s_secret_variables_hold_the_placeholder():
    assert os.environ["EXAMPLE_DEMO_API_KEY"] == PLACEHOLDER_KEY
    assert os.environ["EXAMPLE_SANDBOX_API_KEY"] == PLACEHOLDER_KEY
    assert os.environ["EXAMPLE_SANDBOX_SUBDOMAIN"] == PLACEHOLDER_KEY
    assert os.environ["EXAMPLE_DEMO_SUBDOMAIN"] == "demo"  # the conftest's, set after
    assert os.environ["EXAMPLE_ACME_API_KEY"] == SHELL["EXAMPLE_ACME_API_KEY"]  # no reserved one
    assert os.environ["EXAMPLE_TENANTS"] == SHELL["EXAMPLE_TENANTS"]  # declared, but no secret
    assert TENANTS.names() == ("acme", "demo", "sandbox")


@pytest.mark.live
def test_a_live_test_reads_the_shell():
    assert os.environ["EXAMPLE_DEMO_API_KEY"] == SHELL["EXAMPLE_DEMO_API_KEY"]
    assert os.environ["EXAMPLE_DEMO_SUBDOMAIN"] == SHELL["EXAMPLE_DEMO_SUBDOMAIN"]
    assert "EXAMPLE_SANDBOX_API_KEY" not in os.environ
"""


def test_a_pattern_holds_the_placeholder_for_each_reserved_tenant(
    pytester: pytest.Pytester, monkeypatch: pytest.MonkeyPatch
) -> None:
    # https://github.com/xippios/sdk-core/issues/475, part 6: a variable per tenant is set
    # for each reserved tenant of the registry that _client.py holds, and a source's own
    # fixture that sets one of them, its recorded host say, runs after the plugin's.
    monkeypatch.setenv(LIVE_ENV, "1")
    monkeypatch.setattr(tenants, "_declared", False)  # no registry but the inner run's
    monkeypatch.setenv("EXAMPLE_TENANTS", "acme")
    monkeypatch.setenv("EXAMPLE_ACME_API_KEY", "shell-acme-key")
    monkeypatch.setenv("EXAMPLE_ACME_SUBDOMAIN", "shell-acme")
    monkeypatch.setenv("EXAMPLE_DEMO_API_KEY", "shell-demo-key")
    monkeypatch.setenv("EXAMPLE_DEMO_SUBDOMAIN", "shell-demo")
    monkeypatch.delenv("EXAMPLE_SANDBOX_API_KEY", raising=False)
    monkeypatch.delenv("EXAMPLE_SANDBOX_SUBDOMAIN", raising=False)
    write_source(pytester, TENANT_CLIENT, TENANT_TESTS, TENANT_CONFTEST)
    result = pytester.runpytest("tests", "--strict-markers", "--strict-config")
    result.assert_outcomes(passed=2)


SHARED_TESTS = """
import os

from xippios.core.testing.plugin import PLACEHOLDER_KEY

SHELL = dict(os.environ)


def test_the_shared_package_s_secret_variable_holds_the_placeholder():
    assert os.environ["EXAMPLE_API_KEY"] == PLACEHOLDER_KEY
    assert os.environ["OTHER_TOKEN"] == SHELL["OTHER_TOKEN"]  # not declared
"""


@pytest.mark.usefixtures("shell_keys")
def test_a_shared_package_s_secret_variables_hold_the_placeholder(
    pytester: pytest.Pytester,
) -> None:
    # https://github.com/xippios/sdk-core/issues/538: a publisher's shared package holds a key
    # and no tasks.py (ADR-0065, decision 3), and declares the key's variable in a _client.py
    # of its own, as a source does; the plugin finds the package by that file.
    write_repository(
        pytester,
        {
            "src/xippios/example/shared/__init__.py": "",
            "src/xippios/example/shared/_client.py": secret_client("EXAMPLE_API_KEY"),
            "tests/conftest.py": PLUGIN_CONFTEST,
            "tests/test_shared.py": SHARED_TESTS,
        },
    )
    result = pytester.runpytest("tests", "--strict-markers", "--strict-config")
    result.assert_outcomes(passed=1)


NO_VARIABLE_TESTS = """
import os

from xippios.core.client import KeyAuth
from xippios.core.testing.plugin import PLACEHOLDER_KEY

SHELL = dict(os.environ)


def test_no_variable_holds_the_placeholder(placeholder_api_key):
    assert os.environ["EXAMPLE_API_KEY"] == SHELL["EXAMPLE_API_KEY"]
    assert os.environ["OTHER_TOKEN"] == SHELL["OTHER_TOKEN"]
    auth = KeyAuth("EXAMPLE_API_KEY", location="query", name="key", source="example")
    assert auth.key() == placeholder_api_key == PLACEHOLDER_KEY  # the pin on the class stands
"""


@pytest.mark.usefixtures("shell_keys")
def test_a_package_with_a_tasks_py_and_no_client_sets_no_variable_and_fails_nothing(
    pytester: pytest.Pytester,
) -> None:
    # https://github.com/xippios/sdk-core/issues/538: a package that holds no key has no
    # _client.py to declare one, and its tests run as any other's.
    write_repository(
        pytester,
        {
            "src/xippios/example/__init__.py": "",
            "src/xippios/example/tasks.py": "__all__: list[str] = []\n",
            "tests/conftest.py": PLUGIN_CONFTEST,
            "tests/test_source.py": NO_VARIABLE_TESTS,
        },
    )
    result = pytester.runpytest("tests", "--strict-markers", "--strict-config")
    result.assert_outcomes(passed=1)


@pytest.mark.usefixtures("shell_keys")
def test_a_repository_without_one_package_with_a_client_sets_no_variable(
    pytester: pytest.Pytester,
) -> None:
    # The package is the one with a _client.py under src/xippios/
    # (https://github.com/xippios/sdk-core/issues/538): core's own repository has none, and two
    # leave the plugin none to read, whichever of them holds a tasks.py.
    write_source(pytester, KEY_CLIENT, NO_VARIABLE_TESTS)
    write_repository(
        pytester,
        {
            "src/xippios/other/__init__.py": "",
            "src/xippios/other/_client.py": secret_client("OTHER_TOKEN"),
        },
    )
    result = pytester.runpytest("tests", "--strict-markers", "--strict-config")
    result.assert_outcomes(passed=1)


BESIDE_TESTS = """
import os

from xippios.core.testing.plugin import PLACEHOLDER_KEY
from xippios.other._client import ENV_VARS  # installed beside the source

SHELL = dict(os.environ)


def test_the_source_s_own_variables_alone_hold_the_placeholder():
    assert [entry.name_or_pattern for entry in ENV_VARS] == ["OTHER_TOKEN"]
    assert os.environ["EXAMPLE_API_KEY"] == PLACEHOLDER_KEY
    assert os.environ["OTHER_TOKEN"] == SHELL["OTHER_TOKEN"]
"""


@pytest.mark.usefixtures("shell_keys")
def test_a_package_installed_beside_the_source_is_not_read(pytester: pytest.Pytester) -> None:
    # A source that depends on its publisher's shared package (ADR-0065, decision 3) has a
    # second _client.py in its environment, here xippios.other installed in the repository's
    # .venv. The plugin reads the repository's own src/xippios/ alone, so the source's ENV_VARS
    # name each variable that its tests need, the shared key's among them.
    write_source(pytester, secret_client("EXAMPLE_API_KEY"), BESIDE_TESTS)
    site = ".venv/lib/site-packages"
    write_repository(
        pytester,
        {
            f"{site}/xippios/other/__init__.py": "",
            f"{site}/xippios/other/_client.py": secret_client("OTHER_TOKEN"),
        },
    )
    pytester.syspathinsert(pytester.path / site)
    result = pytester.runpytest("tests", "--strict-markers", "--strict-config")
    result.assert_outcomes(passed=1)


def test_the_plugin_registers_no_ini_option(
    pytester: pytest.Pytester, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The placeholder's list and the package under test left the ini file in 0.5.0
    # (https://github.com/xippios/sdk-core/issues/475): pytest warns a source that still
    # sets either, and refuses it under --strict-config.
    monkeypatch.delenv(LIVE_ENV, raising=False)
    pytester.makeini(
        "[pytest]\nxippios_placeholder_key_envs = EXAMPLE_API_KEY\n"
        "xippios_package = xippios.example\n"
    )
    pytester.makeconftest(PLUGIN_CONFTEST)
    pytester.makepyfile(TEST_FILE)
    result = pytester.runpytest()
    result.assert_outcomes(passed=1, skipped=1, warnings=2)
    result.stdout.fnmatch_lines(
        [
            "*Unknown config option: xippios_package*",
            "*Unknown config option: xippios_placeholder_key_envs*",
        ]
    )
    assert pytester.runpytest("--strict-config").ret == pytest.ExitCode.USAGE_ERROR


SOURCE_CONFTEST = """
import pytest

from xippios.core.client import KeyAuth

pytest_plugins = ["xippios.core.testing.plugin"]

VARIABLE = "EXAMPLE_API_KEY"
auth = KeyAuth(VARIABLE, location="query", name="key", source="example")
PLACEHOLDER_KEY = "placeholder-for-fixture-replay"  # pragma: allowlist secret


@pytest.fixture(autouse=True)
def placeholder_api_key(request, monkeypatch):
    if "live" in request.keywords:
        return None
    monkeypatch.setenv(VARIABLE, PLACEHOLDER_KEY)
    monkeypatch.setattr(auth, "key", lambda: PLACEHOLDER_KEY)
    return PLACEHOLDER_KEY


@pytest.fixture
def source_auth():
    return auth
"""

SOURCE_TESTS = """
import os

from xippios.core.client.auth import EnvKeyAuth
from xippios.core.testing.plugin import PLACEHOLDER_KEY

KEY = EnvKeyAuth.key
SHELL = dict(os.environ)


def test_the_source_fixture_overrides_the_plugin(placeholder_api_key, source_auth):
    assert placeholder_api_key == PLACEHOLDER_KEY
    assert source_auth.key() == placeholder_api_key
    assert os.environ["EXAMPLE_API_KEY"] == placeholder_api_key
    assert os.environ["OTHER_TOKEN"] == SHELL["OTHER_TOKEN"]  # the plugin's fixture did not run
    assert EnvKeyAuth.key is KEY
"""


@pytest.mark.usefixtures("shell_keys")
def test_a_source_fixture_of_the_same_name_overrides_the_plugin(
    pytester: pytest.Pytester,
) -> None:
    # A source on core 0.2.0 may keep the fixture it carries from sdk-template 0.1.5.
    write_source(pytester, secret_client("OTHER_TOKEN"), SOURCE_TESTS, SOURCE_CONFTEST)
    result = pytester.runpytest("tests", "--strict-markers", "--strict-config")
    result.assert_outcomes(passed=1)


BEARER_TESTS = """
import os

import httpx
import pytest
from pydantic import SecretStr

from xippios.core import BearerToken, ConfigError, RenewingBearerAuth
from xippios.core.testing.plugin import PLACEHOLDER_KEY

CREDENTIAL = RenewingBearerAuth.credential
SHELL = dict(os.environ)


class Login(RenewingBearerAuth):
    def token_request(self, request):
        return httpx.Request("POST", "https://login.test/token")

    def read_token(self, response):
        return BearerToken(SecretStr("made-up"), 3600.0)


@pytest.mark.live
def test_a_live_test_reads_the_shell(placeholder_api_key):
    assert placeholder_api_key is None
    assert RenewingBearerAuth.credential is CREDENTIAL
    assert Login().credential("EXAMPLE_SECRET") == SHELL["EXAMPLE_SECRET"]


def test_every_credential_of_a_token_request_is_the_placeholder():
    auth = Login(credentials={"EXAMPLE_GIVEN": "given-value"})
    assert auth.credential("EXAMPLE_USER") == PLACEHOLDER_KEY  # declared secret in ENV_VARS
    assert auth.credential("EXAMPLE_SECRET") == PLACEHOLDER_KEY  # not declared: the shell's
    assert auth.credential("EXAMPLE_GIVEN") == PLACEHOLDER_KEY  # given to the constructor


def test_an_unset_or_empty_variable_is_still_refused(monkeypatch):
    monkeypatch.delenv("EXAMPLE_SECRET")
    monkeypatch.setenv("EXAMPLE_USER", "")
    for name in ("EXAMPLE_SECRET", "EXAMPLE_USER", "EXAMPLE_MISSING"):
        with pytest.raises(ConfigError, match=f"^{name} is not set; "):
            Login().credential(name)


@pytest.mark.live
def test_a_later_live_test_gets_the_method_back(placeholder_api_key):
    assert placeholder_api_key is None
    assert RenewingBearerAuth.credential is CREDENTIAL
    assert Login().credential("EXAMPLE_USER") == SHELL["EXAMPLE_USER"]
"""


@pytest.fixture
def shell_credentials(monkeypatch: pytest.MonkeyPatch) -> None:
    """What direnv would have loaded for a login: values an offline test must never send."""
    monkeypatch.setenv(LIVE_ENV, "1")
    monkeypatch.setenv("EXAMPLE_USER", "shell-user")
    monkeypatch.setenv("EXAMPLE_SECRET", "shell-secret")
    monkeypatch.delenv("EXAMPLE_MISSING", raising=False)
    monkeypatch.delenv("EXAMPLE_GIVEN", raising=False)


@pytest.mark.usefixtures("shell_credentials")
def test_offline_tests_pin_the_placeholder_on_every_credential_of_a_token_request(
    pytester: pytest.Pytester,
) -> None:
    # https://github.com/xippios/sdk-core/issues/156: the pin covered EnvKeyAuth.key alone,
    # so a client id and secret held the placeholder only where the source declared them.
    write_source(pytester, secret_client("EXAMPLE_USER"), BEARER_TESTS)
    result = pytester.runpytest("tests", "--strict-markers", "--strict-config")
    result.assert_outcomes(passed=4)
    assert RenewingBearerAuth.credential is CREDENTIAL


REQUEST_LOGGERS = ("httpx", "httpcore", "httpx2", "httpcore2")

LOGGER_TESTS = """
import logging

import pytest

from xippios.core.mcp import ToolSet, build_server

NAMES = ("httpx", "httpcore", "httpx2", "httpcore2")
BEFORE = [logging.getLogger(name).level for name in NAMES]


def test_building_a_server_quiets_the_request_loggers():
    build_server(ToolSet("example", []))
    assert [logging.getLogger(name).level for name in NAMES] == [logging.WARNING] * 4


def test_the_next_test_gets_the_levels_back():
    assert [logging.getLogger(name).level for name in NAMES] == BEFORE


@pytest.mark.live
def test_a_live_test_quiets_them_too():
    build_server(ToolSet("example", []))


def test_and_the_next_test_gets_them_back_again():
    assert [logging.getLogger(name).level for name in NAMES] == BEFORE
"""


def test_request_logger_levels_are_restored_after_every_test(
    pytester: pytest.Pytester, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Core restored the levels in its own conftest only.
    monkeypatch.setenv(LIVE_ENV, "1")
    for name in REQUEST_LOGGERS:
        logging.getLogger(name).setLevel(logging.NOTSET)
    pytester.makepyfile(LOGGER_TESTS)
    result = pytester.runpytest("-p", "xippios.core.testing.plugin", "--strict-markers")
    result.assert_outcomes(passed=4)
    assert [logging.getLogger(name).level for name in REQUEST_LOGGERS] == [0, 0, 0, 0]


def test_the_plugin_restores_every_logger_that_building_a_server_quiets() -> None:
    from xippios.core.mcp import server
    from xippios.core.testing import plugin

    assert plugin._REQUEST_LOGGERS == server._REQUEST_LOGGERS == REQUEST_LOGGERS


PLUGIN_CONFTEST = """
import pytest

pytest_plugins = ["xippios.core.testing.plugin"]
"""

ANYIO_TESTS = """
import asyncio

import pytest


@pytest.mark.anyio
async def test_runs_on_asyncio(anyio_backend):
    assert anyio_backend == "asyncio"
    assert asyncio.get_running_loop()
"""


def test_anyio_tests_run_on_asyncio_without_a_fixture_of_the_source(
    pytester: pytest.Pytester,
) -> None:
    # Every source's conftest.py carried this fixture; the plugin has it now. Enabled
    # through pytest_plugins, as a source does, it is registered after anyio's own, which
    # is parametrised by installed backend and would give the test id a suffix.
    pytester.makeconftest(PLUGIN_CONFTEST)
    pytester.makepyfile(ANYIO_TESTS)
    result = pytester.runpytest("-v")
    result.assert_outcomes(passed=1)
    result.stdout.fnmatch_lines(["*::test_runs_on_asyncio PASSED*"])


def test_a_conftest_anyio_backend_overrides_the_plugin(pytester: pytest.Pytester) -> None:
    pytester.makeconftest(
        PLUGIN_CONFTEST
        + "\n\n@pytest.fixture(params=['asyncio'], ids=['own'])\n"
        + "def anyio_backend(request):\n"
        + "    return request.param\n"
    )
    pytester.makepyfile(ANYIO_TESTS)
    result = pytester.runpytest("-v")
    result.assert_outcomes(passed=1)
    result.stdout.fnmatch_lines(["*::test_runs_on_asyncio[[]own[]] PASSED*"])
