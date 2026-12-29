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
    and checks a code against a packaged list that upstream serves awaits `look_up`, and each text
    that has such a code refused without a look-up, or that counts the most requests of such a task,
    changes with it — a code that upstream added later is looked up (§5).
    `src/xippios/<source>/params.py` (sdk-comtrade, sdk-usda-esr, sdk-usda-gats, sdk-usda-nass,
    sdk-usda-psd) — a validator that calls `check` for such a task awaits `look_up`, and each such
    text, the reasons among them, changes with it — the same.
    `src/xippios/<source>/errors.py` (sdk-comtrade, sdk-usda-gats, sdk-usda-nass) — the most
    requests counted at `SERIES` and `MCP_SERIES_PERIODS` (sdk-comtrade) and at `MCP_SPLIT_YEARS`
    (sdk-usda-nass), and the module's docstring, `UN_PARTNER_REASON` and `HS6_REASON`
    (sdk-usda-gats) — the same.
    `src/xippios/<source>/_client.py` (sdk-eurostat, sdk-usda-esr) — what the docstring of
    `classify` says of the check — the same.
    `src/xippios/comtrade/codes.py` (sdk-comtrade) — what the module's docstring says of the check —
    the same.
    `src/xippios/usda/gats/reference/README.md` (sdk-usda-gats) — what it says of the check — the
    same.
    `scripts/probe_first_years.py` (sdk-usda-esr) — each call of such a validator awaits it — it
    checks nothing until then.
    `scripts/record_partner_codes.py` (sdk-usda-gats) — the same — the same.
    `scripts/record_releases.py` (sdk-usda-psd) — the same — the same.
    `tests/test_record_partner_codes.py` (sdk-usda-gats) — the same — the same.
    `tests/test_live.py` (sdk-usda-gats) — the same, and what its docstrings say of the check — the
    same.
    `tests/test_api.py` (sdk-usda-gats) — what a docstring says of the check of a code with a slash
    — a look-up sends a request.
    `tests/test_tasks.py` (sdk-comtrade, sdk-eurostat, sdk-usda-esmis, sdk-usda-esr, sdk-usda-gats,
    sdk-usda-nass, sdk-usda-psd) — the tests of such a code or of such a validator, and in
    sdk-comtrade, sdk-usda-esr, sdk-usda-nass and sdk-usda-psd those of the most requests — the
    same.
    `tests/test_params.py` (sdk-usda-esr, sdk-usda-gats, sdk-usda-psd) — the tests of such a code or
    of such a validator — the same.
    `tests/test_series.py` (sdk-usda-esr, sdk-usda-psd) — the tests of such a code and of the most
    requests — the same.
    `tests/test_get_suv.py` (sdk-comtrade) — the same — the same.
    `tests/test_get_trade_matrix.py` (sdk-comtrade) — the same — the same.
    `tests/test_structure.py` (sdk-eurostat) — the test of the most requests — the same.
    `README.md` (sdk-comtrade, sdk-eurostat, sdk-usda-esmis, sdk-usda-esr, sdk-usda-gats,
    sdk-usda-nass, sdk-usda-psd) — what it says of the check and of the most requests — the same.
    `CLAUDE.md` (sdk-comtrade, sdk-eurostat, sdk-usda-esmis, sdk-usda-esr, sdk-usda-gats,
    sdk-usda-nass, sdk-usda-psd) — the same — the same.
    `docs/layout.md` (sdk-comtrade, sdk-usda-nass) — what it says of the check — the same.
    `docs/upstream/OBSERVED.md` (sdk-eurostat) — the same — the same.
    `pyproject.toml` (sdk-comtrade, sdk-eurostat, sdk-usda-esmis, sdk-usda-esr, sdk-usda-gats,
    sdk-usda-nass, sdk-usda-psd) — `xippios-core~=0.5.6` and each of its extras likewise, with
    `uv.lock` (§15, route (1)) — `look_up` stands from 0.5.6 on.
