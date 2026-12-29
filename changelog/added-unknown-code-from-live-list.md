- `UnknownCode.from_live_list(param, value, list_name=..., read=..., sent=...)` words the refusal
  of a code checked against a list that the source read from upstream. It names the list as
  upstream serves it and the day it was read, says in the caller's words what the call sent, and
  names no packaged list. The refusal of a code checked against the packaged list keeps its
  words.
  (§5, https://github.com/xippios/sdk-core/issues/684,
  https://github.com/xippios/sdk-core/issues/743)
  - Hand-apply: `src/xippios/faostat/tasks.py` (sdk-faostat) — `_check_codes`, which refuses a code
    that a dataset's own list lacks with an `InvalidRequestError`, raises
    `UnknownCode.from_live_list` with the time that list was read, what the call sent as `sent=`
    and the closest codes as `closest=`, and its docstring and the module's no longer say that
    core's `UnknownCode` speaks of a packaged list — the source checks the code against a list that
    it reads from upstream and does not package.
    `src/xippios/comtrade/params.py` (sdk-comtrade) — `check_cmd_codes`, the same for a code that a
    classification file lacks, with its docstring — the same.
    `src/xippios/comtrade/tasks.py` (sdk-comtrade) — `_check_cmd_codes` hands `check_cmd_codes` the
    time that it read the file — `read=` takes it.
    `src/xippios/usda/gats/tasks.py` (sdk-usda-gats) — `_carried`, the same for a `product_type`
    that no record of the HS10 list carries, with the types that the list carries as `hint=` — the
    same.
    `tests/test_codes.py` (sdk-faostat) — the tests that pin the refusal take its new class and
    words — it names the list as upstream serves it with the day it was read.
    `tests/test_count.py` (sdk-faostat) — the same — the same.
    `tests/test_data.py` (sdk-faostat) — the same — the same.
    `tests/test_series.py` (sdk-faostat) — the same — the same.
    `tests/test_live.py` (sdk-faostat) — the same — the same.
    `tests/test_tasks.py` (sdk-comtrade) — the same — the same.
    `tests/test_get_suv.py` (sdk-comtrade) — the same — the same.
    `tests/test_lists.py` (sdk-usda-gats) — the same — the same.
    `README.md` (sdk-comtrade, sdk-faostat) — the class that it names for the refusal,
    `InvalidRequestError`, is `UnknownCode` — the refusal's class changes.
    `pyproject.toml` (sdk-comtrade, sdk-faostat, sdk-usda-gats) — `xippios-core~=0.5.6` and each of
    its extras likewise, rendered by `copier update --vcs-ref=:current: -d core_version=0.5.6` with
    `uv.lock` updated (§15, route (1)) — `from_live_list` stands from 0.5.6 on, which `~=0.5.0`
    admits but does not require.
