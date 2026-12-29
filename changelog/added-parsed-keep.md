- `ParsedKeep(lifetime=..., maxsize=...)` keeps a value parsed from upstream's answer or file
  between calls, under a key that the source names, so that a second call sends no request and
  parses nothing. It stands beside the response cache, which holds bodies alone and stays as it was:
  the source states both bounds, a hit hands out the kept value itself, and the testing plugin
  clears every keep around each test not marked `live`. §6 has a source keep a parsed value there in
  place of a holder of its own, which a source takes in a release of its own.
  (ADR-0075, ADR-0035, §6, §10, https://github.com/xippios/sdk-core/issues/685,
  https://github.com/xippios/sdk-core/issues/744)
  - Hand-apply: `src/xippios/usda/gats/api/get_commodities.py` (sdk-usda-gats) — the slot `_parsed`
    leaves with `_Parsed` and the cache key that finds its entry, and the wrapper asks a
    `ParsedKeep` before its request and keeps there the `Answer` that it returns, with
    `lifetime=COMMODITIES_TTL`, no shorter than the response cache gives the path, and `maxsize=1`,
    while its docstrings say so — §6 has a source keep a parsed value in a `ParsedKeep` and in no
    holder of its own.
    `tests/test_lists.py` (sdk-usda-gats) — of the three tests of the slot, the two that call
    `cache.clear()` for a new answer clear the keep too, and
    `test_an_answer_the_cache_does_not_keep_is_parsed_every_time` holds one request and one parse
    for its two calls — a hit of the keep sends nothing, whatever the cache holds.
    `pyproject.toml` (sdk-usda-gats) — `xippios-core~=0.5.6` and each of its extras likewise,
    rendered by `copier update --vcs-ref=:current: -d core_version=0.5.6` with `uv.lock` updated
    (§15, route (1)) — `ParsedKeep` stands from 0.5.6 on, which `~=0.5.0` admits but does not
    require.
