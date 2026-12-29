- `PackagedCodes.look_up(param, value, fetch)`, awaited in place of `check`, admits a code that
  upstream added after the source packaged its list: it reads the list through the source's
  wrapper once, keeps it a day with the declaration, and refuses a code that this list lacks too,
  saying what the call sent. A task that `names_codes` decorates then names the code in
  `meta.names`, in its request and in its records, and no note says that it has no name. `check`
  answers as before where no look-up of the call read a list, and the testing plugin forgets each
  kept list around every offline test. (ADR-0074, §4, §5,
  https://github.com/xippios/sdk-core/issues/686)
  - Hand-apply: `src/xippios/<source>/tasks.py` (sdk-comtrade, sdk-eurostat, sdk-usda-esmis,
    sdk-usda-esr, sdk-usda-gats, sdk-usda-nass, sdk-usda-psd) — each task that reads from upstream
    and checks a code against a packaged list that upstream serves awaits
    `look_up(param, value, fetch)` of the list's declaration in place of `check`, `fetch` the
    list's own wrapper, after its synchronous checks, one look-up after the other and before its
    own requests, carries `names_codes`, and counts one more request for each list in its
    description — a code that upstream added later is looked up (§5), while a list task that answers
    from its packaged list, and a list that no wrapper reads, such as sdk-comtrade's three from the
    spec, keep `check`.
    `src/xippios/<source>/params.py` (sdk-comtrade, sdk-usda-esr, sdk-usda-gats, sdk-usda-nass,
    sdk-usda-psd) — a validator that calls `check` for such a task awaits `look_up` in its place
    and takes the wrapper from the task where the module cannot import its `api` — the same.
    `scripts/probe_first_years.py` (sdk-usda-esr) — each call of such a validator awaits it or
    gives way to the list's `check` — a validator that looks up checks nothing until it is awaited.
    `scripts/record_partner_codes.py` (sdk-usda-gats) — the same — the same.
    `scripts/record_releases.py` (sdk-usda-psd) — the same — the same.
    `tests/test_record_partner_codes.py` (sdk-usda-gats) — the same — the same.
    `tests/test_live.py` (sdk-usda-gats) — the same — the same.
    `tests/test_tasks.py` (sdk-comtrade, sdk-eurostat, sdk-usda-esmis, sdk-usda-esr, sdk-usda-gats,
    sdk-usda-nass, sdk-usda-psd) — a test that passes such a task a code outside the packaged list
    mounts the list's recording and, where it pins the refusal, takes the words for a list as
    upstream serves it, and one that calls such a validator awaits it — such a code costs a request.
    `tests/test_params.py` (sdk-usda-esr, sdk-usda-gats, sdk-usda-psd) — the same — the same.
    `tests/test_series.py` (sdk-usda-esr, sdk-usda-psd) — the same — the same.
    `tests/test_get_suv.py` (sdk-comtrade) — the same — the same.
    `tests/test_get_trade_matrix.py` (sdk-comtrade) — the same — the same.
    `tests/test_structure.py` (sdk-eurostat) — the most requests that it pins in `get_data`'s
    description — each look-up counts one more.
    `README.md` (sdk-comtrade, sdk-eurostat, sdk-usda-esmis, sdk-usda-esr, sdk-usda-gats,
    sdk-usda-nass, sdk-usda-psd) — what it says of the check against the packaged list — a code that
    the list lacks is looked up before it is refused.
    `CLAUDE.md` (sdk-comtrade, sdk-eurostat, sdk-usda-esmis, sdk-usda-esr, sdk-usda-gats,
    sdk-usda-nass, sdk-usda-psd) — the same — the same.
    `docs/upstream/OBSERVED.md` (sdk-eurostat) — the same — the same.
    `pyproject.toml` (sdk-comtrade, sdk-eurostat, sdk-usda-esmis, sdk-usda-esr, sdk-usda-gats,
    sdk-usda-nass, sdk-usda-psd) — `xippios-core~=0.5.6` and each of its extras likewise, rendered
    by `copier update --vcs-ref=:current: -d core_version=0.5.6` with `uv.lock` updated (§15,
    route (1)) — `look_up` stands from 0.5.6 on, which `~=0.5.0` admits but does not require.
