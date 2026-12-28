"""`ParsedKeep`, core's keep of parsed values beside the response cache (ADR-0075).

The bodies that a route serves here are shaped by hand for the invented source `example`, and no
upstream sent them. Each wrapper has the shape of a source's own: it reads a JSON list, or a
downloaded file whose release and name are known before its request.
"""

import inspect
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, assert_type

import pytest
import respx
from pydantic import Field

import xippios.core
from xippios.core import UpstreamModel
from xippios.core.client import (
    Answer,
    AsyncClient,
    ClientConfig,
    MemoryCache,
    ParsedKeep,
    decode_csv,
)
from xippios.core.errors import ValidationError

BASE = "https://api.example.test"


class Region(UpstreamModel):
    region_code: str = Field(validation_alias="regionCode")


class Clock:
    def __init__(self, now: float = 1000.0) -> None:
        self.now = now

    def __call__(self) -> float:
        return self.now


def answer[T](value: T, retrieved: float) -> Answer[T]:
    return Answer(value, datetime.fromtimestamp(retrieved, UTC))


@pytest.fixture
def client() -> AsyncClient:
    return AsyncClient(ClientConfig(source="example", version="1", base_url=BASE))


# -- a wrapper that keeps what it parsed (https://github.com/xippios/sdk-core/issues/685) ---


class Regions:
    """A source's wrapper of ``/v1/regions``, its keep and the count of its parses."""

    def __init__(self, client: AsyncClient, lifetime: float = 60.0) -> None:
        self.client = client
        self.keep = ParsedKeep[list[str]](lifetime=lifetime, maxsize=1)
        self.parses = 0

    def parse(self, payload: list[dict[str, str]]) -> list[str]:
        self.parses += 1
        return [row["regionCode"] for row in payload]

    async def __call__(self) -> Answer[list[str]]:
        kept = self.keep.get("regions")
        if kept is not None:
            return kept
        read = await self.client.get_answer("/v1/regions")
        parsed = Answer(self.parse(read.payload), read.retrieved_at)
        self.keep.set("regions", parsed)
        return parsed


@pytest.mark.anyio
async def test_a_wrapper_called_twice_sends_one_request_and_parses_once(
    respx_mock: respx.MockRouter, client: AsyncClient
) -> None:
    route = respx_mock.get(f"{BASE}/v1/regions").respond(200, json=[{"regionCode": "AF"}])
    get_regions = Regions(client)
    first = await get_regions()
    second = await get_regions()
    assert (route.call_count, get_regions.parses) == (1, 1)
    assert first.payload == ["AF"]
    assert second.payload is first.payload, "a hit hands out the kept value itself"
    assert second.retrieved_at == first.retrieved_at, "a hit and its miss carry one time"


@pytest.mark.anyio
async def test_a_value_past_its_lifetime_is_read_again(
    respx_mock: respx.MockRouter, client: AsyncClient
) -> None:
    route = respx_mock.get(f"{BASE}/v1/regions").respond(200, json=[{"regionCode": "AF"}])
    get_regions = Regions(client)
    first = await get_regions()
    clock = Clock(first.retrieved_at.timestamp() + 59)
    get_regions.keep._clock = clock
    assert (await get_regions()).payload is first.payload
    clock.now += 2
    again = await get_regions()
    assert (route.call_count, get_regions.parses) == (2, 2)
    assert again.payload is not first.payload


@pytest.mark.anyio
async def test_a_file_is_downloaded_and_parsed_once(
    respx_mock: respx.MockRouter, client: AsyncClient, tmp_path: Path
) -> None:
    # A download never touches the response cache, so the keep alone answers its second read.
    route = respx_mock.get(url__startswith=f"{BASE}/releases/").respond(
        200, content=b"region,value\nAF,1\n"
    )
    tables = ParsedKeep[list[dict[str, str]]](lifetime=60.0, maxsize=2)

    async def read_table(release_id: int, name: str) -> Answer[list[dict[str, str]]]:
        kept = tables.get((release_id, name))
        if kept is not None:
            return kept
        got = await client.download(f"/releases/{release_id}/{name}", tmp_path / name)
        read = Answer(list(decode_csv(got.path)), got.retrieved_at)
        tables.set((release_id, name), read)
        return read

    first = await read_table(7, "table.csv")
    assert first.payload == [{"region": "AF", "value": "1"}]
    assert (await read_table(7, "table.csv")).payload is first.payload
    assert route.call_count == 1
    assert (await read_table(8, "table.csv")).payload is not first.payload, "another release"
    assert route.call_count == 2


@pytest.mark.anyio
async def test_a_value_that_fails_its_parse_is_not_kept(
    respx_mock: respx.MockRouter, client: AsyncClient
) -> None:
    route = respx_mock.get(f"{BASE}/v1/regions").respond(200, json=[{"code": "AF"}])
    keep = ParsedKeep[list[Region]](lifetime=60.0, maxsize=1)

    async def get_regions() -> Answer[list[Region]]:
        kept = keep.get("regions")
        if kept is None:
            kept = await client.get_answer("/v1/regions", parse=list[Region], endpoint="regions")
            keep.set("regions", kept)
        return kept

    for _ in range(2):
        with pytest.raises(ValidationError):
            await get_regions()
    assert route.call_count == 2, "the second call reads again"
    assert keep.get("regions") is None


@pytest.mark.anyio
async def test_an_answer_read_without_the_keep_is_parsed_again_on_a_hit(
    respx_mock: respx.MockRouter,
) -> None:
    # The response cache holds the body and stays as ADR-0037, decision 5, has it.
    route = respx_mock.get(f"{BASE}/v1/regions").respond(200, json=[{"regionCode": "AF"}])
    config = ClientConfig(source="example", version="1", base_url=BASE, cache=MemoryCache())
    client = AsyncClient(config)
    ParsedKeep[list[Region]](lifetime=60.0, maxsize=1)  # built, and no part of the client's read
    miss = await client.get_answer("/v1/regions", parse=list[Region], endpoint="regions")
    hit = await client.get_answer("/v1/regions", parse=list[Region], endpoint="regions")
    assert route.call_count == 1
    assert hit == miss
    assert hit.payload is not miss.payload
    assert hit.payload[0] is not miss.payload[0]


@pytest.mark.anyio
@pytest.mark.parametrize(
    ("cached", "lifetime", "after", "parses"),
    [
        (3600.0, 60.0, 60, 5),
        (3600.0, 3600.0, 60, 1),
        (3600.0, 7200.0, 60, 1),
        (None, 60.0, 60, 5),
        (None, 86400.0, 86400, 5),
    ],
)
async def test_a_keep_beside_the_cache_parses_once_where_it_lives_no_shorter(
    respx_mock: respx.MockRouter, cached: float | None, lifetime: float, after: int, parses: int
) -> None:
    # A hit of the cache carries the time of the first read, so past a shorter lifetime the
    # keep holds nothing until the cache's entry expires, and an entry kept for the life of the
    # process, `None`, outlives every keep (ADR-0075, decision 3).
    route = respx_mock.get(f"{BASE}/v1/regions").respond(200, json=[{"regionCode": "AF"}])
    clock = Clock()
    cache = MemoryCache(lifetimes={"/v1/regions": cached}, clock=clock)
    config = ClientConfig(source="example", version="1", base_url=BASE, cache=cache)
    get_regions = Regions(AsyncClient(config), lifetime)
    get_regions.keep._clock = clock
    first = await get_regions()
    for seconds in (30, after + 1, after + 2, after + 3, after + 4):
        clock.now = first.retrieved_at.timestamp() + seconds
        assert await get_regions() == first
    assert (route.call_count, get_regions.parses) == (1, parses)


# -- the two bounds, which the source states (https://github.com/xippios/sdk-core/issues/744) --


@pytest.mark.parametrize("bounds", [{}, {"lifetime": 60.0}, {"maxsize": 1}], ids=str)
def test_a_keep_is_not_made_without_both_bounds(bounds: dict[str, Any]) -> None:
    with pytest.raises(TypeError, match=r"lifetime|maxsize"):
        ParsedKeep(**bounds)


def test_the_two_bounds_are_the_only_arguments_and_have_no_default() -> None:
    parameters = inspect.signature(ParsedKeep).parameters
    assert list(parameters) == ["lifetime", "maxsize"]
    for parameter in parameters.values():
        assert parameter.kind is inspect.Parameter.KEYWORD_ONLY
        assert parameter.default is inspect.Parameter.empty
    keep = ParsedKeep[str](lifetime=60.0, maxsize=2)
    assert (keep.lifetime, keep.maxsize) == (60.0, 2)


@pytest.mark.parametrize(
    ("bounds", "message"),
    [
        ({"lifetime": 0.0, "maxsize": 1}, "^lifetime is a number of seconds above 0, not 0.0$"),
        ({"lifetime": -1.0, "maxsize": 1}, "^lifetime is a number of seconds above 0"),
        ({"lifetime": float("nan"), "maxsize": 1}, "^lifetime is a number of seconds above 0"),
        ({"lifetime": float("inf"), "maxsize": 1}, "^lifetime is a number of seconds above 0"),
        ({"lifetime": 60.0, "maxsize": 0}, "^maxsize must be at least 1$"),
    ],
    ids=["zero", "negative", "nan", "infinite", "no-values"],
)
def test_a_bound_that_keeps_nothing_or_for_ever_is_refused(
    bounds: dict[str, Any], message: str
) -> None:
    with pytest.raises(ValueError, match=message):
        ParsedKeep(**bounds)


def test_a_lifetime_counts_from_the_answer_s_retrieved_at() -> None:
    clock = Clock()
    keep = ParsedKeep[str](lifetime=60.0, maxsize=2)
    keep._clock = clock
    keep.set("k", answer("read 50 seconds ago", clock.now - 50))
    clock.now += 10
    assert keep.get("k") is not None, "a lifetime includes its last second"
    clock.now += 1
    assert keep.get("k") is None


def test_an_expired_value_is_dropped_at_the_next_call_whatever_its_key() -> None:
    clock = Clock()
    keep = ParsedKeep[str](lifetime=60.0, maxsize=3)
    keep._clock = clock
    keep.set("old", answer("a", clock.now))
    clock.now += 61
    assert keep.get("another") is None
    assert list(keep._answers) == []
    keep.set("older", answer("b", clock.now))
    clock.now += 61
    keep.set("new", answer("c", clock.now))
    assert list(keep._answers) == ["new"]


def test_the_value_kept_first_leaves_first_beyond_the_count() -> None:
    clock = Clock()
    keep = ParsedKeep[str](lifetime=60.0, maxsize=2)
    keep._clock = clock
    keep.set("a", answer("a", clock.now))
    keep.set("b", answer("b", clock.now))
    assert keep.get("a") is not None, "a hit does not change the order"
    keep.set("c", answer("c", clock.now))
    assert list(keep._answers) == ["b", "c"]
    keep.set("b", answer("b again", clock.now))  # kept anew, so c is the one kept first
    keep.set("d", answer("d", clock.now))
    assert list(keep._answers) == ["b", "d"]


def test_a_value_already_past_its_lifetime_is_not_kept_and_displaces_none() -> None:
    clock = Clock()
    keep = ParsedKeep[str](lifetime=60.0, maxsize=1)
    keep._clock = clock
    keep.set("k", answer("k", clock.now))
    keep.set("stale", answer("stale", clock.now - 61))
    assert list(keep._answers) == ["k"]


# -- what a hit hands out, and the class itself --------------------------------------------


def test_a_hit_hands_out_the_kept_answer_so_a_change_of_it_is_kept_too() -> None:
    clock = Clock()
    keep = ParsedKeep[list[str]](lifetime=60.0, maxsize=1)
    keep._clock = clock
    kept = answer(["AF"], clock.now)
    keep.set("k", kept)
    hit = keep.get("k")
    assert_type(hit, Answer[list[str]] | None)
    assert hit is kept
    hit.payload.append("EU")  # what a caller who does not copy it first does to the next one
    again = keep.get("k")
    assert again is not None
    assert again.payload == ["AF", "EU"]


def test_clear_drops_every_value() -> None:
    clock = Clock()
    keep = ParsedKeep[str](lifetime=60.0, maxsize=2)
    keep._clock = clock
    keep.set("a", answer("a", clock.now))
    keep.set("b", answer("b", clock.now))
    keep.clear()
    assert (keep.get("a"), keep.get("b")) == (None, None)


def test_the_keep_is_one_class_by_both_paths_with_three_methods_and_its_two_bounds() -> None:
    assert xippios.core.ParsedKeep is ParsedKeep
    keep = ParsedKeep[str](lifetime=60.0, maxsize=1)
    public = [name for name in dir(keep) if not name.startswith("_")]
    assert public == ["clear", "get", "lifetime", "maxsize", "set"]
