"""The packaged lists (ADR-0041), and the look-up on a miss of one of them (ADR-0074).

The check of an argument and the declaration's index have their tests in
``tests/test_packaged_codes.py``, and the names of an answer's codes theirs in
``tests/test_code_names.py``. Every list here, packaged or served by upstream, is shaped by hand
for the invented source ``example``, whose wrapper ``Served`` counts its requests.
"""

import importlib
import json
import sys
from collections.abc import Mapping, Sequence
from datetime import UTC, datetime, timedelta
from enum import StrEnum
from pathlib import Path
from typing import Any

import pytest
import respx
from pydantic import Field

from xippios.core._loop import sync
from xippios.core.client import Answer, AsyncClient, ClientConfig, RetryPolicy
from xippios.core.errors import (
    InvalidRequestError,
    UnknownCode,
    UpstreamError,
    ValidationError,
)
from xippios.core.models import Result, ResultMeta, UpstreamModel, utcnow
from xippios.core.reference import (
    PackagedCodes,
    PackagedList,
    _read_text,
    closest,
    load_json,
    matches,
    names_codes,
    nearest,
)

PKG = "refpkg_for_tests"


@pytest.fixture
def package(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> str:
    root = tmp_path / PKG
    (root / "reference").mkdir(parents=True)
    (root / "__init__.py").write_text("")
    (root / "reference" / "codes.json").write_text(
        json.dumps([{"code": "US", "name": "United States", "rank": 1}])
    )
    monkeypatch.syspath_prepend(str(tmp_path))
    monkeypatch.delitem(sys.modules, PKG, raising=False)  # this test's directory, not the last
    importlib.invalidate_caches()
    _read_text.cache_clear()
    return PKG


def test_load_json(package: str) -> None:
    assert load_json(package, "codes.json")[0]["code"] == "US"


def test_callers_get_fresh_objects(package: str) -> None:
    first = load_json(package, "codes.json")
    first[0]["code"] = "mutated"
    assert load_json(package, "codes.json")[0]["code"] == "US"


def test_missing_file(package: str) -> None:
    with pytest.raises(FileNotFoundError, match=r"nope\.json"):
        load_json(package, "nope.json")


class Commodity(UpstreamModel):
    commodity_code: str = Field(alias="commodityCode")
    commodity_name: str = Field(alias="commodityName")


COMMODITIES = {
    "param": "commodities",
    "endpoint": "commodities",
    "fetched": "2026-10-23",
    "records": [
        {"commodityCode": "0410000", "commodityName": "Wheat"},
        {"commodityCode": "0440000", "commodityName": "Corn"},
    ],
}
"""A source's layout, ``fetched`` a bare date as every refresh script wrote it so far."""


def test_a_packaged_list_answers_with_the_meta_of_adr_0022(package: str, tmp_path: Path) -> None:
    (tmp_path / PKG / "reference" / "commodities.json").write_text(json.dumps(COMMODITIES))
    packaged = PackagedList.load(package, "commodities")
    assert PackagedList.load(package, "commodities.json") == packaged
    assert packaged.fetched == datetime(2026, 10, 23, tzinfo=UTC)  # the start of that day
    meta = packaged.meta("example", request={"search": None})
    assert (meta.endpoint, meta.retrieved_at) == ("commodities", packaged.fetched)
    assert (meta.vintage, meta.published_at, meta.total, meta.request) == (None, None, None, {})
    rows = packaged.parse(Commodity, source="example")
    assert [row.commodity_name for row in rows] == ["Wheat", "Corn"]


def test_meta_takes_an_upstream_release_but_never_the_fetch_date() -> None:
    packaged = PackagedList.model_validate({**COMMODITIES, "fetched": "2026-10-27T11:15:00+02:00"})
    assert packaged.fetched == datetime(2026, 10, 27, 9, 15, tzinfo=UTC)
    released = datetime(2026, 10, 6, 8, 0)
    meta = packaged.meta(
        "example", vintage="202608", published_at=released, published_at_naive=True
    )
    assert (meta.vintage, meta.published_at, meta.published_at_naive) == ("202608", released, True)
    assert meta.retrieved_at == packaged.fetched


def test_a_one_field_value_list_round_trips_through_write_and_load(
    package: str, tmp_path: Path
) -> None:
    values = PackagedList(
        param="state_alpha",
        endpoint="get_param_values",
        fetched=datetime(2026, 10, 27, 9, 15, tzinfo=UTC),
        records=[{"state_alpha": "AK"}, {"state_alpha": "C\u00f4te"}],
    )
    path = tmp_path / PKG / "reference" / "state_alpha.json"
    values.write(path)
    text = path.read_text(encoding="utf-8")
    assert text.startswith(
        '{\n  "param": "state_alpha",\n  "endpoint": "get_param_values",\n'
        '  "fetched": "2026-10-27T09:15:00Z",\n  "records": [\n    {\n'
    )
    assert '"C\u00f4te"' in text
    assert text.endswith("]\n}\n")
    loaded = PackagedList.load(package, "state_alpha")
    assert loaded == values
    assert [record["state_alpha"] for record in loaded.records] == ["AK", "C\u00f4te"]


def test_a_note_is_written_when_set_and_fetched_to_the_second(package: str, tmp_path: Path) -> None:
    # Two lists derived from one endpoint's unit_desc, each in a file of its own.
    derived = PackagedList(
        param="unit_desc",
        endpoint="api_GET",
        fetched=datetime(2026, 10, 27, 9, 15, 30, 654321, tzinfo=UTC),
        note="derived from statisticcat_desc=CONDITION, agg_level_desc=NATIONAL",
        records=[{"unit_desc": "PCT EXCELLENT"}, {"unit_desc": "PCT FAIR"}],
    )
    derived.write(tmp_path / PKG / "reference" / "condition_categories.json")
    loaded = PackagedList.load(package, "condition_categories")
    assert loaded == derived.model_copy(
        update={"fetched": datetime(2026, 10, 27, 9, 15, 30, tzinfo=UTC)}
    )
    text = (tmp_path / PKG / "reference" / "condition_categories.json").read_text("utf-8")
    assert '"fetched": "2026-10-27T09:15:30Z",\n  "note": "derived from statisticcat' in text


def test_a_packaged_list_refuses_a_naive_time_an_unknown_key_and_unparsable_records() -> None:
    with pytest.raises(ValueError, match="fetched must carry a zone"):
        PackagedList.model_validate({**COMMODITIES, "fetched": "2026-10-23T09:15:00"})
    with pytest.raises(ValueError, match=r"origin\n  Extra inputs are not permitted"):
        PackagedList.model_validate({**COMMODITIES, "origin": "https://example.test/c.json"})
    broken = PackagedList.model_validate({**COMMODITIES, "records": [{"commodityCode": "1"}]})
    with pytest.raises(ValidationError, match=r"^example commodities: 1 validation"):
        broken.parse(Commodity, source="example")


def test_a_file_that_is_no_packaged_list_raises_the_taxonomys_error(
    package: str, tmp_path: Path
) -> None:
    (tmp_path / PKG / "reference" / "old.json").write_text(json.dumps({"param": "x"}))
    with pytest.raises(ValidationError) as info:
        PackagedList.load(package, "old")
    assert str(info.value) == (
        f"{PKG} reference/old.json: 3 validation error(s); first at endpoint (missing): "
        "Field required"
    )
    assert (info.value.raw, info.value.__cause__) == ({"param": "x"}, None)


@pytest.mark.parametrize(
    ("search", "fields", "expected"),
    [(None, ("0410000", "Wheat"), True), ("WHEAT", ("0410000", "Wheat"), True),
     ("0410", ("0410000", "Wheat"), True), ("28", (128, "Dom. Leaf Consumption"), True),
     ("corn", ("0410000", "Wheat"), False), ("None", ("US", None), False),
     ("tesus", ("Unit", "ed States", "US"), False)],
)  # fmt: skip
def test_matches_each_field_ignoring_case(
    search: str | None, fields: tuple[object, ...], expected: bool
) -> None:
    assert matches(search, *fields) is expected


CODES = {"US": "United States", "UK": "United Kingdom", "BR": "Brazil", "0410000": "Wheat"}


@pytest.mark.parametrize(
    ("value", "n", "expected"),
    [("us", 3, [("US", "United States")]), ("wheat", 3, [("0410000", "Wheat")]),
     ("united", 3, [("US", "United States"), ("UK", "United Kingdom")]),
     ("united", 1, [("US", "United States")]), ("ZZ", 3, [])],
)  # fmt: skip
def test_closest_by_code_then_by_name(value: str, n: int, expected: list[tuple[str, str]]) -> None:
    assert closest(value, CODES, n=n) == expected


VALUES = {"VA": "VA", "AK": "AK", "TX": "TX"}
"""Bare values, a source's ``state_alpha`` in shape: each value is its own name."""


def test_closest_needs_difflib_s_default_similarity_and_takes_no_cutoff() -> None:
    # One wrong letter of two is a ratio of 0.5, under difflib's 0.6: no code is named. The
    # keyword that lowered it had no caller (https://github.com/xippios/sdk-core/issues/475).
    assert closest("VS", VALUES) == []
    assert closest("VA ", {"VA": "Virginia"}) == [("VA", "Virginia")]
    with pytest.raises(TypeError, match="cutoff"):
        closest("VS", VALUES, cutoff=0.5)  # type: ignore[call-arg]


INTEGER_CODES = {902: "Soybean Oil", 1001: "Flaxseed", 104: "Wheat - White"}
"""Three commodities, keyed by their integer codes."""


def test_nearest_names_the_codes_nearest_by_number() -> None:
    # Two sources' strategy (https://github.com/xippios/sdk-core/issues/107).
    assert nearest(999, INTEGER_CODES, n=2) == [(1001, "Flaxseed"), (902, "Soybean Oil")]
    assert nearest(999, INTEGER_CODES) == [
        (1001, "Flaxseed"),
        (902, "Soybean Oil"),
        (104, "Wheat - White"),
    ]


def test_nearest_reads_codes_keyed_by_their_text_and_returns_them_so() -> None:
    # A source keys its customs districts by the id's text.
    districts = {
        "10": "NEW YORK, N.Y.",
        "2": "ST.ALBANS, VT.",
        "0": "Z UNKNOW CDIST CODES",
        "1": "PORTLAND,MAINE",
    }
    assert nearest(-1, districts) == [
        ("0", "Z UNKNOW CDIST CODES"),
        ("1", "PORTLAND,MAINE"),
        ("2", "ST.ALBANS, VT."),
    ]
    by_text = {str(code): name for code, name in INTEGER_CODES.items()}
    assert nearest(999, by_text, n=2) == [("1001", "Flaxseed"), ("902", "Soybean Oil")]


def test_nearest_takes_the_lower_of_two_codes_equally_near() -> None:
    assert nearest(5, {6: "six", 9: "nine", 4: "four"}, n=2) == [(4, "four"), (6, "six")]


def test_nearest_of_no_codes_is_none() -> None:
    assert nearest(5, {}) == []


def test_nearest_refuses_an_n_below_one_and_a_code_that_is_no_integer() -> None:
    with pytest.raises(ValueError, match=r"n must be > 0: 0"):
        nearest(999, INTEGER_CODES, n=0)
    with pytest.raises(ValueError, match=r"the code 'R04' of codes is not an integer"):
        nearest(4, {"R04": "South America"})


# The look-up on a miss: a code that the packaged list lacks is looked up in the list that
# upstream serves, read once through the source's wrapper and kept a day (ADR-0074, decisions 1
# to 3; https://github.com/xippios/sdk-core/issues/686).


class Region(UpstreamModel):
    region_code: str = Field(validation_alias="regionCode")
    region_name: str | None = Field(validation_alias="regionName")


R1 = {"regionCode": "R1", "regionName": "North"}
R2 = {"regionCode": "R2", "regionName": "South"}
R8 = {"regionCode": "R8", "regionName": "Lakes"}
R9 = {"regionCode": "R9", "regionName": "Highlands"}
"""The regions: the packaged list holds the first two, and upstream serves all four."""


def declared(param: str, code: str, name: str | None, *records: Any, **options: Any) -> Any:
    """A packaged list declared anew, for which no look-up kept a list yet."""
    packaged = PackagedList(
        param=param,
        endpoint=f"list{param.capitalize()}",
        fetched=datetime(2026, 10, 23, tzinfo=UTC),
        records=list(records),
    )
    return packaged.codes(code, name, source="example", **options)


def regions() -> PackagedCodes:
    codes: PackagedCodes = declared("regions", "regionCode", "regionName", R1, R2)
    return codes


class Served:
    """A wrapper of a list as upstream serves it: a call is one request, which it counts.

    ``age`` is how long before the call the answer was retrieved, as the response cache of the
    wrapper's client may hold one.
    """

    def __init__(self, *records: Mapping[str, Any], age: timedelta = timedelta(0)) -> None:
        self.records = records or (R1, R2, R8, R9)
        self.age = age
        self.requests = 0

    async def __call__(self) -> Answer[Sequence[Mapping[str, Any]]]:
        self.requests += 1
        return Answer(self.records, utcnow() - self.age)


class Member(StrEnum):
    NORTH = "R1"
    HIGHLANDS = "R9"


@pytest.mark.anyio
async def test_a_look_up_of_listed_codes_sends_nothing_and_returns_the_value_given() -> None:
    codes, served = regions(), Served()
    given = ["R1", "R2"]
    assert await codes.look_up("region_code", given, served) is given
    assert await codes.look_up("region_code", "R2", served) == "R2"
    assert await codes.look_up("region_code", Member.NORTH, served) is Member.NORTH
    assert served.requests == 0


@pytest.mark.anyio
async def test_a_miss_sends_one_request_and_a_second_miss_none(
    respx_mock: respx.MockRouter,
) -> None:
    # Through a client and a wrapper as a source writes them, so the requests are counted where
    # they leave. The client has no cache: the declaration keeps the list.
    client = AsyncClient(
        ClientConfig(source="example", version="0.1.0", base_url="https://api.example.test")
    )
    route = respx_mock.get("https://api.example.test/v1/regions").respond(json=[R1, R2, R8, R9])

    async def get_regions() -> Answer[list[Region]]:
        return await client.get_answer("/v1/regions", parse=list[Region], endpoint="listRegions")

    codes = regions()
    given = ["R9", "R1", "R8"]
    assert await codes.look_up("region_code", given, get_regions) is given
    assert route.call_count == 1, "one request for the list, however many codes are new"
    assert await codes.look_up("region_code", "R9", get_regions) == "R9"
    assert await codes.look_up("region_code", Member.HIGHLANDS, get_regions) is Member.HIGHLANDS
    with pytest.raises(UnknownCode):
        await codes.look_up("region_code", "R7", get_regions)
    assert route.call_count == 1, "none again while the list is kept"
    await client.aclose()


@pytest.mark.anyio
async def test_a_code_that_upstreams_list_lacks_too_is_refused_naming_that_list() -> None:
    codes, served = regions(), Served()
    today = f"{utcnow():%Y-%m-%d}"
    listed = f"in the regions list as upstream serves it (read {today})."
    reason = "Example answers an unknown code with an empty list."
    with pytest.raises(UnknownCode) as info:
        await codes.look_up("region_code", "Highland", served, reason=reason)
    assert str(info.value) == (
        f"'Highland' is not a region_code {listed} The list was read and nothing else was sent. "
        f"Did you mean R9 (Highlands)? {reason}"
    ), "the closest code is one that the packaged list lacks"
    error = info.value
    assert (error.param, error.value, error.list_name) == ("region_code", "Highland", "regions")
    assert (error.closest, error.source) == ((("R9", "Highlands"),), "example")
    # The kept list refuses a second code without a request, so nothing was sent.
    with pytest.raises(UnknownCode) as kept:
        await codes.look_up(
            "region_code", ["R9", "?"], served, otherwise="list_regions lists them."
        )
    assert str(kept.value) == (
        f"'?' is not a region_code {listed} Nothing was sent. list_regions lists them."
    )
    assert kept.value.fetched == error.fetched, "the day of the read that brought the list"
    assert served.requests == 1


@pytest.mark.anyio
async def test_a_look_up_asks_the_sources_strategy_for_the_codes_of_upstreams_list() -> None:
    asked: list[tuple[object, dict[Any, str]]] = []

    def by_digits(value: Any, names: Mapping[Any, str]) -> list[tuple[Any, str]]:
        asked.append((value, dict(names)))
        return [("R9", names["R9"])]

    with pytest.raises(UnknownCode, match=r"Did you mean R9 \(Highlands\)\?$"):
        await regions().look_up(
            "region_code", "99", Served(), closest=by_digits, otherwise="never shown"
        )
    assert asked == [("99", {"R1": "North", "R2": "South", "R8": "Lakes", "R9": "Highlands"})]


@pytest.mark.anyio
async def test_a_list_is_kept_a_day_from_the_time_it_was_retrieved() -> None:
    codes, served = regions(), Served(age=timedelta(hours=23, minutes=59))
    for _ in range(2):
        assert await codes.look_up("region_code", "R9", served) == "R9"
    assert served.requests == 1
    # An answer that the client's cache held for a day already serves its own call and is no
    # list kept for the next.
    old, a_day_ago = regions(), Served(age=timedelta(days=1))
    for sent in (1, 2):
        assert await old.look_up("region_code", "R9", a_day_ago) == "R9"
        assert a_day_ago.requests == sent


@pytest.mark.anyio
async def test_two_declarations_keep_a_list_each() -> None:
    served = Served()
    for codes in (regions(), regions()):
        assert await codes.look_up("region_code", "R9", served) == "R9"
    assert served.requests == 2


@pytest.mark.anyio
async def test_an_error_of_the_look_up_s_own_request_is_raised_as_it_is(
    respx_mock: respx.MockRouter,
) -> None:
    client = AsyncClient(
        ClientConfig(
            source="example",
            version="0.1.0",
            base_url="https://api.example.test",
            retry=RetryPolicy(max_attempts=1),
        )
    )
    route = respx_mock.get("https://api.example.test/v1/regions")
    route.side_effect = [respx.MockResponse(503), respx.MockResponse(200, json=[R1, R9])]

    async def get_regions() -> Answer[list[Region]]:
        return await client.get_answer("/v1/regions", parse=list[Region], endpoint="listRegions")

    codes = regions()
    with pytest.raises(UpstreamError) as info:
        await codes.look_up("region_code", "R9", get_regions)
    assert (info.value.status, info.value.__cause__) == (503, None)
    assert str(info.value).startswith("503 from GET /v1/regions")
    assert await codes.look_up("region_code", "R9", get_regions) == "R9", "nothing was kept"
    assert route.call_count == 2
    await client.aclose()


HINTS = {"all": "Omit region_code for every region."}


@pytest.mark.parametrize(
    ("value", "refused"),
    [
        pytest.param("all", UnknownCode, id="the hint table"),
        pytest.param(9, InvalidRequestError, id="the other type"),
        pytest.param([], InvalidRequestError, id="an empty list"),
        pytest.param([["R9"]], InvalidRequestError, id="a list inside a list"),
    ],
)
@pytest.mark.anyio
async def test_a_value_that_is_no_code_starts_no_look_up_and_is_refused_as_check_refuses_it(
    value: Any, refused: type[InvalidRequestError]
) -> None:
    codes, served = regions(), Served()
    words: dict[str, Any] = {
        "hints": HINTS,
        "otherwise": "list_regions lists them.",
        "reason": "It is refused.",
    }
    with pytest.raises(refused) as checked:
        codes.check("region_code", value, **words)
    with pytest.raises(refused) as info:
        await codes.look_up("region_code", value, served, **words)
    assert (type(info.value), str(info.value)) == (type(checked.value), str(checked.value))
    assert "Nothing was sent." in str(info.value)
    assert served.requests == 0


@pytest.mark.anyio
async def test_a_value_that_is_no_code_is_refused_before_a_newer_code_beside_it_is_looked_up() -> (
    None
):
    served = Served()
    with pytest.raises(UnknownCode, match=r"^'all' .*Nothing was sent\. Omit region_code"):
        await regions().look_up("region_code", ["R9", "all"], served, hints=HINTS)
    assert served.requests == 0


@pytest.mark.anyio
async def test_check_answers_from_the_packaged_list_alone_after_a_look_up_too() -> None:
    codes = regions()
    with pytest.raises(UnknownCode) as before:
        codes.check("region_code", "R9")
    assert await codes.look_up("region_code", "R9", Served()) == "R9"
    with pytest.raises(UnknownCode) as after:
        codes.check("region_code", "R9")
    assert str(after.value) == str(before.value)
    assert str(after.value) == (
        "'R9' is not a region_code in the packaged regions list (fetched 2026-10-23). Nothing was "
        "sent. If upstream added it since, the packaged list is out of date."
    )
    assert codes.check("region_code", "R1") == "R1"


@pytest.mark.anyio
async def test_a_look_up_compares_as_check_does_for_folded_and_for_integer_codes() -> None:
    states = declared("states", "state", None, {"state": "VA"}, fold_case=True)
    served = Served({"state": "VA"}, {"state": "WY"})
    assert await states.look_up("state", "wy", served) == "wy", "the caller's spelling"
    with pytest.raises(UnknownCode, match=r"Did you mean WY\?"):
        await states.look_up("state", "wyo", served)
    crops = declared("crops", "id", "name", {"id": 104, "name": "Wheat"})
    more = Served({"id": 104, "name": "Wheat"}, {"id": 1705, "name": "Teff"})
    assert await crops.look_up("crop_id", 1705, more) == 1705
    with pytest.raises(UnknownCode, match=r"Did you mean 1705 \(Teff\), 104 \(Wheat\)\?"):
        await crops.look_up("crop_id", 1700, more)
    assert (served.requests, more.requests) == (1, 1)


@pytest.mark.anyio
async def test_a_code_is_refused_where_upstream_serves_an_empty_list() -> None:
    async def nothing() -> Answer[list[Region]]:
        return Answer([], utcnow())

    crops = declared("crops", "id", "name", {"id": 104, "name": "Wheat"})
    for codes, code in ((regions(), "R9"), (crops, 1705)):
        with pytest.raises(UnknownCode, match=r"else was sent\. They are listed\.$") as info:
            await codes.look_up("code", code, nothing, otherwise="They are listed.")
        assert info.value.closest == ()


@pytest.mark.parametrize(
    ("records", "message"),
    [
        (
            [{"regionCode": "SECRET"}],
            "example listRegions: regions: record 0 has no field 'regionName'",
        ),
        (
            [{"regionCode": 9, "regionName": "SECRET"}],
            "example listRegions: regions: upstream serves integer codes, and the packaged list "
            "holds text codes",
        ),
    ],
)
@pytest.mark.anyio
async def test_a_served_list_that_does_not_fit_the_declaration_is_no_list_that_core_reads(
    records: list[dict[str, Any]], message: str
) -> None:
    codes, served = regions(), Served(*records)
    with pytest.raises(ValidationError) as info:
        await codes.look_up("region_code", "R9", served)
    assert str(info.value) == message, "the operation and the field, never a record"
    assert (info.value.raw, info.value.source) == (records, "example")
    served.records = (R1, R9)
    assert await codes.look_up("region_code", "R9", served) == "R9", "nothing was kept"


# What the call sent before a refusal: a task that looks up codes in two lists reads each once,
# and none of its refusals says that nothing was sent once a list was read (ADR-0074, decision
# 2). The call is that of the task that names_codes decorates.


REGIONS = regions()
CROPS: PackagedCodes = declared("crops", "id", "name", {"id": 104, "name": "Wheat"})
served_regions, served_crops = Served(), Served({"id": 104, "name": "Wheat"})


@names_codes(region_code=REGIONS, crop_id=CROPS)
async def get_yields_async(
    region_code: str, crop_id: Any, partner_code: Any = "R1"
) -> Result[list[int]]:
    """Get the yields of a crop in a region, its three codes looked up before the request."""
    await REGIONS.look_up("region_code", region_code, served_regions)
    await CROPS.look_up("crop_id", crop_id, served_crops, hints={"all": "Omit crop_id."})
    await REGIONS.look_up("partner_code", partner_code, served_regions)
    return Result(data=[], meta=ResultMeta(source="example", endpoint="yields"))


NOTHING = "Nothing was sent."
ONE = "Upstream's regions list was read and nothing else was sent."


@pytest.mark.parametrize(
    ("arguments", "sent"),
    [
        pytest.param(("R7", 104), "The list was read and nothing else was sent.", id="its own"),
        pytest.param(("R1", 9), "The list was read and nothing else was sent.", id="the second"),
        pytest.param(
            ("R9", 9),
            "Upstream's regions and crops lists were read and nothing else was sent.",
            id="both",
        ),
        pytest.param(("R9", "all"), ONE, id="a hint after a read"),
        pytest.param(("R9", "104"), ONE, id="the other type after a read"),
        pytest.param(("R9", []), ONE, id="an empty list after a read"),
        pytest.param(("R9", 104, 9), ONE, id="the other type for the list that was read"),
        pytest.param(
            ("R9", 104, "R7"),
            "The list was read and nothing else was sent.",
            id="the list that the call read before",
        ),
        pytest.param(("R1", "all"), NOTHING, id="a hint"),
        pytest.param(("R1", "104"), NOTHING, id="the other type"),
    ],
)
@pytest.mark.anyio
async def test_a_refusal_says_which_lists_the_call_read(
    arguments: tuple[Any, ...], sent: str
) -> None:
    with pytest.raises(InvalidRequestError) as info:
        await get_yields_async(*arguments)
    message = str(info.value)
    assert sent in message
    assert message.count(" sent.") == 1, "said once"


@names_codes(region_code=REGIONS, crop_id=CROPS)
async def get_areas_async(region_code: str, crop_id: Any) -> Result[list[int]]:
    """Get the areas of a crop in a region, its crop checked against the packaged list alone."""
    await REGIONS.look_up("region_code", region_code, served_regions)
    CROPS.check("crop_id", crop_id, hints={"all": "Omit crop_id."})
    return Result(data=[], meta=ResultMeta(source="example", endpoint="areas"))


@pytest.mark.parametrize("crop_id", [9, "all", "104", []])
@pytest.mark.parametrize(("region_code", "sent"), [("R1", NOTHING), ("R9", ONE)])
@pytest.mark.anyio
async def test_a_check_after_a_look_up_of_the_call_says_that_its_list_was_read(
    region_code: str, sent: str, crop_id: Any
) -> None:
    with pytest.raises(InvalidRequestError) as info:
        CROPS.check("crop_id", crop_id, hints={"all": "Omit crop_id."})
    alone = str(info.value)
    with pytest.raises(InvalidRequestError) as info:
        await get_areas_async(region_code, crop_id)
    assert str(info.value) == alone.replace(NOTHING, sent), "every other word as before"
    assert sent in str(info.value)


served_two_days_ago = Served(age=timedelta(days=2))


@names_codes(region_code=REGIONS, crop_id=CROPS)
async def get_flows_async(region_code: str, partner_code: str, crop_id: Any) -> Result[list[int]]:
    """Get the flows of a crop between two regions, whose list the client's cache holds long."""
    await REGIONS.look_up("region_code", region_code, served_two_days_ago)
    await REGIONS.look_up("partner_code", partner_code, served_two_days_ago)
    CROPS.check("crop_id", crop_id)
    return Result(data=[], meta=ResultMeta(source="example", endpoint="flows"))


@pytest.mark.parametrize(
    ("arguments", "sent"),
    [
        pytest.param(
            ("R9", "R7", 104), "The list was read and nothing else was sent.", id="its own"
        ),
        pytest.param(("R9", "R8", 9), ONE, id="another list's refusal"),
    ],
)
@pytest.mark.anyio
async def test_a_list_that_the_call_read_twice_is_named_once(
    arguments: tuple[Any, ...], sent: str
) -> None:
    before = served_two_days_ago.requests
    with pytest.raises(UnknownCode) as info:
        await get_flows_async(*arguments)
    assert served_two_days_ago.requests == before + 2, "too old to be kept for the second code"
    assert f"). {sent}" in str(info.value)


@names_codes(region_code=REGIONS)
async def get_joined_async(
    region_code: list[Any], crop_id: Any, task: Any = get_yields_async, first: Any = "R1"
) -> Result[list[int]]:
    """Join the answers of ``task`` per region, after the look-up of its own code ``first``."""
    await REGIONS.look_up("first", first, served_regions)
    for code in region_code:
        await task(code, crop_id)
    return Result(data=[], meta=ResultMeta(source="example", endpoint="joined"))


@pytest.mark.parametrize(
    ("arguments", "sent"),
    [
        pytest.param((["R9", "R7"], 104), "The list was read.", id="its own"),
        pytest.param(
            (["R9"], 9), "Upstream's regions and crops lists were read.", id="another list"
        ),
        pytest.param((["R9", 5], 104), "Upstream's regions list was read.", id="the other type"),
        pytest.param((["R1", 5], 104), "This call read no list.", id="no list read"),
        pytest.param((["R1"], "all"), "This call read no list.", id="a hint, no list read"),
        pytest.param(([[]], 104), "This call read no list.", id="an empty list, no list read"),
        pytest.param(
            (["R9"], 9, get_areas_async), "Upstream's regions list was read.", id="a check"
        ),
    ],
)
@pytest.mark.anyio
async def test_a_refusal_claims_nothing_of_what_an_awaited_task_sent(
    arguments: tuple[Any, ...], sent: str
) -> None:
    # The data requests of the regions before the refused one left, and core sees none of them.
    with pytest.raises(InvalidRequestError) as info:
        await get_joined_async(*arguments)
    message = str(info.value)
    assert f"). {sent}" in message
    assert "sent" not in message


@pytest.mark.parametrize("region_code", [["R7"], ["R1", "R7"]])
@pytest.mark.anyio
async def test_a_refusal_by_a_kept_list_in_an_awaited_task_says_that_this_call_read_none(
    region_code: list[str],
) -> None:
    await get_yields_async("R9", 104)  # an earlier call, whose list is kept
    with pytest.raises(UnknownCode) as info:
        await get_joined_async(region_code, 104)
    assert str(info.value) == (
        "'R7' is not a region_code in the regions list as upstream serves it (read "
        f"{utcnow():%Y-%m-%d}). The list was kept from an earlier call, and this call read no list."
    )


@pytest.mark.anyio
async def test_a_task_that_looks_its_codes_up_before_it_awaits_another_says_what_was_sent() -> None:
    with pytest.raises(UnknownCode, match=r"\)\. The list was read and nothing else was sent\.$"):
        await get_joined_async(["R1"], 104, first="R7")


@pytest.mark.anyio
async def test_a_check_of_an_awaited_task_answers_as_before_where_no_look_up_read_a_list() -> None:
    with pytest.raises(UnknownCode) as alone:
        CROPS.check("crop_id", 9)
    with pytest.raises(UnknownCode) as info:
        await get_joined_async(["R1"], 9, get_areas_async)
    assert str(info.value) == str(alone.value)


async def get_stacked_async(region_code: str, crop_id: Any) -> Result[list[int]]:
    """Get an answer whose two codes are each named by a decorator of its own."""
    await REGIONS.look_up("region_code", region_code, served_regions)
    await CROPS.look_up("crop_id", crop_id, served_crops)
    return Result(data=[], meta=ResultMeta(source="example", endpoint="stacked"))


by_region, by_crop = names_codes(region_code=REGIONS), names_codes(crop_id=CROPS)


@pytest.mark.parametrize(
    "task",
    [
        pytest.param(sync(by_region(by_crop(get_stacked_async))), id="the facade last"),
        pytest.param(by_region(sync(by_crop(get_stacked_async))), id="the facade between"),
        pytest.param(by_region(by_crop(sync(get_stacked_async))), id="the facade first"),
    ],
)
def test_two_decorators_of_a_task_are_one_task_of_its_call(task: Any) -> None:
    with pytest.raises(InvalidRequestError) as info:
        task("R9", "104")
    assert f"). {ONE} " in str(info.value)


@pytest.mark.anyio
async def test_a_list_kept_from_an_earlier_call_was_not_read_by_this_one() -> None:
    assert (await get_yields_async("R9", 104)).data == []
    with pytest.raises(UnknownCode, match=r"as upstream serves it .* Nothing was sent"):
        await get_yields_async("R7", 104)
    with pytest.raises(
        InvalidRequestError, match=r"'104' is not an integer code.* Nothing was sent"
    ):
        await get_yields_async("R9", "104")
