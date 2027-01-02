# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/) (pre-1.0: only a breaking change bumps the
minor, conventions §12).

## [0.5.6] - 2027-01-02

### Added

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
- `UnknownCode.from_live_list(param, value, list_name=..., read=..., sent=...)` words the refusal
  of a code checked against a list that the source read from upstream. It names the list as
  upstream serves it and the day it was read, says in the caller's words what the call sent, and
  names no packaged list. The refusal of a code checked against the packaged list keeps its
  words.
  (§5, https://github.com/xippios/sdk-core/issues/684,
  https://github.com/xippios/sdk-core/issues/743)
  - Hand-apply: `src/xippios/faostat/tasks.py` (sdk-faostat) — `_check_codes` raises
    `UnknownCode.from_live_list` for a code that a dataset's own list lacks, and each docstring that
    names `InvalidRequestError` for such a code, or says that `UnknownCode` speaks of a packaged
    list, changes with it — the source checks the code against a list that it reads from upstream
    and does not package.
    `src/xippios/comtrade/params.py` (sdk-comtrade) — `check_cmd_codes`, the same for a code that a
    classification file lacks — the same.
    `src/xippios/comtrade/tasks.py` (sdk-comtrade) — `_check_cmd_codes` hands `check_cmd_codes` the
    time that it read the file, and each such docstring changes with it — `read=` takes the time.
    `src/xippios/usda/gats/tasks.py` (sdk-usda-gats) — `_carried`, the same for a `product_type`
    that no record of the HS10 list carries — the same.
    `tests/test_codes.py` (sdk-faostat) — the tests that pin the refusal take its new class and
    words — it names the list as upstream serves it with the day it was read.
    `tests/test_count.py` (sdk-faostat) — the same — the same.
    `tests/test_data.py` (sdk-faostat) — the same — the same.
    `tests/test_series.py` (sdk-faostat) — the same — the same.
    `tests/test_live.py` (sdk-faostat) — the same — the same.
    `tests/test_tasks.py` (sdk-comtrade) — the same — the same.
    `tests/test_get_suv.py` (sdk-comtrade) — the same — the same.
    `tests/test_lists.py` (sdk-usda-gats) — the same — the same.
    `README.md` (sdk-comtrade, sdk-faostat) — the class that it names for the refusal — the same.
    `pyproject.toml` (sdk-comtrade, sdk-faostat, sdk-usda-gats) — `xippios-core~=0.5.6` and each of
    its extras likewise, with `uv.lock` (§15, route (1)) — `from_live_list` stands from 0.5.6 on.

### Changed

- Conventions §2 name the one request in a run that a source's live workflow sends to the address
  of a source it depends on, before its tests and without a credential, to see whether the
  upstream's gateway refuses the runner, as the workflow's, sent by no task and no client. The rest
  of the sentence stands: a source that depends on another sends nothing to a host that its
  dependency sends to, and reaches that host through the dependency's tasks alone. Such a source
  takes the question with `live.yml` by its update to sdk-template 0.5.1 and changes no file of its
  own for this sentence. (ADR-0033, §2, https://github.com/xippios/sdk-core/issues/777,
  https://github.com/xippios/sdk-template/issues/370)
- `CLAUDE.md` names `client/keep.py` in its layout of the tree, the module that holds
  `ParsedKeep`, as it names every other module of the package.
  (ADR-0075, https://github.com/xippios/sdk-core/issues/757)
- A source's release cites no run of `live.yml` whose pytest step was skipped, as on a runner that
  the upstream's gateway refused, even where the run ended green. Such a run's log holds no line
  `requests sent by the live run: <n>`, which core's testing plugin prints in that step after the
  live tests, and the review checklist's item 13 judges a release's pull request by it. A source
  takes `/release-prep`, which tells the live run by that line from sdk-template 0.5.1 on, by its
  update of the template, and what its other files say of the live run follows the Hand-apply notes
  of that release of the template.
  (ADR-0076, ADR-0043, §12, https://github.com/xippios/sdk-core/issues/769,
  https://github.com/xippios/sdk-template/issues/378)
- Conventions §10 give each job of the live workflow its right, as sdk-template renders the file
  from its 0.5.1 on: `live`, with the tests, holds `contents: read`, and `restart`, which reads no
  secret and starts the workflow anew after a runner that the upstream's gateway refused, alone
  holds `actions: write`. The sentence counts no jobs, so the one job `live` of an earlier tag of
  the template meets it too. The key still reaches the pytest step of `live` alone, and no pull
  request starts the workflow. (ADR-0032, §10, https://github.com/xippios/sdk-core/issues/763,
  https://github.com/xippios/sdk-template/issues/378)
- Conventions §10 give two more cases of a built answer a kind that stands: a recorded answer
  handed to `classify` in memory under another address, for a state upstream was not seen in there,
  is the fourth kind and its mark says so, and a body composed in a shape upstream sends, in a form
  that it neither documents nor was seen to send, is the fifth where the test shows that the code
  under test leaves it. The check that reads the marks keeps its code. The conventions read 1.35,
  and the handover's section `Adopting core 0.5.6` says what each change of the release asks of a
  source. (ADR-0043, §10, https://github.com/xippios/sdk-core/issues/740,
  https://github.com/xippios/sdk-core/issues/750, https://github.com/xippios/sdk-core/issues/747)
  - Hand-apply: `tests/test_api.py` (sdk-usda-esmis) — the mark of a recorded answer that a test
    hands to `classify` in memory under another address, for a state upstream was not seen in
    there, reads `kind 4` in place of `kind 3` and says that upstream was not seen to answer so
    there — the third kind stands for a state that upstream answers alike at the other address.
- A list task answers for a record that upstream lacks as upstream does: `NotFoundError` where
  upstream says that it holds no such record, by a 404, by a refusal that names it or by its own
  list that the call read, and the empty list with a note where upstream answers for a record that
  it lacks with an empty list alone. §5 also makes a packaged table that no `check` declares a
  packaged list there, and gives a period outside what upstream holds the empty list and a note
  that names upstream's answer. No source's answer changes.
  (ADR-0061, ADR-0041, ADR-0074, §5, https://github.com/xippios/sdk-core/issues/637,
  https://github.com/xippios/sdk-core/issues/628)
- A task that is given a code the packaged list lacks reads upstream's own list once, keeps it a
  day and goes on where that list holds the code, so a code that upstream added later needs no new
  release of the source: §5 states the look-up, its one request, the refusal of a code that
  upstream's list lacks too and what the refusal of a value that is no code says once the call's
  task awaited another, and keeps `check` for a source that has no list to read. §1 names `origin`
  as the eighth word for a package's own arguments, by which a list task reads upstream's list on
  request, and §4 names a code that the look-up admitted in `meta.names`. A source takes both in a
  release of its own, the look-up by the Hand-apply note under `PackagedCodes.look_up` and `origin`
  where a caller needs it, and changes nothing until then.
  (ADR-0074, ADR-0041, ADR-0045, ADR-0061, ADR-0067, ADR-0073, §1, §4, §5,
  https://github.com/xippios/sdk-core/issues/686, https://github.com/xippios/sdk-core/issues/775)

## [0.5.5] - 2026-12-19

### Changed

- A source may take `start` and `limit` for a part of one answer that it cuts itself, a slice of
  the rows of one record or of the characters of one text, and `include_<field>`, `False` by
  default, for a field that it leaves out unless asked: conventions §1 names seven words for a
  package's own arguments, where it named five. §8 makes each such part one run of the task,
  whose tool states what one part spends and takes no paged cap, and lets a task cut a long value
  by them for every caller, and §3 reads a MIME message's `text` from its first `text/html` part,
  as a browser shows it, where it has no `text/plain` one, with `text_from` beside it. Nothing
  changes for a caller of core but the words of a tool set's refusal of a paged cap for a task
  that takes `start`, and the conventions read 1.34.
  (ADR-0073, ADR-0061, ADR-0060, ADR-0025, §1, §3, §8,
  https://github.com/xippios/sdk-core/issues/726, https://github.com/xippios/sdk-core/issues/727)

## [0.5.4] - 2026-12-17

### Changed

- `scripts/adr_index.py` is the version that the organization's repositories share today, byte for
  byte. `docs/adr.md` and `docs/adr.json` stay as they were, and `--check` judges as before.
  (https://github.com/xippios/sdk-core/issues/706)

### Fixed

- The README's first example and the docstring of `UpstreamModel.dump_upstream` spell an
  upstream field with `Field(validation_alias=...)`, as §3 asks of a source's model, where they
  showed `Field(alias=...)`. A test holds the README and the docstrings under `src/` to it.
  (§3, https://github.com/xippios/sdk-core/issues/717,
  https://github.com/xippios/sdk-core/issues/720)
- The README's install commands and its sentence on a source's requirement name `~=0.5.0`. They
  still named `~=0.4.1`, which installs a minor that no source of today admits, and a test now
  holds them to the package's own minor.
  (§12, https://github.com/xippios/sdk-core/issues/712)
- `AsyncClient` keeps no cookie that an upstream sets, so each request of a long-running
  process, an MCP server above all, is answered by the credentials it carries, and rights taken
  from a key no longer keep working through a session that an earlier answer opened. The patch
  stays compatible, since no source's code keeps, sends or asks for a cookie, and
  `response.cookies` still shows what an answer set. A source that comes to need a cookie sends
  it itself: by an `httpx.Auth`, which goes to the base URL's origin alone, where it carries a
  session or another credential, and else as a `Cookie` header, in `ClientConfig.headers` or in
  one call's `headers=`.
  (§6, https://github.com/xippios/sdk-core/issues/705,
  https://github.com/xippios/sdk-core/issues/715,
  https://github.com/xippios/sdk-core/issues/716)

## [0.5.3] - 2026-12-14

### Changed

- The conventions, the review checklist and the definition of done bind the `sdk-*` repositories
  alone: the host `xippios-mcp` is no public package of the family from its 0.5.0 and keeps its own
  rules, records and release procedure, while it still builds on core and the sources as
  released. A source changes nothing, since the change refuses nothing that a source does, and
  the conventions read 1.33. Where core's README and the docstring of `LOOPBACK_HOSTS` say that a
  host serving a tool set itself holds its server to loopback, they cite the tool set's record in
  place of the host's.
  (ADR-0072, ADR-0026, ADR-0063, §15, https://github.com/xippios/sdk-core/issues/692)

## [0.5.2] - 2026-12-05

### Added

- `AsyncClient.put_json` and `AsyncClient.patch_json` send a `PUT` and a `PATCH` and decode the
  answer, `None` for one without a body, so that a write wrapper of either method no longer
  decodes through the client's own `decode_json`. Each takes `post_json`'s arguments and behaves
  as it does: `classify`, the hooks and the limiter, one attempt after a 429 or a 5xx too, and
  no cache. Conventions §6 name the writer of each method, `request` staying the form for a
  DELETE, and read 1.32.
  (ADR-0071, ADR-0037, §6, https://github.com/xippios/sdk-core/issues/661,
  https://github.com/xippios/sdk-core/issues/663)
  - Hand-apply: `src/xippios/<source>/api/<wrapper>.py` (sdk-google-mail) — each wrapper that
    sends a `PUT` or a `PATCH` by `request` and decodes the answer with `decode_json`,
    `drafts_update.py` on its `main`, calls `put_json` or `patch_json` with the same path and
    `json=` and takes the decoded answer, and its docstring drops the sentence that core has no
    `put_json` — §6 has a write wrapper send through the writer of its method, and no test
    breaks without it, since the old call still sends once and decodes.
    `pyproject.toml` (sdk-google-mail) — `xippios-core~=0.5.2` and each of its extras likewise,
    rendered by `copier update --vcs-ref=:current: -d core_version=0.5.2` with `uv.lock`
    updated (§15, route (1)) — the writers stand from 0.5.2 on, which `~=0.5.0` admits but does
    not require, so a source resolved to 0.5.0 or 0.5.1 fails at a writer's first call.

### Fixed

- The test of the records that ADR-0065 amends finds ADR-0025's amendment of 2026-11-24 by the
  two places it takes back, the sentence that had the code one publisher's sources share move
  into core as a module of its own and the account registry that the record's amendment of
  2026-11-18 names for that module, and by its reason, that core holds no code that knows one
  publisher. The test quoted that module's import path before, and now core's tests name no real
  source or publisher, as the rest of what binds does. The record keeps its text, and no
  source's code or tests change.
  (ADR-0065, https://github.com/xippios/sdk-core/issues/667)

## [0.5.1] - 2026-12-02

### Changed

- Conventions §2 let a package default to a smaller page than upstream where upstream bills each
  row that it returns, where the task sends one more request for each row, or where upstream
  documents no default. The task's docstring then names upstream's own default, or says that
  upstream documents none, and why the package's is smaller. The clause asks nothing new of a
  source, every other default stays upstream's own, and the conventions read 1.31, for this clause
  and for the fixed table of a report's layout.
  (ADR-0060, §2, https://github.com/xippios/sdk-core/issues/646,
  https://github.com/xippios/sdk-core/issues/648)
- Conventions §3 name a third reading in the one exception of a record that a package shapes
  itself: where neither the table's title nor another file of the same release gives a value that
  the file does not name, the record reads it from a fixed table of the report's layout that the
  package writes by hand, keyed by the page's title and the table's position and guarded by the
  count of tables on each page, and says `layout`. An offline test holds the table against a
  sample of the other file and the live suite against that file of the latest release, and the
  exception adds no rule for another source. The rule that a package builds no list of its own
  names the table as its one exception, and §14's opening points to it.
  (ADR-0060, §3, §14, https://github.com/xippios/sdk-core/issues/633,
  https://github.com/xippios/sdk-core/issues/644)

## [0.5.0] - 2026-11-25

### Added

- A new record states that core's `main` carries version 0.5.0 before its tag, raised by a pull
  request before the release with its fragment, that the 0.5.0 release PR raises none while its
  merge tags `v0.5.0`, and that a release PR is told by its title, `X.Y.Z Release` whole, or by
  the `release` label, as the organization's conventions check tells it. The review checklist's
  item 13 tells a release PR so in place of the version in `pyproject.toml` changed, and
  ADR-0039 points to the record, which changes its decision 2 in part.
  (ADR-0070, ADR-0039, https://github.com/xippios/sdk-core/issues/561, https://github.com/xippios/sdk-core/issues/575)
- A new record states how a release run that fails is finished, the four rules of §12 as they
  stand: the failed jobs re-run after the tag and before it, no `concurrency` group in
  `publish.yml` and no release PR merged while another release run waits at `pypi`, and a
  rejected deployment at `pypi` where two runs found the version untagged. §12 cites it in place
  of ADR-0039, decision 6, which states none of them, and the snapshot frame's docstrings cite
  ADR-0062 in place of the superseded ADR-0046 for the attribution check.
  (ADR-0069, ADR-0039, ADR-0062, §12, https://github.com/xippios/sdk-core/issues/559)
- One new record of core's scope states the two-consumer rule and supersedes ADR-0023: a
  consumer is a source or the host by any code it runs, the rule judges every piece that a caller
  can name, and one consumer is enough for the family's contract alone, so that the maintainer's
  decision on a step's design question is no reason of its own any more, but for a piece that a
  maintainer's answer to a question names as added, which enters with fewer than two consumers by
  the record's amendment. A count of the consumers is a report by which nothing leaves, and the
  definition of done, the review checklist's item 11 and conventions §15 cite the record in place
  of ADR-0023 and ADR-0058.
  (ADR-0059, ADR-0058, ADR-0052, §15, https://github.com/xippios/sdk-core/issues/473, https://github.com/xippios/sdk-core/issues/485, https://github.com/xippios/sdk-core/issues/555)
- One new record of the built-answer check supersedes ADR-0049: its mark, the mark's reach, the
  input's sentence and its census carried, and the following of a body and the two
  declarations of the collecting module gone. Conventions §10, the review checklist's item 4 and
  the README cite it, and say that whether a served answer took a kind is the review's.
  (ADR-0064, ADR-0049, §10, https://github.com/xippios/sdk-core/issues/483)
- One new record of the two refresh frames supersedes ADR-0046 and ADR-0051: one declaration
  for each frame under one `run`, one header of the provenance table, the snapshot fetched
  through core's client, what a source's hooks carry, and no check of a committed `FETCHED.md`
  without a request. Conventions §3 and the review checklist's item 2 cite it for the snapshot
  script's form, the mark of the form and the one comparison, and each change of 0.5.0 that
  builds the rest of it cites it where it words a sentence anew.
  (ADR-0062, ADR-0046, ADR-0051, §3, https://github.com/xippios/sdk-core/issues/482,
  https://github.com/xippios/sdk-core/issues/483, https://github.com/xippios/sdk-core/issues/485)
- `AsyncClient.download` takes `params=` and `headers=` as `get` and `get_answer` take them,
  so a download's query is no longer written into its URL by hand. `before_request` sees the
  request with both, and the response cache stays untouched.
  (ADR-0040, §6, https://github.com/xippios/sdk-core/issues/510)
  - Hand-apply: `src/xippios/cashctrl/api/_download.py` (sdk-cashctrl) — at `:144`,
    `client.download(str(httpx.URL(f"/{endpoint}", params=params)), partial)` becomes
    `client.download(f"/{endpoint}", partial, params=params)` — the client sends a
    download's query as it sends a read's, and the tests that assert the sent URLs pass
    unchanged.
    `src/xippios/eurostat/api/sdmx.py` (sdk-eurostat) — at `:210-211`, the query leaves the
    path, and `client.download(url_for(flow_ref, path), dest, params=params)` sends it —
    the same.
- The family check fails a source whose key class names another slug than the package's
  own: a `KeyAuth` that `_client.py` holds by a name, the `auth` of its `AsyncClient`, or the
  `auth` of a gateway that a publisher's shared package builds with the slug it is given. A
  source's envelopes then read its key's name as a credential, since the registries are kept
  for each source, and every source's key class names its own slug on its `main` today.
  (ADR-0040, §10, https://github.com/xippios/sdk-core/issues/526)
- `scripts/count_surface.py` counts core's surface in two parts, the run-time part and the
  workbench (`testing/` and `refresh/`), in names and in lines. Given the trees of consumers as
  `name=<path>`, it reports who consumes each pinned name and each keyword-only parameter, by
  kind of code, and every import from core outside the pinned lists. It is a report: it fails
  nothing, and nothing leaves core by its count alone.
  (https://github.com/xippios/sdk-core/issues/485)
- `REDACTED` is exported from `xippios.core`, the path by which a source's package imports the
  mark of a redacted value, since core writes it and a source's package reads it.
  `xippios.core.testing` keeps it for a source's tests.
  (ADR-0059, https://github.com/xippios/sdk-core/issues/473)
  - Hand-apply: `src/xippios/cashctrl/tasks_write.py` (sdk-cashctrl) — `from xippios.core import
    REDACTED` in place of `from xippios.core.models import REDACTED` (line 75 on its `main`) —
    the root's list is the path that core pins for a package, while `xippios.core.models` holds
    it outside the pinned lists, and no test breaks, since the old path still imports.

### Changed

- Conventions §2, §4, §8 and §10 answer four cases that they left open, each as the maintainer
  decided it, and no other rule changes. An answer that the response cache holds, which a paged
  tool may continue, is one under `cache_max_bytes` within its path's lifetime, a catalogue on
  another origin of the publisher goes through the one client as its files go, and a documented
  parameter that a caller cannot set yet stands while the README's `## Scope` names it with its
  public issue. A recorded body that no route serves and no `classify` reads is an input of the
  test.
  (ADR-0060, ADR-0061, ADR-0064, §2, §4, §8, §10,
  https://github.com/xippios/sdk-core/issues/612)
- Conventions §5 hold a publisher's shared package to name the request of its gateway's three
  messages about an answer, the refusal of a key, the answer to a spent rate limit and the answer
  for an unknown route, with `request_description`, as a source's `classify` does. §12 states
  that sdk-template's own `CHANGELOG.md` names the tag whose file holds its older sections, and
  that the remedy of the release race holds where a release has a `pypi` stage.
  (ADR-0030, ADR-0043, ADR-0065, ADR-0068, ADR-0069, §5, §12,
  https://github.com/xippios/sdk-core/issues/597)
  - Hand-apply: `src/xippios/usda/fas/data_gov.py` (sdk-usda-fas) — the gateway's refusal of a
    key, its answer to a spent rate limit and its answer for an unknown route name their request
    with `request_description`, as the package's gateway already does before its first release,
    and the adoption checks that they still do and that `tests/test_data_gov.py` asserts those
    words — §5 binds a shared package's messages about an answer (ADR-0065, decision 3).
- Core's surface, counted by `scripts/count_surface.py` in two parts while the package stays one,
  is 112 unique names in 16,480 lines, where v0.4.1's was 126 in 17,045: the run-time part holds
  72 names in 8,740 lines, where it held 81 in 9,068, and the workbench, `xippios.core.testing`
  and `xippios.core.refresh` with their modules, 41 names in 7,740 lines, where it held 46 in
  7,977, with `REDACTED` in both parts, where `load_json` was. No piece left by the count alone,
  and each one with fewer than two consumers among the proving packages stands in the report of
  the count with its consumers. The additions that no proving package uses yet are built here and
  first used by their sources at their adoptions: the option hooks of a tool set without
  `server`, the loopback declaration of a read tool set, the cache's lifetime by path prefix, the
  walk's stop rule and key, the key class for a query key and for a bearer, and `after` of
  `Lists`.
  (ADR-0059, ADR-0068, https://github.com/xippios/sdk-core/issues/485,
  https://github.com/xippios/sdk-core/issues/582,
  https://github.com/xippios/sdk-core/blob/main/docs/reports/2026-11-25-the-surface-and-its-consumers.md,
  https://github.com/xippios/sdk-core/blob/main/docs/reports/2026-11-25-the-surface-at-the-proof-s-final-heads.md)
- `Scrub` replaces a secret's percent-encoding whose sign stands behind a JSON escape too, `%`
  as `\u0025` or a space's `+` as `\u002B`, as a JSON body writes a query it echoes. Its verify
  searches every text that the URL, a header value or a body decodes to as well, JSON-unescaped
  and percent-decoded in either order until it no longer changes, so any nesting of the two
  encodings that the scrub does not replace refuses the recording before anything is written,
  the error naming where, and so does a text that still decodes after eight rounds.
  (ADR-0066, §10, https://github.com/xippios/sdk-core/issues/581)
  - Hand-apply: `scripts/record_fixture.py` (sdk-cashctrl, sdk-google-mail) — a search of a JSON
    body's decoded strings, or of a text percent-decoded, for a named secret's forms may leave
    with the test that holds it — core's verify searches every place decoded to the end and
    refuses what it finds.
- The two refresh frames count each request that the client hands to its transport, the token
  requests of a `RenewingBearerAuth` and its resend after a refused bearer among them, those of
  a call that an error ends and a refused login's included, and the snapshot frame prints its
  count on a failed run too, as the reference frame does. `send_once` and a download's refusal
  keep the earlier answers of an auth's flow in their `history` as statuses alone, and
  `xippios.core.refresh.parse_json` reads a JSON answer that a hook writes nothing of again,
  refusing a key twice and keeping compact JSON as served, with `read_json` reading through it.
  A check of one page against another runs in `Snapshot.sections`, which sees every row before
  anything is written.
  (ADR-0062, ADR-0059, ADR-0025, §3, https://github.com/xippios/sdk-core/issues/579,
  https://github.com/xippios/sdk-core/pull/580)
  - Hand-apply: `scripts/refresh_upstream.py` (sdk-faostat, sdk-x, sdk-eurostat, sdk-usda-esr,
    sdk-usda-gats, sdk-usda-psd) — sdk-faostat drops its own count of the frame's requests and
    keeps its count of logins, and its check of one page against another moves from a hook
    that sees one page into `sections`, which returns `()` and raises `changed`, while each of
    the six drops its own reader of JSON that refuses a duplicate key alone for `parse_json` —
    the frame counts the auth's requests, holds the reader and sees every row before it writes.
    `scripts/refresh_reference.py` (sdk-faostat) — drops its own count of the frame's requests
    and keeps its count of logins, which ADR-0062 decision 16 leaves to it — the frame counts
    the auth's requests in its line.
- A list's fetch in the reference frame and a fetch of `LIVE_LISTS` may answer an `api/`
  wrapper's `Answer`, read by its `payload`, so a wrapper is a fetch as it stands, and
  `assert_list_current` takes one as `current`. An `Answer` whose payload is not the list, the
  body that holds the records say, stops the frame's run or fails the comparison, and so does a
  mapping, a text or bytes handed to the comparison as either side, no longer read as codes of
  its keys or characters. Each says to hand the records.
  (ADR-0062, ADR-0055, https://github.com/xippios/sdk-core/issues/577)
  - Hand-apply: `scripts/refresh_reference.py` (sdk-comtrade, sdk-eurostat, sdk-faostat,
    sdk-usda-esmis, sdk-usda-esr, sdk-usda-gats, sdk-usda-nass, sdk-usda-psd, sdk-usda-wasde)
    — a records wrapper of the script's own, which only takes a wrapper's `Answer.payload`,
    may give way to the wrapper itself in its `Listed` — the frame reads the payload.
    `tests/test_live.py` — a records wrapper of the test's own, which only takes a wrapper's
    `Answer.payload`, may give way to the wrapper itself in `LIVE_LISTS` or in the call of
    `assert_list_current` — the comparison reads the payload.
- A host that applies a tool set's option hooks itself finds in core's text that what a hook
  sets is the process's, as a `Ceiling`'s value is, so every endpoint that a host serves from one
  process holds the same values. A `XippiosError` that `apply_options` raises reaches the host,
  which catches it itself and stops as `main` does, with exit status 2, and `option_defaults()`
  holds no tenant's `--<param>`, which `main` adds where it is given `tenants`. ADR-0063,
  decision 4, the README and the docstrings of `Ceiling` and `ToolSet` say so, and the code does
  not change. (ADR-0063, ADR-0054, https://github.com/xippios/sdk-core/issues/571)
- Core's `main` reads `version = "0.5.0"` before its tag, so a package pinned to a commit of
  `main` installs within its `~=0.5.0` bound. The release's pull request raises no version: it
  writes the release's heading into `CHANGELOG.md`, and its merge tags `v0.5.0`.
  (https://github.com/xippios/sdk-core/issues/561, https://github.com/xippios/sdk-core/issues/566)
- A host that narrows a tool set with `dataclasses.replace` drops the cap of each task it drops
  in the same call, `caps=` beside `tasks=`, as ADR-0063, decision 4, and `ToolSet`'s docstring
  now say: the copy is checked as a new tool set, whose check refuses a key of `caps` that names
  no task with a `ValueError` naming the key. The code does not change, and the check that
  catches a misspelled key of a source's `MCP_CAPS` stands.
  (ADR-0063, https://github.com/xippios/sdk-core/issues/565)
- A piece of core that a maintainer's answer adds enters with fewer than two consumers when that
  answer decided it, and its record names it with its one consumer or with none, as the release's
  statement of core's surface does, so `fetch_pages(stop=, key=)`, `download(headers=)` and
  `MemoryCache(max_bytes=)` stay. The definition of done and the review checklist's item 11 admit
  the case, and the definition of done points core's surface to the release's two counts of
  `scripts/count_surface.py` in place of the README's status table, which a source keeps.
  (ADR-0059, ADR-0034, ADR-0040, ADR-0068, https://github.com/xippios/sdk-core/issues/555)
- The handover keeps one part, for 0.5.0, which names no source: the changes that a source's
  callers see, the conventions' rules changed since 1.29 by section and what every source does,
  while each source's own list stands on its adoption issue and an earlier release's part stays in
  its tag. The conventions read 1.30, and §12 says how a release run that fails is finished. A test
  of core refuses every name outside the shapes that core may name in the package, its tests and
  scripts and the documents that bind, and passes a name in the citation of a public record of
  the organization, which is an issue, a pull request, a record or a report.
  (ADR-0068, ADR-0065, §12, https://github.com/xippios/sdk-core/issues/485)
- A workflow carries no comment but the version after a pinned action, as conventions §13 now
  states, and §13 no longer asks for a comment on the checkout of the release train's `tag`
  job. Core's `ci.yml` and `publish.yml` lose their comments, and the README says of each of
  the four workflows what it checks, when it runs, what it is handed and what switches it.
  (ADR-0039, §13, https://github.com/xippios/sdk-core/issues/494)
- The README drops its feature list and its status table and names no source,
  `docs/roadmap.md` leaves, `CLAUDE.md` lists the tree file by file, and core's pull request
  template links the definition of done in place of copying it. Four records cite the later
  records that the tree follows where their text no longer matches it.
  (https://github.com/xippios/sdk-core/issues/484)
- Core's docstrings, comments and messages name no real source or publisher, and their examples
  use the invented source `example`. Seven messages lose one source's word: the refusal of
  `names_codes` after the call, two refusals of `Tenants`, two of `Ceiling`, the recorder's
  advice to record a small real answer and the refusal of `match_params` given as one string.
  The docstrings' release history leaves for the records that hold it.
  (ADR-0065, https://github.com/xippios/sdk-core/issues/485)
- The conventions hold each rule that a source is held to once, as one sentence that cites its
  record with one case from the invented source `example`, and name no source of the family
  outside the citation of a public record of the organization, which is an issue, a pull
  request, a record or a report, while core's README describes what core's code does. Route
  (3) of §15, a source frozen on a template tag, leaves with the sentences on the release from
  which a rule binds, and the adoption's items stand once, in §15, where the definition of done
  and the review checklist point. (ADR-0068, ADR-0039, §1, §15,
  https://github.com/xippios/sdk-core/issues/484)
- Core's tests name no real source or publisher: their values take the invented source `example`,
  its tenant `acme` and its nested source `example-api`, their comments and docstrings say what a
  case shows without a source's name, and the other invented names fold into `example`. No test
  gains or loses an assertion, and the suite counts the same tests.
  (ADR-0065, https://github.com/xippios/sdk-core/issues/485)
- `AsyncClient` sends `request`, the recorder's `send_once`, which the snapshot frame's fetch
  goes through, and `download` along one private request path, so `before_request`, the
  limiter's wait, `observe` and the retry decision are written once in the client. Nothing
  changes for a caller: the hooks run in the same order, a refusal by `before_request` still
  sends nothing, and no name or keyword enters or leaves.
  (ADR-0037, ADR-0066, https://github.com/xippios/sdk-core/issues/480)
- Core's pytest plugin sets the placeholder key in the secret variables of the one package with
  a `_client.py` under the repository's own `src/xippios/`, so a publisher's shared package that
  holds a key and no `tasks.py`, sdk-usda-fas the first, declares its variables in
  `_client.ENV_VARS` as a source does. A package with a `tasks.py` and no `_client.py` sets no
  variable and raises no error, and no ini option comes back.
  (ADR-0035, §10, https://github.com/xippios/sdk-core/issues/538)
- Core names no publisher in what binds a source, which uses the invented source `example`, and
  a source may depend on its publisher's shared package by the rules of a dependency on another
  source package, with the shared package's public names in place of a task layer. Conventions
  §12 names the sections that bind such a package, and §7 puts the code that several sources
  share for one key there and never in core.
  (ADR-0065, ADR-0021, §12, https://github.com/xippios/sdk-core/issues/485)

### Removed

- ADR-0027, the record of X as a metered, content-bearing source, leaves core for sdk-x's first
  record, which keeps its decisions as numbered. Conventions §4 and §13, ADR-0033, ADR-0034 and
  ADR-0038 cite that record where they cited ADR-0027, and the superseded records stay as written.
  (https://github.com/xippios/sdk-x/blob/main/docs/adr/0001-x-metered-content-source.md,
  https://github.com/xippios/sdk-core/issues/484)

### Breaking

- A source's reference refresh script declares its lists in one `Lists(package, lists,
  packaged, client, quota_header=None, before=None, after=None)`, a frozen dataclass of
  `xippios.core.refresh` beside `Snapshot`, and `run(declaration, argv=None)` is the one
  signature of both frames, so the two overloads of `run`, its six keywords and its two
  `TypeError`s leave. `Enumeration.values` and `.key` and a fetch that answers plain values
  leave, and the enum renderer, `render_enums` with `id_name_pairs` and `enum_member_name`,
  leaves `xippios.core.reference` for the reference frame that alone calls it. The provenance
  table of `reference/README.md` has the one header that sdk-template renders,
  `| File | Origin | Fetched |`, and no row counts its records, while `before`, whose one
  source is sdk-usda-nass, and `after`, which no source's code calls yet, stay.
  (ADR-0062, §3, https://github.com/xippios/sdk-core/issues/482)
  - Hand-apply: `scripts/refresh_reference.py` (sdk-comtrade, sdk-eurostat, sdk-faostat,
    sdk-usda-esmis, sdk-usda-esr, sdk-usda-gats, sdk-usda-nass, sdk-usda-psd,
    sdk-usda-wasde) — the port to core's frame that the template renders declares the lists
    in one `LISTS = Lists(package=..., lists=(...), packaged=PACKAGED_LISTS, client=client)`,
    with `quota_header` where upstream reports its quota, and ends with
    `raise SystemExit(run(LISTS))`. A list of values is fetched as records of one field
    named by the list, `[{name: value} for value in values]`, as sdk-usda-nass's
    `fetch_param` builds them (`:306`), where sdk-faostat (`:353`), sdk-usda-gats (`:253`)
    and sdk-usda-psd (`:157`) make them from values today. The import of `render_enums`,
    `id_name_pairs` or `enum_member_name` from `xippios.core.reference` fails in seven of
    them (sdk-comtrade `:71`, sdk-eurostat `:93`, sdk-faostat `:75`, sdk-usda-esr `:69`,
    sdk-usda-gats `:62`, sdk-usda-nass `:57`, sdk-usda-psd `:51`), so each enum becomes its
    list's `Enumeration()`, or `Enumeration(ids=..., names=...)` for an id list. In
    sdk-usda-nass, `CLASS_NAMES` (`:180`) becomes `Enumeration(class_name=...)` of its two
    derived lists, and `member_names` (`:216`) becomes `Enumeration(member_names=...)` of
    `unit_desc`, a function of its values that names each value with `$` by `dollar_name`,
    and of `domain_desc`, the mapping `_SPELLED_OUT`. `dollar_name` (`:211-213`) keeps its
    call of `enum_member_name` and imports it from `xippios.core.refresh.reference`, outside
    core's pinned surface — `run` takes one declaration, a fetch answers records or a
    finished `PackagedList`, and the renderer leaves the run-time module for the frame.
    `src/xippios/usda/<name>/reference/README.md` (sdk-usda-esr `:21`, sdk-usda-gats `:30`,
    sdk-usda-psd `:24`) — the header `| File | Origin | Fetched (UTC) | Records |` becomes
    the template's `| File | Origin | Fetched |` over `| --- | --- | --- |`, and each row
    loses its count of records — the frame knows one header and stops a run, and a render
    alone, before a request under another.
    `tests/test_scripts.py` (sdk-comtrade) — `test_refresh_reference_render_only_changes_nothing`
    (`:38`) calls `script.main` (`:49`), which `run(LISTS, argv)` replaces — the script's own
    entry leaves with its renderer.
    `tests/test_refresh_reference.py` (sdk-eurostat, sdk-faostat, sdk-usda-esr,
    sdk-usda-gats, sdk-usda-nass) — the tests that read the script's own render or table,
    sdk-eurostat's `test_render_only_reproduces_the_committed_enums` (`:293`) and
    `readme_rows` (`:372`), sdk-faostat's `test_refresh_writes_the_tables_the_provenance_and_the_enums`
    (`:148`), `test_with_provenance_replaces_the_rows_alone` (`:187`),
    `test_render_only_writes_the_committed_enums` (`:223`) and
    `test_render_names_no_class_of_its_own` (`:333`), and `test_render_writes_enums_py_as_committed`
    of sdk-usda-esr (`:211`), sdk-usda-gats (`:257`) and sdk-usda-nass (`:315`), test the
    frame's run of `LISTS` with `--render-only` or leave — the frame renders and core tests
    its renderer.
    `tests/test_params.py` (sdk-usda-esr) —
    `test_the_refresh_script_names_each_lists_upstream_operation` (`:91`) reads
    `script.LISTS`, `script.TABLES` and `script.ID_LISTS` (`:98-101`) as dicts, which become
    the `Listed` of `LISTS.lists`, each with its `endpoint` — one `Listed` per list of any
    shape.
- `ResultMeta.notes` holds one sentence per fact that a task says about its answer, a record's
  model names the codes of its rows in `meta.names` by marking a code field
  `Annotated[str, NamedBy(REGIONS)]`, or `NamedBy("item")` where upstream sends the name beside
  the code, and a `Decimal` without fractional digits serialises as a JSON integer, `16217` where
  it read `16217.0`. A row's code that its list lacks is left out and said in a note, and no
  answer is withheld for it. `names_codes` keeps naming a request's codes and loses `separator=`,
  and `UNNAMED_CODES` leaves with the five words of the family check, which reads the model's
  marks as `test_family_code_names_are_declared_on_the_model`.
  (ADR-0067, ADR-0031, §3, §4, https://github.com/xippios/sdk-core/issues/478)
  - Hand-apply: `src/xippios/<source>/models.py` (sdk-usda-psd, sdk-usda-esr, sdk-usda-gats) —
    each code of a country, a reporter, a partner or a unit on a record takes
    `Annotated[..., NamedBy(<list>)]` with the packaged list that `params.py` loads for it,
    declared where `models.py` imports it without a cycle: sdk-usda-psd's
    `CommodityData.country_code` (`:152`) and `unit_id` (`:157`),
    `DataReleaseInfo.country_code` (`:190`), `BalanceSheetEntry.unit_id` (`:215`) and
    `BalanceSheet.country_code` (`:244`) by its `countries` and `unitsOfMeasure` lists,
    sdk-usda-esr's `CommodityData.country_code` (`:232`) and `unit_id` (`:241`) and
    `Commodity.unit_id` (`:60`) by the same two, and sdk-usda-gats's `country_code`,
    `reporter_code`, `reporter_country_code`, `partner_country_code` and the two unit ids
    of `CensusExport`, `CensusImport`, `CustomsDistrictExport`, `CustomsDistrictImport`,
    `UNTradeRecord`, `DataReleaseInfo` and `UNTradeDataReleaseInfo` (`:272-564`) by its
    `countries` and `unitsOfMeasure` lists — an answer for every country then names each one of
    its rows — no test breaks but one that compares a whole dumped `meta` of such an answer,
    which sees `names`.
    `src/xippios/faostat/models.py` (sdk-faostat) — `DataRecord.area_code` (`:228`) takes
    `NamedBy("area")`, the field beside it (`:229`), and so do `BulkRecord.area_code` (`:535`)
    and `area_code_m49` (`:536`) by `area` (`:537`), while `get_data` keeps `area_cs` and its
    tasks module holds no `UNNAMED_CODES`, which core 0.4.1's note asked of it — the record's own
    label counts as the code's name — no test breaks.
    `src/xippios/<source>/tasks.py` (sdk-usda-esr, sdk-usda-psd, sdk-usda-nass,
    sdk-usda-esmis) — one sentence in `meta.notes` says what the answer passed over:
    sdk-usda-esr's `get_weekly_series` (`:611`) the market years without data that it passes
    over at `:696-698`, sdk-usda-psd's `get_time_series` (`:460`) those it passes over at
    `:540-546`, sdk-usda-nass's `get_data` (`:375`) under `split_by_year` the years that
    `_split_by_year` skips at `:368-370`, and sdk-usda-esmis's `list_recent_releases` (`:578`)
    the rule by which its walk ended at `:668`, which each docstring says today and no field of
    the answer states — no test breaks but one that compares a whole dumped `meta` of such an
    answer, which sees `notes`.
    `src/xippios/<source>/tasks.py` (sdk-comtrade, sdk-faostat) — the `names_codes` decorators
    that core 0.4.1's note gave `separator=","`, seven of sdk-comtrade's and sdk-faostat's
    `get_series`, take no `separator`, which the decorator refuses with `TypeError` when the
    module is imported, and their tasks take several codes as a list (ADR-0061, decision 1) —
    sdk-comtrade's `test_a_partner_with_a_data_gap_has_a_mirror_of_zero`
    (`tests/test_tasks.py:2903`), which passes `"842,408,4"`, breaks until it passes a list.
    `tests/test_api.py` (sdk-usda-esr) —
    `test_records_serialise_snake_case_with_numbers_and_iso_dates` (`:290`) asserts a float of
    `accumulated_exports`, which upstream sends whole and which dumps as `16217` — it breaks
    until it asserts a JSON number, `int | float`.
    `tests/test_tasks.py` (sdk-usda-esr, sdk-usda-gats, sdk-usda-psd) — sdk-usda-esr's
    `test_mcp_tool_call_end_to_end` (`:453`) and `test_quantities_are_json_numbers_over_http`
    (`:640`) break the same way, and sdk-usda-gats's `test_values_are_json_numbers_over_http`
    (`:1043`), `test_the_reexport_series_tool_end_to_end` (`:1574`),
    `test_the_series_over_http` (`:1617`) and
    `test_the_un_data_tools_name_both_filters_when_cut` (`:2643`) and sdk-usda-psd's
    `test_value_is_a_json_number_through_both_adapters` (`:318`) assert a float that holds
    while their recordings' numbers carry a fractional digit, so all eight assert a JSON
    number — three tests break, and five would on a whole number.
- The snapshot frame of `xippios.core.refresh` sends every request through core's
  `AsyncClient`, one that it builds from the slug and that names itself
  `xippios-<slug>/<version>` as the source's client does, or the source's own handed as
  `Snapshot(client=...)`, and it follows a redirect on the page's host itself. `Credentials`
  and `quota_wait` leave for the client's credentials with the snapshot's `variables` and for
  the client's retry policy, `Page.keep_recorded` for the source's `reduce`, `Page.origin` for
  two declared pages, and `--out` and `indent` leave, while `load_json` is now `read_json` and
  `split`, `pause` and `Page.keyed` stay. `FETCHED.md` rises to form 2, which a source's first
  refresh on this core writes whole.
  (ADR-0062, §3, https://github.com/xippios/sdk-core/issues/482)
  - Hand-apply: `scripts/refresh_upstream.py` (sdk-faostat) — the login (`:437-497`) and the
    keyed headers leave, the four samples stay `keyed=True`, and the snapshot takes `client=`
    the source's client, whose auth logs in, with
    `variables=("FAOSTAT_USERNAME", "FAOSTAT_PASSWORD")` — the client holds the credentials
    and sends them to its base URL's origin alone.
    `scripts/refresh_upstream.py` (sdk-eurostat) — the wait after a 429 (`:442`, `:511-529`)
    becomes `client=` a client of the website with
    `RetryPolicy(max_attempts=2, backoff_base=10.0, backoff_max=900.0, jitter=False)` and a
    `classify` that reads `X-Rate-Limit-Retry-After-Seconds` into a `RateLimitError`, and the
    WADL kept as recorded (`:1146-1163`) is kept by `reduce`, while `pause=5.0` stays —
    `quota_wait` and `Page.keep_recorded` leave the frame.
    `scripts/refresh_upstream.py` (sdk-usda-wasde) — each page that `www.usda.gov` refuses
    with 403 (`capture_usda`, `:1032-1061`) is declared twice, `Page(url, status=403, ...)`
    and its copy `Page(f"{ORIGIN}{path}", file)` — `Page.origin` leaves the frame, and a run
    stops once the edge answers otherwise.
    `scripts/refresh_upstream.py` (sdk-google-mail, sdk-usda-esr, sdk-usda-gats,
    sdk-usda-psd) — a JSON document cut to its part is read with `read_json` and written with
    `dump_json`, neither taking `indent` — the frame's reader takes a name of its own beside
    the root's `load_json`.
    `tests/test_refresh_upstream.py` (sdk-google-mail, sdk-x) —
    `test_no_page_is_kept_as_observed_md` (`:90`, `:88`) runs the script with `--out`, which
    the frame refuses, so the port runs it without and reads the declaration's `out` —
    `--out` leaves the command line.
    `docs/upstream/FETCHED.md` (every source) — the first refresh on this core rewrites it
    whole in form 2 and sends `xippios-<slug>/<version>`, a User-Agent that eleven sources
    send for the first time, in a networked run with the maintainer's consent and its count —
    the frame fetches through core's client.
- A tool's description is the text of its task's docstring before `Args:`, where it was the
  whole docstring, and the MCP adapter carries each argument's text under `Args:` into the
  tool's input schema, unless the parameter's `Annotated` metadata declares a description of its
  own. A fourth collected test of the family check fails a description of 1,000 characters or
  more, read and write tools alike, so what one argument needs goes to its line under `Args:`.
  (ADR-0063, §8, https://github.com/xippios/sdk-core/issues/485)
  - Hand-apply: `src/xippios/<package>/tasks.py` (sdk-cashctrl, sdk-comtrade, sdk-eurostat,
    sdk-faostat, sdk-usda-esmis, sdk-usda-esr, sdk-usda-gats, sdk-usda-nass, sdk-usda-psd,
    sdk-usda-wasde) — the docstring of each read task whose text before `Args:` holds 1,000
    characters or more is trimmed under the bound, what one argument needs moved to its line
    under `Args:`, 68 tools on the sources' `main` on 2026-11-24: sdk-cashctrl's 6,
    sdk-comtrade's 10, sdk-eurostat's 11, sdk-faostat's 2, sdk-usda-esmis's 3, sdk-usda-esr's 6,
    sdk-usda-gats's 15, sdk-usda-nass's 4, sdk-usda-psd's 4 and sdk-usda-wasde's 7 —
    `test_family_tool_descriptions_stay_under_the_bound` names each tool over it (ADR-0063,
    decision 9).
    `src/xippios/cashctrl/tasks_write.py` (sdk-cashctrl) — the docstrings of its 10 write tasks
    over the bound are trimmed likewise — the test holds the write server's tools as well
    (ADR-0063, decision 9).
    `tests/test_tasks.py` (sdk-eurostat, sdk-usda-nass) — sdk-eurostat's
    `test_get_data_tool_schema_lists_the_enumerations` compares the property `lang` with its
    description, and sdk-usda-nass's
    `test_a_one_year_task_says_an_empty_answer_may_be_a_year_not_yet_published` reads
    `UNPUBLISHED_YEAR` in the description of the property `year`, where its 13 tasks write it
    under `Args:` — the property carries its argument's text, and the tool's description stops
    at `Args:` (ADR-0063, decision 9).
    `tests/test_tasks_write.py` (sdk-cashctrl) —
    `test_the_write_tool_schemas_show_snake_case_inside_lists` compares the property `confirm`
    with its description — the property carries its argument's text (ADR-0063, decision 9).
    `tests/test_slices.py` (sdk-usda-esr) — `test_slice_tool_names_and_the_field_schema` compares
    the property `field` with its description — the property carries its argument's text
    (ADR-0063, decision 9).
- The family check holds the package contract, the entry points and the re-export of the tasks,
  which every source tested for itself: `mcp.build()` returns a `ToolSet` of `_client.SOURCE`,
  `mcp.server` lists the tools of `build_server(mcp.build())`, `mcp.ENV_VARS` is
  `_client.ENV_VARS` and a write server's `mcp_write.build()` returns a tool set that writes,
  `[project.scripts]` names the entry points of §8, each at its module's `run`, and the package
  re-exports every task of `tasks.__all__` and `tasks_write.__all__`. A source no longer tests
  these, nor what core's adapters and entry answer for every source, and its live suite keeps
  no probe of upstream's base URL beside the smoke test of each task.
  (ADR-0063, §8, §10, https://github.com/xippios/sdk-core/issues/477)
  - Hand-apply: `tests/test_live.py` (sdk-cashctrl, sdk-comtrade, sdk-eurostat, sdk-faostat,
    sdk-usda-esmis, sdk-usda-esr, sdk-usda-gats, sdk-usda-nass, sdk-usda-psd, sdk-usda-wasde,
    sdk-x) — `test_upstream_answers` leaves, sdk-cashctrl's keyed one too, with each import that
    only it uses and the sentence of the module's docstring that names or counts it — every
    task's smoke test reaches upstream (ADR-0063, decision 8).
    `tests/test_tasks.py` (sdk-cashctrl, sdk-comtrade, sdk-eurostat, sdk-usda-esmis,
    sdk-usda-esr, sdk-usda-gats, sdk-usda-nass, sdk-usda-psd, sdk-usda-wasde) — these leave:
    sdk-cashctrl's `test_an_unknown_account_is_an_error_text_for_the_tool` and the assertions of
    a refused argument in `test_list_accounts_as_a_tool`, `test_list_accounts_is_a_post_route`,
    `test_list_custom_fields_as_a_route` and `test_list_cost_centers_is_a_post_route`,
    sdk-comtrade's `test_a_host_serves_what_the_entry_point_serves`,
    `test_a_tool_refuses_an_argument_it_does_not_declare`,
    `test_an_error_answer_is_flagged_beside_its_text`,
    `test_a_route_answers_an_argument_its_schema_refuses_as_problem_details` and their helper
    `_answer`, sdk-eurostat's `test_get_data_route_refuses_an_argument_its_schema_refuses`,
    sdk-usda-esmis's and sdk-usda-wasde's `test_the_package_re_exports_the_tasks`, sdk-usda-esr's
    and sdk-usda-psd's `test_the_adapters_refuse_a_bad_argument_before_the_task_runs`,
    sdk-usda-gats's and sdk-usda-nass's
    `test_a_tool_error_answer_is_flagged_and_an_undeclared_argument_refused` and
    `test_a_route_answers_a_refused_argument_as_problem_details`, sdk-usda-wasde's
    `test_an_error_answer_sets_is_error`, `test_an_answer_with_data_is_no_error`,
    `test_a_tool_refuses_an_argument_it_does_not_declare`,
    `test_a_route_refuses_an_argument_its_schema_refuses_as_problem_details` and their helper
    `tool_result`, the tests of the entry's usage and of the help of `--allow-remote`
    (sdk-comtrade's and sdk-usda-nass's
    `test_the_entry_point_names_itself_in_its_usage_and_errors`, sdk-usda-esr's
    `test_the_entry_point_names_itself`, sdk-usda-gats's
    `test_the_entry_point_names_itself_in_its_usage_help_and_errors` and sdk-usda-wasde's
    `test_allow_remote_changes_nothing_on_this_read_server`), and the assertions of
    `mcp.build()`'s source, `mcp.server` and `ENV_VARS` and of the re-export in
    sdk-comtrade's `test_the_package_contract_names_the_key_and_builds_the_served_tools`,
    sdk-usda-esmis's and sdk-usda-wasde's `test_the_package_reads_no_variable` and
    `test_build_is_the_tool_set_the_server_serves`, sdk-usda-esr's
    `test_the_package_exports_the_tasks`, sdk-usda-esr's and sdk-usda-psd's
    `test_build_returns_the_tool_set_the_entry_point_serves` and sdk-usda-gats's and
    sdk-usda-nass's `test_the_package_contract_for_a_host`, whose other assertions stay — each
    holds what the family check or core's own tests hold for every source (ADR-0063,
    decision 8).
    `tests/test_contract.py` (sdk-cashctrl, sdk-faostat, sdk-google-mail, sdk-x) — these leave:
    sdk-faostat's, sdk-google-mail's and sdk-x's
    `test_a_tool_refuses_an_argument_it_does_not_declare`, sdk-faostat's and sdk-x's
    `test_a_tool_flags_its_error_answer`,
    `test_a_route_answers_an_argument_its_schema_refuses_as_problem_details` and
    `test_the_entry_point_help_says_allow_remote_changes_nothing_here`, sdk-x's
    `test_a_tool_answer_with_data_is_not_flagged` and its helper `call`, sdk-google-mail's
    `test_a_bound_server_refuses_a_call_that_still_names_the_account`,
    `test_an_error_answer_is_flagged` and
    `test_a_route_answers_a_refused_argument_as_problem_details`, the assertion that
    `mcp.ENV_VARS` is `_client.ENV_VARS` in sdk-cashctrl's
    `test_env_vars_name_the_organisations_and_their_pair_secret`, sdk-faostat's
    `test_env_vars_name_the_account_both_secret_and_required`, sdk-google-mail's
    `test_env_vars_name_the_account_list_the_refresh_tokens_and_the_client_pair` and sdk-x's
    `test_env_vars_name_the_bearer_token_secret_and_required`, and those of `mcp.build()`'s
    source, its `read_only` and `mcp.server` in sdk-faostat's and sdk-x's
    `test_build_is_the_tool_set_the_entry_point_serves` and in its `mcp` case of
    sdk-google-mail's, with those of `mcp_write.build()`'s source and `read_only` in its
    `mcp_write` case, whose other assertions stay, sdk-cashctrl's and sdk-google-mail's
    assertion that `mcp_write.ENV_VARS` is `_client.ENV_VARS` and the `mcp_write` case's
    comparison of `mcp_write.server` with `build_server(mcp_write.build())` among them — the
    family check holds `mcp.build()`, `mcp.server` and `mcp.ENV_VARS`, and of the write server
    `mcp_write.build()` alone, and core's own tests hold what its adapters answer for every
    source (ADR-0063, decision 8).
    `tests/test_entry_points.py` (sdk-cashctrl) —
    `test_the_servers_are_read_and_write_with_no_alias` leaves — the family check holds the two
    entry points and no third (ADR-0063, decision 8).
    `tests/test_tasks_write.py` (sdk-cashctrl, sdk-google-mail) — sdk-cashctrl's
    `test_write_tools_are_the_write_tasks_with_their_parameters` and sdk-google-mail's
    `test_write_tools_take_their_task_s_parameters_and_say_they_write` leave — the tools of the
    write server are `assert_write_tools`'s to hold, and their parameters and annotations core's
    adapter gives every source (ADR-0042, decision 1, ADR-0063, decision 8).
    `tests/test_lists.py` (sdk-usda-esr, sdk-usda-gats, sdk-usda-psd) —
    `test_every_list_task_is_exported` leaves — the family check holds the re-export of every
    task (ADR-0063, decision 8).
    `tests/test_slices.py` (sdk-usda-esr, sdk-usda-psd) — sdk-usda-psd's
    `test_every_slice_is_exported_as_a_tool` and the assertions of the re-export in
    sdk-usda-esr's `test_every_slice_is_exported` leave — the family check holds the re-export
    and the tools of every task (ADR-0063, decision 8).
    `tests/test_org_lock.py` (sdk-cashctrl) — the assertions of core's answer to a refused
    argument in `test_the_bound_read_server_reaches_the_bound_organisation_only` leave, and
    those of the source's own refusal stay — core's adapters answer the same for every source
    (ADR-0063, decision 8).
    `tests/test_errors.py` (sdk-cashctrl) — the assertions of `status_for` and `error_to_text`
    in `test_a_rejection_is_an_invalid_request_for_both_adapters` leave, and the one that
    `RequestRejected` is an `InvalidRequestError` stays — core's adapters answer an
    `InvalidRequestError` the same for every source (ADR-0063, decision 8).
    `tests/test_account_lock.py` (sdk-google-mail) — the assertions of core's answer to a refused
    argument in `test_the_bound_read_server_answers_for_the_bound_account_only` leave, and those
    of the source's own refusal stay — core's adapters answer the same for every source
    (ADR-0063, decision 8).
- Each of core's refusals before a request says `Nothing was sent.` after its first sentence:
  `UnknownCode`, the check's refusal of a value of the other type, the refusal of a bad `dest`
  and that of an unknown tenant, while `names_codes`, which checks after the call, says that
  upstream was asked. `check(param, value)` takes one code or a list of codes and refuses the
  first code that it refuses and an empty list, and `check_dest(dest, *, source=None)`,
  exported from `xippios.core`, is the check of a download's `dest` that a task calls before
  its first request. `QueryTooLarge` loses `bound` with its form for a size read from the
  arguments, `closest` loses `cutoff`, and `PackagedCodes` loses `name`, `fold_case`, `source`,
  `names` and the `in` test, which no caller read.
  (ADR-0045, ADR-0053, §5, https://github.com/xippios/sdk-core/issues/481)
  - Hand-apply: `src/xippios/<source>/params.py` (sdk-comtrade, sdk-usda-esr, sdk-usda-gats,
    sdk-usda-nass, sdk-usda-psd) — each refusal that a validator makes before a request says
    `Nothing was sent.` after its first sentence, 12, 4, 10, 2 and 7 raise sites at their
    `main`, an `UnknownCode` among them saying it by itself, and sdk-comtrade's `_check_list`
    (`:222-243`) and `_check_areas` (`:341-348`) become one call of `check` with the list,
    whose refusal of an empty list replaces the module's own — conventions §5 ask the sentence
    of a refusal of the call as given, and core gives no helper for it.
    `src/xippios/<source>/tasks.py` (sdk-cashctrl, sdk-eurostat, sdk-faostat, sdk-google-mail,
    sdk-usda-esmis, sdk-usda-esr, sdk-usda-gats, sdk-usda-nass, sdk-usda-psd, sdk-usda-wasde) —
    each refusal before the task's first request says the sentence the same way, 5, 11, 8, 3,
    9, 5, 5, 6, 6 and 4 raise sites, and a refusal after a request words what was sent itself,
    as sdk-cashctrl's `_report_refusal` after the report tree is read and sdk-usda-nass's split
    of `year__GE` alone after its count do. sdk-usda-gats's `_un_ranked` (`:1355-1402`) asks
    for the UN release list before it raises the `UnknownCode` that its check built, so it
    checks first or words that refusal itself. The loops over codes become one call of `check`
    with the list, each with its refusal of an empty list: sdk-eurostat's `_checked`
    (`:1096-1099`) and `_production` (`:1146-1147`), sdk-faostat's `_check_codes`
    (`:253-271`) and sdk-usda-psd's `_attribute_ids` (`:444-457`). sdk-faostat's `_target`
    (`:623-637`) and sdk-usda-esmis's (`:340-344`) give way to `check_dest`, the latter keeping
    its refusal of no `dest` at all — one check of a list and of a `dest` in core, one wording.
    `src/xippios/cashctrl/api/_download.py` (sdk-cashctrl) — its `check_dest` (`:90-105`) gives
    way to core's `check_dest(dest, source=SOURCE)`, which `tasks.py` calls at `:2143`,
    `:2208` and `:2253` and `api/__init__.py` exports — core's says that nothing was sent, and
    `tests/test_downloads.py` matches the first sentence alone, so no test breaks.
    `src/xippios/<source>/tasks_write.py` (sdk-cashctrl, sdk-google-mail) — each refusal before
    a request says the sentence, 2 raise sites in sdk-cashctrl's and 6 through sdk-google-mail's
    `_refuse`, while sdk-cashctrl's six refusals after a read keep their words — no test breaks.
    `src/xippios/cashctrl/api/_form.py` (sdk-cashctrl) — `custom_xml` says the sentence, and
    `_number`, which refuses before a create and after the record's read for an update, says
    what was sent in each case — no test breaks.
    `src/xippios/google/mail/_compose.py` (sdk-google-mail) — its `_refuse` (`:72-73`) adds the
    sentence to its eight refusals — no test breaks.
    `src/xippios/x/api/_query.py` (sdk-x) — its `_refuse` (`:24-25`) adds the sentence to its
    thirteen refusals — no test breaks.
    `src/xippios/comtrade/tasks.py` (sdk-comtrade) — `_bounded` (`:137`), the one caller of a
    size read from the arguments, leaves with the four tasks that the boundary of a source
    package takes out — `QueryTooLarge` has no `bound`, and `tests/test_tasks.py` loses its
    assertions of `.bound` at `:318`, `:2482` and `:3324`.
    `tests/test_tasks.py` (sdk-comtrade, sdk-eurostat, sdk-usda-esmis, sdk-usda-wasde) — each
    pin of a refusal across the end of its first sentence takes `Nothing was sent.` there:
    sdk-comtrade's constants `REFUSED_756` and `REFUSED_C16` with the 13 tests that compare
    them, sdk-eurostat's five refusals of a code and its two pairs of `dest` messages in
    `test_download_dataset_refuses_a_directory_or_a_missing_one` and
    `test_download_trade_refuses_a_directory_or_a_missing_one`, sdk-usda-wasde's
    `test_get_table_refuses_a_page_list_tables_lacks` and
    `test_get_balance_sheet_refuses_a_near_miss_naming_the_closest`, and sdk-usda-esmis's
    `test_a_bad_dest_is_refused_before_any_request` and
    `test_a_bad_dest_is_refused_as_core_refuses_it` — each fails on the message.
    `tests/test_params.py` (sdk-usda-esr, sdk-usda-gats, sdk-usda-psd) — the same pins:
    sdk-usda-esr's `test_the_recorded_unknown_commodity_is_refused_naming_the_nearest`,
    sdk-usda-gats's `test_an_unknown_customs_district_names_the_nearest_ids` and
    `test_a_full_hs6_code_the_list_lacks_names_the_codes_sharing_its_digits`, and
    sdk-usda-psd's `test_unknown_commodity_code_names_the_closest`,
    `test_unknown_attribute_id_names_the_closest`,
    `test_an_unknown_code_without_a_close_match_still_reads_as_sentences` and
    `test_the_world_region_is_refused_with_a_hint` — each fails on the message.
- `record` and `send_once` of `xippios.core.testing` are the sync functions under their plain
  names, and `record_sync`, `send_once_sync`, `record_task`, `record_task_sync`, `array_key=`
  and `mount_fixture` leave with the client's collector. A caller on an event loop awaits
  `record.async_fn` or `send_once.async_fn`, a task of several requests is recorded by its
  source's own capture, `max_bytes=` cuts a JSON array alone and `replay` loads and mounts a
  fixture. `Scrub` replaces and verifies each secret percent-encoded and behind a JSON escape
  too, so a recording names a value once and none of its encoded forms.
  (ADR-0066, §10, https://github.com/xippios/sdk-core/issues/483)
  - Hand-apply: `scripts/record_fixture.py` (sdk-cashctrl) — `TenantScrub` takes no secrets,
    its patterns of them plain or percent-encoded at `:915-917` and the two places that read
    them leave while its host and subdomain patterns stay, and the sends that the note of
    `delete_json` ports await `send_once.async_fn` — core's `Scrub` replaces and verifies a
    secret's encoded forms itself, and the sync `send_once` refuses core's own loop, on which
    `exchange_async` runs through `sync`.
    `scripts/record_fixture.py` (sdk-google-mail) — its own capture of a task stays,
    `recording_client` with its `keep`, `task_exchanges_async` and the loop of `record_task`
    that numbers, builds and writes the fixtures, where its port to core 0.4.1 called
    `record_task_sync`, and `forms_of` with `_secret_pattern` (`:694-701`) leave, so
    `rewrite` replaces the secrets no more — `record_task` and the collector go back to it,
    and `Scrub` takes the encoded forms.
    `tests/test_record_fixture.py` (sdk-cashctrl, sdk-google-mail) — sdk-cashctrl's
    `test_secrets_are_redacted_plain_and_percent_encoded` (`:2292`) keeps its assertions
    with the step given no secrets, which core's scrub now meets alone, and its
    `test_a_percent_encoded_key_is_redacted_and_goes_to_review` (`:2259`) asserts the key
    `REDACTED` in the body and the `X-Echo` header by core's scrub and drops its exit status
    1 and its review line, since the step finds no key left to replace. sdk-google-mail's
    `test_forms_of_a_secret_cover_the_encodings` (`:127`) leaves with `forms_of`, and its
    `test_core_alone_leaves_the_encoded_refresh_token_which_the_check_refuses` (`:99`)
    asserts that core alone redacts the refresh token's `%2F` form, `check` finding no leak —
    each fails as it stands once core's scrub takes the encoded forms and the patterns leave.
    `scripts/record_fixture.py` (sdk-x) — its port to core's frame records through
    `record(client, path, fixture, ...)`, the sync function, and imports no `record_sync` —
    `record_sync` leaves, so the script fails at the import, and its tests with it.
    `scripts/cut_sample.py` (sdk-usda-wasde) — the download's one request in the async
    `fetch` awaits `send_once.async_fn`, as the note of `delete_json` has it — `fetch` runs
    on core's loop through `sync`, where the sync `send_once` raises `RuntimeError`.
    `CLAUDE.md` (sdk-faostat) — a recording names the user name and the password once each in
    `Scrub(secrets=[...])`, without their `quote` and `quote_plus` forms (`:252-254`) —
    `Scrub` replaces and verifies those forms itself.
- `xippios.core.data_gov` leaves core for the shared package `sdk-usda-fas` of the sources
  behind api.data.gov, import `xippios.usda.fas`, with its public names `Gateway`,
  `API_KEY_ENV`, `NoDataForYear` and `REMAINING_HEADER`, and its tests, and the refusal of a
  spent quota before sending says "quota" with the policy's `source` for every policy.
  `fetch_periods` takes a source's own error for a period without data in its `skip`.
  (ADR-0065, ADR-0032, §7, https://github.com/xippios/sdk-core/issues/485)
  - Hand-apply: `src/xippios/usda/psd/_client.py` (sdk-usda-psd) — line 31 imports `API_KEY_ENV`
    and `Gateway` from `xippios.usda.fas`, by the names that its first release exports, and the
    module docstring (lines 7 to 16) names that module in place of `xippios.core.data_gov` —
    every test that imports `_client.py` fails at the import until the port stands.
    `src/xippios/usda/esr/_client.py` (sdk-usda-esr) — line 33 likewise, and the module
    docstring (lines 6 to 18) — every test that imports `_client.py` fails at the import until
    the port stands.
    `src/xippios/usda/gats/_client.py` (sdk-usda-gats) — line 47 likewise, and the module
    docstring (lines 6 to 15) — every test that imports `_client.py` fails at the import until
    the port stands.
    `src/xippios/usda/psd/tasks.py` (sdk-usda-psd) — line 52 imports `NoDataForYear` from
    `xippios.usda.fas` — every test that imports `tasks.py` fails at the import until it does.
    `src/xippios/usda/esr/tasks.py` (sdk-usda-esr) — line 94 likewise — every test that imports
    `tasks.py` fails at the import until it does.
    `pyproject.toml` (sdk-usda-psd, sdk-usda-esr, sdk-usda-gats) — declares `xippios-usda-fas`
    with one minor through the template's answer `source_dependencies`, since the template
    renders the file, and `known-third-party` (line 82) names `xippios.usda.fas` beside
    `xippios.core` where the render does not — every import of the shared package fails
    without the dependency, and ruff sorts it as the source's own without the second.
    `tests/test_client.py` (sdk-usda-psd, sdk-usda-esr, sdk-usda-gats) — the import of
    `xippios.core.data_gov` (lines 31, 32 and 32) names `xippios.usda.fas`, the module
    docstring (sdk-usda-psd lines 7 to 9, sdk-usda-esr 8 to 10, sdk-usda-gats 8 and 9) calls
    the gateway the shared package's, tested there, in place of core's, and six tests leave,
    `test_invalid_key_is_an_auth_error_naming_the_code_and_the_variable`,
    `test_every_documented_key_code_is_an_auth_error`,
    `test_a_403_without_a_gateway_code_falls_through_to_core`,
    `test_the_gateway_not_found_is_a_not_found_error`, `test_other_statuses_fall_through_to_core`
    and `test_core_retries_a_429_only_within_its_backoff`, and the shared package's tests cover
    them, two under the same names, while `test_the_client_is_wired_for_the_gateway` stays,
    since it reads the source's own `_client.py`, and a test that stays reads the refusal before
    sending as core words it, `quota spent (`, in place of
    `api.data.gov quota of the key in DATA_GOV_API_KEY spent` (sdk-usda-psd lines 298 and 299,
    sdk-usda-esr 418 and 419, sdk-usda-gats 297 to 300) — the file fails at the import until it
    names `xippios.usda.fas`, and core's subject of the quota left with the gateway.
    `tests/test_tasks.py` (sdk-usda-psd, sdk-usda-esr) — imports `NoDataForYear` from
    `xippios.usda.fas` (lines 15 and 16) — the file fails at the import until it does.
    `tests/test_slices.py` (sdk-usda-psd, sdk-usda-esr) — imports `NoDataForYear` from
    `xippios.usda.fas` (lines 30 and 31) — the file fails at the import until it does.
    `tests/test_live.py` (sdk-usda-psd, sdk-usda-esr, sdk-usda-gats) — imports `Gateway` from
    `xippios.usda.fas` (lines 25, 26 and 40) — the live suite fails at the import, and no
    offline test does.
    `CLAUDE.md` (sdk-usda-psd, sdk-usda-esr, sdk-usda-gats) — the rows Credentials and Rate
    limit (lines 16 and 17), the layout's entry of `_client.py` (sdk-usda-psd 30 to 32,
    sdk-usda-gats 31 to 33), the paragraph on the gateway (sdk-usda-esr 23 to 29) and the facts
    of the empty 404 (sdk-usda-psd 218 and 219, sdk-usda-esr 64) name `xippios.usda.fas` in place
    of `xippios.core.data_gov`, and one line names the dependency and what the source takes from
    it, as ADR-0021, decision 6, asks — no test breaks, and the review holds it.
    `README.md` (sdk-usda-psd, sdk-usda-esr, sdk-usda-gats) — one line names `xippios-usda-fas`
    and what the source takes from it, as ADR-0021, decision 6, asks — no test breaks, and the
    review holds it.
- One entry runs a source's MCP server: `main(build, *, tenants=None, check=None, argv=None)`
  takes the package's `build`, reads the option hooks from the tool set that it returns, builds
  the server that it runs and binds a tenant where `tenants` is given, and `serve_tenants`
  leaves. Core builds the tool set from the tasks module with `ToolSet.from_tasks`, which
  reads `MCP_CAPS`, `MCP_INSTRUCTIONS`, `MCP_BOUND_INSTRUCTIONS`, `mcp_add_options`,
  `mcp_apply_options` and `MCP_LOOPBACK_ONLY`, so a rendered `mcp.py` holds no line that a
  source edits. `apply_options` takes the parsed options alone and returns nothing, the noun
  of a tenant goes from `TenantLock` to `Tenants(noun=)`, both servers of a source are named
  `xippios-<source>`, and `build_parser(server=)`, the three wordings of the help of
  `--allow-remote` and the entry `ResultCap` of `xippios.core.mcp`, which no source imports
  from there, leave. (ADR-0063, ADR-0036, §4, §8,
  https://github.com/xippios/sdk-core/issues/476)
  - Hand-apply: `src/xippios/<package>/tasks.py` (every source) — `MCP_INSTRUCTIONS` holds the text
    that `mcp.py` held as `INSTRUCTIONS`, sdk-cashctrl's and
    sdk-google-mail's `MCP_BOUND_INSTRUCTIONS` the text it held as `BOUND_INSTRUCTIONS`,
    sdk-google-mail's `MCP_LOOPBACK_ONLY = True` the read server's hold to loopback, and
    sdk-usda-gats's and sdk-usda-nass's `mcp_apply_options(namespace: argparse.Namespace) -> None`
    takes no `server`, returns nothing and imports no `MCPServer` — the rendered `mcp.py` builds
    its tool set with `ToolSet.from_tasks`, which reads these declarations from the tasks module,
    and `main` and a host call the hook with the parsed options alone (ADR-0063, decision 7).
    `src/xippios/<package>/tasks_write.py` (sdk-cashctrl, sdk-google-mail) — `MCP_INSTRUCTIONS`
    and `MCP_BOUND_INSTRUCTIONS` hold the texts of `mcp_write.py` — the rendered `mcp_write.py`
    reads them from the write tasks module (ADR-0063, decision 7).
    `src/xippios/<package>/_client.py` (sdk-cashctrl, sdk-google-mail) — sdk-cashctrl's `TENANTS =
    Tenants(..., noun="organisation")`, and the docstrings of sdk-cashctrl's `check_org` and
    sdk-google-mail's `check_account` say that core's `main` calls the check
    after `TENANTS.require`, in place of `serve_tenants` — the noun is the registry's and neither
    the entry nor a lock takes one, `serve_tenants` left core, and the template's update
    skips `_client.py` (ADR-0063, decision 7).
    `README.md` (sdk-usda-gats) — a host applies the hooks
    as `tools.apply_options(tools.option_defaults())` — the hook takes no server (ADR-0063,
    decision 7).
    `CLAUDE.md` (sdk-cashctrl, sdk-google-mail) — the lines that name `serve_tenants`,
    sdk-cashctrl's 47 and sdk-google-mail's 69, 71 and 363, name core's `main`, which binds a
    server to one tenant given `tenants=TENANTS` — `serve_tenants` left core, and the template's
    update skips `CLAUDE.md`, so no update rewrites the lines and no test breaks for them
    (ADR-0063, decision 7).
    `tests/test_org_lock.py` (sdk-cashctrl) — `LOCK = TenantLock(TENANTS, DEMO)`,
    and `test_both_entry_points_bind_to_the_org` reads `MCP_INSTRUCTIONS`
    and `MCP_BOUND_INSTRUCTIONS` from `tasks` and `tasks_write` in place of `module.INSTRUCTIONS`
    and `module.BOUND_INSTRUCTIONS` — a lock given `noun` fails with a `TypeError`, and the server
    modules hold no text (ADR-0063, decision 7).
    `tests/test_entry_points.py` (sdk-cashctrl) — `test_the_server_names_stay`
    expects `mcp_write.server.name == "xippios-cashctrl"` — the write server takes its slug's name
    (ADR-0063, decision 7).
    `tests/test_account_lock.py` (sdk-google-mail) — `test_both_entry_points_bind_to_the_account`
    reads `MCP_BOUND_INSTRUCTIONS` from `tasks` and `tasks_write` in place
    of `module.BOUND_INSTRUCTIONS` — the server modules hold no text (ADR-0063, decision 7).
    `tests/test_contract.py` (sdk-google-mail, sdk-faostat, sdk-x)
    — `test_build_is_the_tool_set_the_entry_point_serves` compares `tools.instructions` with the
    tasks module's `MCP_INSTRUCTIONS`, and sdk-faostat's and
    sdk-x's `test_the_entry_point_help_says_allow_remote_changes_nothing_here` asserts no help
    of `--allow-remote` — `mcp.INSTRUCTIONS` leaves, and the help is one sentence for every server,
    a test of core's own answer that ADR-0063, decision 8, takes out of a source's tests (ADR-0063,
    decision 7).
    `tests/test_tasks.py` (sdk-comtrade, sdk-usda-esr, sdk-usda-gats, sdk-usda-nass, sdk-usda-psd,
    sdk-usda-wasde) — sdk-usda-esr's and
    sdk-usda-psd's `test_build_returns_the_tool_set_the_entry_point_serves` and sdk-usda-gats's and
    sdk-usda-nass's `test_the_package_contract_for_a_host` compare `tools.instructions`
    with `tasks.MCP_INSTRUCTIONS`, sdk-usda-gats's and
    sdk-usda-nass's `test_a_host_applies_the_options_as_the_entry_point_does`
    calls `tools.apply_options(tools.option_defaults())`, their tests of the hook
    call `tasks.mcp_apply_options(namespace)` and compare no server
    (`test_the_mcp_server_refuses_a_series_beyond_its_ceiling_before_any_request`
    and `test_the_python_api_spans_60_months` of
    sdk-usda-gats, `test_the_hooks_apply_the_option_through_cores_parser`
    and `test_the_mcp_server_refuses_a_split_beyond_its_ceiling_before_any_call` of sdk-usda-nass),
    their `test_the_entry_point_applies_series_months_or_exits_with_status_2`
    and `test_the_entry_point_applies_split_years_or_exits_with_status_2` patch `MCPServer.run` on
    the class and call `main(build, argv=[...])`,
    and `test_the_entry_point_names_itself_in_its_usage_and_errors` of sdk-comtrade and
    sdk-usda-nass, `test_the_entry_point_names_itself` of
    sdk-usda-esr, `test_the_entry_point_names_itself_in_its_usage_help_and_errors` of sdk-usda-gats
    and `test_allow_remote_changes_nothing_on_this_read_server` of sdk-usda-wasde assert no help
    of `--allow-remote` — `mcp.INSTRUCTIONS` leaves, the hook takes no server, `main` builds the
    server that it runs, so a patch of the module's `server` no longer stops it and those tests
    would serve over stdio, and the help is one sentence for every server, a test of core's own
    answer that ADR-0063, decision 8, takes out of a source's tests (ADR-0063, decision 7).
- A name that a query `KeyAuth` sends its key under is a credential of its source alone, and
  a name that a source declares data is data of that source alone, so one source's key name
  no longer turns another source's data into `REDACTED` in a host that loads both.
  `KeyAuth(location="query")` takes `source=`, `register_data_name` and
  `register_credential_name` take `source=` by keyword, `ResultMeta` reads its own source's
  names, and a testing helper that is given no source reads those of every source.
  (ADR-0040, §4, https://github.com/xippios/sdk-core/issues/485)
  - Hand-apply: `src/xippios/x/_client.py` (sdk-x) — at `:59-60`,
    `register_data_name("next_token")` and `register_data_name("pagination_token")` take
    `source=SOURCE` — the registry is kept for each source, and until it stands every test
    fails at the import of `_client.py`.
- `AsyncClient.delete_json` and the switch `raise_on_error` of `request` leave, so the client
  raises every error answer through `classify` and the taxonomy. A DELETE goes through
  `request("DELETE", path)`, and a script or a live test that needs an error answer as it
  came takes `xippios.core.testing.send_once`, which sends once and returns any status.
  (ADR-0037, §6, https://github.com/xippios/sdk-core/issues/473)
  - Hand-apply: `src/xippios/google/mail/api/drafts_delete.py` (sdk-google-mail) — at
    `:33`, `await client.delete_json(...)` becomes `await client.request("DELETE", ...)`,
    and the docstring at `:24` says so — `delete_json` leaves, and until it stands every
    test of `delete_draft` fails at the call.
    `scripts/record_fixture.py` (sdk-cashctrl) — at `:493-499`, `:500` and `:552-553`,
    `client.request(..., raise_on_error=False)` becomes `await send_once.async_fn(client,
    path, method=..., ...)` of `xippios.core.testing`, and the docstring at `:116` says so —
    `tests/test_record_fixture.py` fails at the keyword, and mypy over `scripts/` too.
    `tests/test_live.py` (sdk-cashctrl) — at `:152` and `:960-961`,
    `client.request("GET", ..., raise_on_error=False)` becomes
    `await send_once.async_fn(client, ...)` — mypy fails at the keyword, and the live tests
    at their call.
    `scripts/record_fixture.py` (sdk-google-mail) — at `:967-974` and `:981-987`,
    `client.request(..., raise_on_error=False)` becomes `await send_once.async_fn(client,
    ...)`, the token exchange keeping `auth=None` — `tests/test_record_fixture.py` fails
    at the keyword, and mypy over `scripts/` too.
    `scripts/cut_sample.py` (sdk-usda-wasde) — at `:249`, `client.request("GET",
    chosen.url, raise_on_error=False)` becomes `await send_once.async_fn(client, chosen.url,
    max_read_bytes=None)` where a report may pass 32 MiB — mypy over `scripts/` fails at
    the keyword.
    `scripts/record_fixture.py` (sdk-x) — at `:624`, `client.request("GET", path,
    params=params, raise_on_error=False)` becomes `await send_once.async_fn(client, path,
    params=params)` — `tests/test_record_fixture.py` fails at the keyword, and mypy over
    `scripts/` too.
- `get_answer` is the client's one reader of JSON, and `get_json` leaves `AsyncClient`. A
  wrapper reads `answer.payload` and hands `answer.retrieved_at` to its task's `ResultMeta`,
  since `retrieved_at` is the client's fact for every answer and the oldest one where a task
  assembles several. `get_answer` alone stores an answer, so a client with a cache now keeps
  the answers of every path its lifetimes name.
  (ADR-0037, §4, §6, https://github.com/xippios/sdk-core/issues/479)
  - Hand-apply: `src/xippios/cashctrl/api/account_category_list.py` (sdk-cashctrl) — at
    `:25`, `raw = await client_for(org).get_json(...)` becomes `answer = await
    client_for(org).get_answer(...)`, the wrapper reading `answer.payload` and returning
    `answer.retrieved_at` with its value for the task's `ResultMeta` (§4) — `get_json`
    leaves, and until it stands every test of the wrapper fails at the call, as do the
    other 24 wrappers of `src/xippios/cashctrl/api/` below.
    `src/xippios/cashctrl/api/account_costcenter_list.py` — at `:92`, the same — the same.
    `src/xippios/cashctrl/api/account_list.py` — at `:92`, the same — the same.
    `src/xippios/cashctrl/api/account_read.py` — at `:26`, the same — the same.
    `src/xippios/cashctrl/api/currency_list.py` — at `:21`, the same — the same.
    `src/xippios/cashctrl/api/customfield_list.py` — at `:35`, the same — the same.
    `src/xippios/cashctrl/api/fiscalperiod_list.py` — at `:21`, the same — the same.
    `src/xippios/cashctrl/api/fiscalperiod_read.py` — at `:34`, the same — the same.
    `src/xippios/cashctrl/api/history_list.py` — at `:91`, the same — the same.
    `src/xippios/cashctrl/api/journal_list.py` — at `:142`, the same — the same.
    `src/xippios/cashctrl/api/journal_read.py` — at `:27`, the same — the same.
    `src/xippios/cashctrl/api/location_list.py` — at `:23`, the same — the same.
    `src/xippios/cashctrl/api/order_bookentry_list.py` — at `:26`, the same — the same.
    `src/xippios/cashctrl/api/order_bookentry_read.py` — at `:30`, the same — the same.
    `src/xippios/cashctrl/api/order_category_list.py` — at `:42`, the same — the same.
    `src/xippios/cashctrl/api/order_document_read.py` — at `:29`, the same — the same.
    `src/xippios/cashctrl/api/order_list.py` — at `:135`, the same — the same.
    `src/xippios/cashctrl/api/order_read.py` — at `:28`, the same — the same.
    `src/xippios/cashctrl/api/person_category_list.py` — at `:24`, the same — the same.
    `src/xippios/cashctrl/api/person_list.py` — at `:135`, the same — the same.
    `src/xippios/cashctrl/api/person_read.py` — at `:28`, the same — the same.
    `src/xippios/cashctrl/api/person_title_list.py` — at `:23`, the same — the same.
    `src/xippios/cashctrl/api/report_element_data.py` — at `:81`, the same — the same.
    `src/xippios/cashctrl/api/report_tree.py` — at `:24`, the same — the same.
    `src/xippios/cashctrl/api/tax_list.py` — at `:21`, the same — the same.
    `src/xippios/cashctrl/tasks.py` (sdk-cashctrl) — at `:243-263`, `_meta` takes the
    wrappers' `retrieved_at` for every answer, not for a download's alone — a task's
    `meta.retrieved_at` is the client's fact (§4), which no test asserts yet.
    `tests/test_errors.py` (sdk-cashctrl) — at `:418`, `:566`, `:575` and `:584`,
    `.get_json(path)` becomes `.get_answer(path)` — the tests fail at `get_json`.
    `tests/test_record_fixture.py` (sdk-cashctrl) — at `:2252`,
    `recorder.sync(AsyncClient(config).get_json)` takes `get_answer` and reads `.payload`
    — the test fails at `get_json`.
    `src/xippios/comtrade/api/get.py` (sdk-comtrade) — at `:89` and `:148-150`, `raw =
    await client.get_json(...)` becomes `answer = await client.get_answer(...)`, the
    wrapper reading `answer.payload` and returning `answer.retrieved_at` for the task's
    `ResultMeta` (§4) — `get_json` leaves, and until it stands every test of the wrapper
    fails at the call, as do the seven wrappers below.
    `src/xippios/comtrade/api/get_bilateral_data.py` — at `:79-90`, the same — the same.
    `src/xippios/comtrade/api/get_comtrade_releases.py` — at `:35`, the same, `auth=None`
    kept — the same.
    `src/xippios/comtrade/api/get_da.py` — at `:62-71`, the same — the same.
    `src/xippios/comtrade/api/get_live_update.py` — at `:24`, the same — the same.
    `src/xippios/comtrade/api/get_metadata.py` — at `:46-49`, the same — the same.
    `src/xippios/comtrade/api/get_trade_balance.py` — at `:88`, the same — the same.
    `src/xippios/comtrade/api/get_world_share.py` — at `:72-76`, the same, `auth=None`
    kept — the same.
    `src/xippios/comtrade/tasks.py` (sdk-comtrade) — at `:131`, `:408`, `:447`, `:464`,
    `:570`, `:667`, `:695`, `:747` and `:1066`, each `ResultMeta` takes the wrapper's
    `retrieved_at` — a task's `meta.retrieved_at` is the client's fact (§4).
    `tests/test_tasks.py` (sdk-comtrade) — at `:1129-1131` and `:1274-1276`,
    `once.get_json(...)` and `client.get_json(...)` become `get_answer(...)` — the two
    tests fail at `get_json`.
    `src/xippios/google/mail/api/get_profile.py` (sdk-google-mail) — at `:27`,
    `client.get_json(...)` becomes `client.get_answer(...)`, the wrapper reading
    `answer.payload` and returning `answer.retrieved_at` for the task's `ResultMeta` (§4)
    — `get_json` leaves, and until it stands every test of the wrapper fails at the call,
    as do the five wrappers below.
    `src/xippios/google/mail/api/labels_list.py` — at `:26`, the same — the same.
    `src/xippios/google/mail/api/messages_attachments_get.py` — at `:43`, the same — the
    same.
    `src/xippios/google/mail/api/messages_get.py` — at `:55`, the same — the same.
    `src/xippios/google/mail/api/messages_list.py` — at `:54`, the same — the same.
    `src/xippios/google/mail/api/threads_get.py` — at `:51`, the same — the same.
    `src/xippios/google/mail/tasks.py` (sdk-google-mail) — at `:93-100`, `_meta` takes the
    wrappers' `retrieved_at` — a task's `meta.retrieved_at` is the client's fact (§4),
    and `tests/test_tasks.py:134-146` then compares it with the answer's time.
    `tests/test_tasks.py` (sdk-google-mail) — at `:246`, `client.get_json("messages",
    ...)` becomes `get_answer` with `.payload` — the test fails at `get_json`.
    `src/xippios/usda/esmis/api/agency_find_all.py` (sdk-usda-esmis) — at `:26`, `raw =
    await client.get_json(...)` becomes `answer = await client.get_answer(...)`, the
    wrapper reading `answer.payload` and returning `answer.retrieved_at` for the task's
    `ResultMeta` (§4) — `get_json` leaves, and until it stands every test of the wrapper
    fails at the call, as do the eleven wrappers below.
    `src/xippios/usda/esmis/api/agency_find_by_acronym.py` — at `:36`, the same — the same.
    `src/xippios/usda/esmis/api/agency_find_by_id.py` — at `:35`, the same — the same.
    `src/xippios/usda/esmis/api/publication_find_all.py` — at `:31`, the same — the same.
    `src/xippios/usda/esmis/api/publication_find_by_agency.py` — at `:37`, the same — the
    same.
    `src/xippios/usda/esmis/api/publication_find_by_id.py` — at `:36`, the same — the same.
    `src/xippios/usda/esmis/api/publication_find_by_identifier.py` — at `:45`, the same —
    the same.
    `src/xippios/usda/esmis/api/publication_search.py` — at `:36`, the same — the same.
    `src/xippios/usda/esmis/api/release_find_all.py` — at `:29`, the same — the same.
    `src/xippios/usda/esmis/api/release_find_by_id.py` — at `:34`, the same — the same.
    `src/xippios/usda/esmis/api/release_find_by_identifier.py` — at `:49`, the same — the
    same.
    `src/xippios/usda/esmis/api/release_find_by_pub_id.py` — at `:39`, the same — the same.
    `src/xippios/usda/esmis/tasks.py` (sdk-usda-esmis) — at `:355`, `:385`, `:467`, `:477`,
    `:505`, `:574` and `:669`, each `ResultMeta` takes the wrapper's `retrieved_at` — a
    task's `meta.retrieved_at` is the client's fact (§4).
    `src/xippios/usda/esr/api/get_commodities.py` (sdk-usda-esr) — at `:29`,
    `client.get_json(...)` becomes `client.get_answer(...)`, the wrapper reading
    `answer.payload` and returning `answer.retrieved_at` for the task's `ResultMeta` (§4)
    — `get_json` leaves, and until it stands every test of the wrapper fails at the call,
    as do the six wrappers below. The answers then reach the cache that the source's
    adoption gives its client (ADR-0061, decision 11).
    `src/xippios/usda/esr/api/get_all_countries_data.py` — at `:48`, the same — the same.
    `src/xippios/usda/esr/api/get_countries.py` — at `:30`, the same — the same.
    `src/xippios/usda/esr/api/get_country_data.py` — at `:52`, the same — the same.
    `src/xippios/usda/esr/api/get_data_release_info.py` — at `:32`, the same — the same.
    `src/xippios/usda/esr/api/get_regions.py` — at `:30`, the same — the same.
    `src/xippios/usda/esr/api/get_units_of_measure.py` — at `:31`, the same — the same.
    `src/xippios/usda/esr/tasks.py` (sdk-usda-esr) — at `:298`, `:369`, `:422`, `:516`,
    `:579` and `:701`, each `ResultMeta` takes the wrapper's `retrieved_at` — a task's
    `meta.retrieved_at` is the client's fact (§4).
    `tests/test_client.py` (sdk-usda-esr) — at `:217`, `:304` and `:455`, `get_json(...)`
    becomes `get_answer(...)` with `.payload` where its value is compared — the three tests
    fail at `get_json`.
    `src/xippios/usda/gats/api/get_census_exports.py` (sdk-usda-gats) — at `:50`,
    `client.get_json(...)` becomes `client.get_answer(...)`, the wrapper reading
    `answer.payload` and returning `answer.retrieved_at` for the task's `ResultMeta` (§4)
    — `get_json` leaves, and until it stands every test of the wrapper fails at the call,
    as do the thirteen wrappers below.
    `src/xippios/usda/gats/api/get_census_import.py` — at `:46`, the same — the same.
    `src/xippios/usda/gats/api/get_census_re_exports.py` — at `:48`, the same — the same.
    `src/xippios/usda/gats/api/get_countries.py` — at `:34`, the same — the same.
    `src/xippios/usda/gats/api/get_customs_districts.py` — at `:36`, the same — the same.
    `src/xippios/usda/gats/api/get_customs_districts_exports.py` — at `:51`, the same —
    the same.
    `src/xippios/usda/gats/api/get_customs_districts_imports.py` — at `:50`, the same —
    the same.
    `src/xippios/usda/gats/api/get_customs_districts_re_exports.py` — at `:53`, the same —
    the same.
    `src/xippios/usda/gats/api/get_hs6_commodities.py` — at `:35`, the same — the same.
    `src/xippios/usda/gats/api/get_regions.py` — at `:32`, the same — the same.
    `src/xippios/usda/gats/api/get_un_trade_exports.py` — at `:56`, the same — the same.
    `src/xippios/usda/gats/api/get_un_trade_imports.py` — at `:52`, the same — the same.
    `src/xippios/usda/gats/api/get_un_trade_re_exports.py` — at `:52`, the same — the
    same.
    `src/xippios/usda/gats/api/get_units_of_measure.py` — at `:35`, the same — the same.
    `src/xippios/usda/gats/tasks.py` (sdk-usda-gats) — at `:605`, `:1050` and `:1540`, the
    data tasks' `ResultMeta` takes the wrapper's `retrieved_at` beside `published_at` — a
    task's `meta.retrieved_at` is the client's fact (§4).
    `tests/test_client.py` (sdk-usda-gats) — at `:208`, `:231`, `:341` and `:601`,
    `get_json(...)` becomes `get_answer(...)` — the four tests fail at `get_json`.
    `src/xippios/usda/nass/api/api_get.py` (sdk-usda-nass) — at `:28`, `client.get_json(...)`
    becomes `client.get_answer(...)`, the wrapper reading `answer.payload` and returning
    `answer.retrieved_at` for the task's `ResultMeta` (§4) — `get_json` leaves, and until
    it stands every test of the wrapper fails at the call.
    `src/xippios/usda/nass/api/get_counts.py` — at `:22`, the same — the same.
    `src/xippios/usda/nass/tasks.py` (sdk-usda-nass) — at `:202-203`, `_meta` takes the
    wrappers' `retrieved_at` — a task's `meta.retrieved_at` is the client's fact (§4).
    `src/xippios/usda/psd/api/get_commodities.py` (sdk-usda-psd) — at `:30`,
    `client.get_json(...)` becomes `client.get_answer(...)`, the wrapper reading
    `answer.payload` and returning `answer.retrieved_at` for the task's `ResultMeta` (§4)
    — `get_json` leaves, and until it stands every test of the wrapper fails at the call,
    as do the eight wrappers below.
    `src/xippios/usda/psd/api/get_commodity_attributes.py` — at `:30`, the same — the same.
    `src/xippios/usda/psd/api/get_commodity_data_by_year.py` — at `:40`, the same — the
    same.
    `src/xippios/usda/psd/api/get_countries.py` — at `:31`, the same — the same.
    `src/xippios/usda/psd/api/get_country_commodity_data_by_year.py` — at `:48`, the same
    — the same.
    `src/xippios/usda/psd/api/get_data_release_info.py` — at `:37`, the same — the same.
    `src/xippios/usda/psd/api/get_regions.py` — at `:30`, the same — the same.
    `src/xippios/usda/psd/api/get_units_of_measure.py` — at `:30`, the same — the same.
    `src/xippios/usda/psd/api/get_world_commodity_data_by_year.py` — at `:40`, the same —
    the same.
    `src/xippios/usda/psd/tasks.py` (sdk-usda-psd) — at `:211`, `:246`, `:300`, `:425`,
    `:547`, `:644` and `:703`, each `ResultMeta` takes the wrapper's `retrieved_at` — a
    task's `meta.retrieved_at` is the client's fact (§4).
    `tests/test_client.py` (sdk-usda-psd) — at `:156`, `:170` and `:353`, `get_json(...)`
    becomes `get_answer(...)` with `.payload` where its value is compared — the three tests
    fail at `get_json`.
    `src/xippios/x/api/get_lists_members.py` (sdk-x) — at `:79`, `raw = await
    client.get_json(...)` becomes `answer = await client.get_answer(...)`, the wrapper
    reading `answer.payload` and returning `answer.retrieved_at` for the task's
    `ResultMeta` (§4) — `get_json` leaves, and until it stands every test of the wrapper
    fails at the call, as do the eight wrappers below.
    `src/xippios/x/api/get_lists_posts.py` — at `:83`, the same — the same.
    `src/xippios/x/api/get_posts_by_ids.py` — at `:71`, the same — the same.
    `src/xippios/x/api/get_posts_counts_all.py` — at `:83`, the same — the same.
    `src/xippios/x/api/get_posts_counts_recent.py` — at `:81`, the same — the same.
    `src/xippios/x/api/get_usage.py` — at `:55`, the same — the same.
    `src/xippios/x/api/get_users_by_usernames.py` — at `:72`, the same — the same.
    `src/xippios/x/api/get_users_posts.py` — at `:91`, the same — the same.
    `src/xippios/x/api/search_posts_recent.py` — at `:130`, the same — the same.
    `src/xippios/x/tasks.py` (sdk-x) — at `:189-191`, `_meta` takes the wrappers'
    `retrieved_at` — a task's `meta.retrieved_at` is the client's fact (§4).
    `tests/test_client.py` (sdk-x) — at `:214`, `:232` and `:246`, `get_json(...)` becomes
    `get_answer(...)` — the three tests fail at `get_json`.
    `scripts/probe_accounts.py` (sdk-x) — at `:1181`, `partial(client.get_json,
    USAGE_PATH)` takes `get_answer` and reads `.payload` — mypy over `scripts/` fails at
    `get_json`, and the script at its call.
    `tests/test_live.py` (sdk-faostat, the one source whose live tests hold `retrieved_at` to
    their own window) — at `:99` and `:144`, `assert_time_between(meta.retrieved_at, before,
    after)`, and at `:237` the same of `result.meta.retrieved_at`, no longer hold the time to
    the test's own window and check it as the task dates it, the oldest of its reads, which the
    cache may have stored before the call, as an assertion that it equals the oldest read or a
    bound from the cache's lifetime before the call's start to the call's end — the run's
    cache can serve an answer that an earlier test stored, whose `retrieved_at` is the time it
    was stored, and the live test fails on it (§4, ADR-0037, decision 5).
- `QuotaPolicy(pause_cap=)` and its attribute leave, since no source passes or reads them. A
  request into a spent quota waits it out inside the call within 30 s, the default
  `backoff_max`, and is refused without sending beyond that, as before.
  (ADR-0037, §6, https://github.com/xippios/sdk-core/issues/475)
- `QuotaPolicy` reads no quota header unless the source names it, and its `window` is given:
  `limit_header` and `remaining_header` default to `None`, and `window` has no default. The
  three defaults were one gateway's values, and every source that builds a policy passes
  its own already.
  (ADR-0037, §6, https://github.com/xippios/sdk-core/issues/485)
- `MemoryCache(lifetimes=...)` keeps an answer for the seconds of the longest path prefix
  that its request's URL path starts with, `None` for the life of the process and `0` for
  nothing stored, and a path that no prefix matches is never stored. It takes the place of
  `ttl=` and of `ClientConfig.cache_filter`, which leave, and `MemoryCache()` keeps every
  path for 300 s. The cache drops an entry once its lifetime has passed and holds at most
  `max_bytes=` of bodies in all, 64 MiB by default, and a backend's `set` takes the request's
  `path=`, from which it reads the lifetime.
  (ADR-0040, §6, https://github.com/xippios/sdk-core/issues/479)
  - Hand-apply: `src/xippios/comtrade/_client.py` (sdk-comtrade) — at `:191-214`,
    `_reference_file` and `cache_filter=_reference_file` leave, and `MemoryCache(ttl=None,
    maxsize=64)` becomes `MemoryCache(lifetimes={_REFERENCE_FILES: None}, maxsize=64)`,
    the docstring at `:6` with it — `ClientConfig` takes no `cache_filter`, and until it
    stands every test fails at the import of `_client.py`.
    `tests/test_tasks.py` (sdk-comtrade) — at `:1505-1509`, the test asserts
    `config.cache.lifetimes == {"/files/v1/app/reference/": None}` in place of calling
    `config.cache_filter` — it fails at `cache_filter`.
    `src/xippios/usda/gats/_client.py` (sdk-usda-gats) — at `:125-144` and `:166-256`,
    `PathCaches`, its three `MemoryCache`s and `cache_filter` leave for one
    `MemoryCache(lifetimes=...)` that gives the four release-date paths and
    `COMMODITIES_PATH` their lifetimes, `RELEASE_DATES_TTL`, `UN_RELEASE_DATES_TTL` and
    `COMMODITIES_TTL`, and `ClientConfig` loses `cache_filter=` at `:275-287`, while
    `__all__` loses `PathCaches` and `cache_filter` at `:307` and `:310` — the cache of a
    path is the cache's own now, and until it stands every test fails at the import of
    `_client.py`.
    `tests/test_client.py` (sdk-usda-gats) — at `:54-64`, `:354-445`, `:447-466` and
    `:546-576`, the tests of `PathCaches`, `by_path`, `cache_filter`, `.ttl`, `.maxsize` and
    the three caches assert `config.cache.lifetimes` for the five named paths and that the
    data paths are never stored, and read the one `cache` where they read a cache of their
    own — they fail at the import of `PathCaches`.
    `tests/test_lists.py` (sdk-usda-gats) — at `:35`, the import of `commodities_cache`
    leaves with the three caches, and `cache` stays — the module fails at the import.
    `src/xippios/usda/nass/_client.py` (sdk-usda-nass) — at `:39-42` and `:78-95`,
    `_list_lookup` and `cache_filter=_list_lookup` leave, and `MemoryCache(ttl=_LIST_TTL)`
    becomes `MemoryCache(lifetimes={_LIST_PATH: _LIST_TTL})` — `ClientConfig` takes no
    `cache_filter`, and until it stands every test fails at the import of `_client.py`.
    `tests/test_tasks.py` (sdk-usda-nass) — at `:458`, `config.cache.ttl == 24 * 60 * 60`
    becomes `config.cache.lifetimes == {"/api/get_param_values/": 24 * 60 * 60}` — the
    test fails at `ttl`.
- `assert_write_tools` holds every write task's preview in each call: its `Result`'s data has
  one member tagged `performed: Literal[False]`, which declares `reads: list[str]`, and
  `preview_reads=`, which no source passed, leaves. Its second check of
  `confirm: bool = False` leaves too, since the write tool set makes it when it is built, and
  `confirm` stays checked as a write task's last parameter.
  (ADR-0050, §8, https://github.com/xippios/sdk-core/issues/475)
  - Hand-apply: `src/xippios/cashctrl/models.py` (sdk-cashctrl) — `WritePreview` (line 2268
    on its `main`) declares `reads: list[str]`, the operations its preview read — until it
    does, `test_the_write_server_serves_write_tasks_only` of `tests/test_tasks_write.py` (line
    163) fails, naming each write tool's preview.
    `src/xippios/cashctrl/tasks_write.py` (sdk-cashctrl) — `_preview` (lines 186 to 200) sets
    `reads` from the read it made, `[]` where it read nothing — a field declared without a
    default fails every preview at its validation until it does, and with it the tests of
    `tests/test_tasks_write.py` that preview,
    `test_create_journal_entry_previews_without_a_request` (line 218) and
    `test_update_journal_entry_previews_the_whole_record_after_one_read` (line 297) among them.
    `src/xippios/google/mail/models.py` (sdk-google-mail) — `ComposePreview` (line 395) and
    `ActionPreview` (line 426) declare `reads: list[str]` — until they do,
    `test_the_write_server_serves_the_write_tasks_only` of `tests/test_tasks_write.py` (line
    163) fails, naming each write tool's preview.
    `src/xippios/google/mail/tasks_write.py` (sdk-google-mail) — the four previews it builds
    (lines 188, 275, 398 and 436) set `reads`, a reply's `["gmail.users.messages.get"]` and
    every other `[]` — a field declared without a default fails every preview at its
    validation until they do, and with it the tests of `tests/test_tasks_write.py` that
    preview, `test_a_preview_sends_nothing` (line 341) and
    `test_a_reply_s_preview_reads_the_original_once` (line 711) among them.
- The family check tests the one package with a `tasks.py` under `src/xippios/`, and the ini
  option `xippios_package`, which no source set, leaves. `assert_time_between` loses `slack=`,
  which no source passed, and brackets a time with `CLOCK_SLACK` alone. The census of the
  built-answer check judges a worker of pytest-xdist as any run, where it skipped, since no
  source runs its tests under it.
  (ADR-0035, ADR-0064, §10, https://github.com/xippios/sdk-core/issues/475)
- Core's pytest plugin sets the placeholder key in each secret variable of the source's
  `_client.ENV_VARS` in every test not marked `live`, a pattern such as
  `EXAMPLE_<NAME>_API_KEY` once for each reserved tenant of the `Tenants` that `_client.py`
  holds, and a fixture of the source's own that sets one of them runs after it. It replaces the
  ini option `xippios_placeholder_key_envs`, which leaves, so a source declares its variables
  once. (ADR-0035, §10, https://github.com/xippios/sdk-core/issues/475)
  - Hand-apply: `pyproject.toml` (sdk-cashctrl `:109-112`, sdk-comtrade `:107-109`,
    sdk-faostat `:105-107`, sdk-google-mail `:110-113`, sdk-usda-esr `:105-107`, sdk-usda-gats
    `:105-107`, sdk-usda-nass `:108-110`, sdk-usda-psd `:105-107`, sdk-x `:108-110`) — the
    line `xippios_placeholder_key_envs = [...]` and the comment above it leave, with
    sdk-template's update where the template rendered them and by hand where the source wrote
    its own, sdk-faostat's comment — pytest warns `Unknown config option` on every run until
    they leave, and no test breaks, since each source's `ENV_VARS` declares the same
    variables secret.
    `tests/conftest.py` (sdk-cashctrl `:9-10`, sdk-comtrade `:3`, sdk-google-mail `:17`) —
    the comment that names `xippios_placeholder_key_envs` names `_client.ENV_VARS`, with
    sdk-template's update — no test breaks, and sdk-cashctrl's `demo_only` still sets the
    reserved organisation's subdomain after the plugin has set it to the placeholder.
    `CLAUDE.md` (sdk-cashctrl `:290`, sdk-comtrade `:159` and `:334`, sdk-faostat `:244`,
    sdk-google-mail `:187`, sdk-usda-esr `:180`, sdk-usda-gats `:113`, sdk-usda-nass `:113`,
    sdk-usda-psd `:116`, sdk-x `:121`) — the sentence that names `xippios_placeholder_key_envs`
    in `pyproject.toml` names the secret variables of `_client.ENV_VARS` — the option has left
    core, and no test breaks.
    `tests/test_auth.py` (sdk-google-mail) — the module's docstring (lines 8 and 9) names
    `_client.ENV_VARS` in place of `xippios_placeholder_key_envs` — no test breaks.
    `tests/test_client.py` (sdk-faostat) — the module's docstring (lines 12 and 13) names
    `_client.ENV_VARS` in place of `pyproject.toml`'s `xippios_placeholder_key_envs` — no
    test breaks.
- Core's client sends a `POST`, `PUT`, `PATCH` or `DELETE` once, after a 429 and after a
  renewing bearer's 401 too, and `RetryPolicy` loses `retry_non_idempotent` and
  `retry_transport_errors`, so that a read alone is repeated and no keyword or mark asks for a
  repeat. The error of a write that met a 5xx or
  failed in transit says that the request was sent once and that its outcome is unknown, or that
  nothing was sent where the connection failed, while a 4xx keeps upstream's words. A client
  whose reads upstream bills takes `RetryPolicy(max_attempts=1)`, and a write task's docstring
  names the read that shows whether a failed write was applied.
  (ADR-0011, §6, https://github.com/xippios/sdk-core/issues/480)
  - Hand-apply: `src/xippios/x/_client.py` (sdk-x) — `config` takes
    `retry=RetryPolicy(max_attempts=1)`, since X bills each read, and `classify`'s docstring
    says that a 5xx is sent once where it says retried — no test breaks, since
    `tests/test_client.py::test_retries_wait_out_a_short_reset` sets a policy of its own.
    `src/xippios/cashctrl/tasks_write.py` (sdk-cashctrl) — the docstring of each write task
    names the read that shows whether a failed write was applied: `list_journal_entries` for
    `create_journal_entry`, `get_journal_entry` for `update_journal_entry` and
    `delete_journal_entry`, `list_persons` for `create_person`, `get_person` for
    `update_person` and `delete_person`, `list_orders` for `create_order`, `get_order` for
    `update_order`, `delete_order` and `update_order_status`, `list_order_book_entries` for
    `create_order_book_entry`, `update_order_book_entry` and `delete_order_book_entry`, and for
    `create_order_payment` that no read shows it but the order's status where the payment sets
    one — no test breaks, and the review holds it.
    `src/xippios/cashctrl/api/_form.py` (sdk-cashctrl) — at `:26-27`, core never repeats a
    `POST` after a 429 either — no test breaks, and the review holds the stale sentence.
    `README.md` (sdk-cashctrl) — at `:253-254`, a write is never repeated after a 429 either —
    no test breaks, and the review holds the stale sentence.
    `src/xippios/google/mail/tasks_write.py` (sdk-google-mail) — the docstring of each write
    task names the read that shows whether a failed write was applied: `list_messages` with the
    label `DRAFT` for `create_draft` and `delete_draft`, `search_messages` with `in:sent` for
    `send_message`, and `get_message`, its `label_ids`, for `modify_message` and
    `trash_message` — no test breaks, and the review holds it.
    `src/xippios/google/mail/_client.py` (sdk-google-mail) — `classify`'s 401 `authError`
    says "also after one refresh" of a read alone, while a write task that meets it now raises
    after one send, Gmail having refused the write before acting on it, and the next call
    refreshes the access token, so its message says that the write can be sent again — no test
    breaks, since every test of a 401 sends a `GET` (`tests/test_auth.py`,
    `tests/test_tasks.py`), and the review holds it.
    `src/xippios/google/mail/_auth.py` (sdk-google-mail) — `RefreshTokenAuth`'s docstring
    sentence that a request answered with HTTP 401 refreshes once more and goes out again
    holds for a read, and a write's 401 goes back to its caller while the next request
    refreshes — no test breaks, and the review holds the stale sentence.
    `src/xippios/google/mail/api/<operation>.py` (sdk-google-mail: `drafts_create`,
    `drafts_delete`, `messages_send`, `messages_modify` and `messages_trash`) — the docstring's
    sentence that core never repeats the write after a 5xx or a transport failure names a 429
    too — no test breaks, and the review holds the stale sentence.
    `tests/test_refresh_reference.py` (sdk-usda-nass) — at `:306`, the assertion on
    `configured.retry.retry_transport_errors` leaves, since every policy retries a read's
    transport failure — the test fails there with `AttributeError`.
- A tool set alone builds a server, and it is checked when it is built: `build_server(tool_set,
  *, name=None)` and `register_tasks(server, tool_set)` take a `ToolSet` alone, the slug forms and
  the default `cap` leave, and the checks of a write task's `confirm`, of a cap's key and of a
  paged cap run when the tool set is made, which now also refuses a paged cap for a task that
  takes `start` and leaves the tasks of `BULK_TASKS` out. `is_write_server` and
  `is_loopback_only` leave, since the tool set's `read_only` and `loopback_only` say the same, and
  `assert_write_tools` takes the write tool set in place of the write server and `source=`.
  `tool_functions` and `tool_name` come from `xippios.core` too, `tool_name` takes a task's name
  as text, and the MCP adapter's refusal of an argument ends with "Nothing was sent."
  (ADR-0063, ADR-0026, ADR-0036, ADR-0038, ADR-0047, §7, §8,
  https://github.com/xippios/sdk-core/issues/476)
  - Hand-apply: `tests/test_tasks.py` (sdk-cashctrl) — the servers of
    `test_a_history_over_its_cap_names_the_filters_and_where_to_resume` and
    `test_a_report_over_its_cap_is_cut_by_its_rows_with_a_note_naming_the_period` built as
    `build_server(ToolSet(SOURCE, [task], caps=...))`, and the refusals that
    `test_list_accounts_as_a_tool` and `test_list_orders_as_a_tool` compare whole ending with
    `. Nothing was sent.` — a slug beside its tasks fails with a `TypeError`, and the adapter's
    refusal says that the tool did not run (ADR-0063, decisions 1 and 6).
    `tests/test_tasks_write.py` (sdk-cashctrl) — `test_the_write_server_serves_write_tasks_only`
    calls `assert_write_tools(mcp_write.build(), list(WRITE_TASKS.values()),
    read_server=read_server, router=router)` — the check reads the write tool set, and a server
    or `source=` fails it (ADR-0063, decision 5).
    `tests/test_org_lock.py` (sdk-cashctrl) — the refusal that
    `test_the_bound_read_server_reaches_the_bound_organisation_only` compares ends with
    `. Nothing was sent.` — the adapter's refusal says that the tool did not run (ADR-0063,
    decision 6).
    `src/xippios/cashctrl/tasks.py` (sdk-cashctrl) — no `ResultCap(paged=True)` in `MCP_CAPS` for
    `list_journal_entries`, `list_persons`, `list_orders` or `list_history`, whose tasks take
    `start` — the tool set refuses it when `mcp.py` builds it, and every test that imports the
    server fails (ADR-0063, decision 3).
    `src/xippios/google/mail/tasks.py` (sdk-google-mail) — no paged cap for `get_thread`, whose
    task takes `start` — the tool set refuses it when `mcp.py` builds it (ADR-0063, decision 3).
    `tests/test_contract.py` (sdk-google-mail) — `test_the_read_server_is_held_to_loopback_bound_or_not`
    reads `mcp.build().loopback_only` and `mcp_write.build().read_only` in place of
    `is_loopback_only`, and the refusals of `test_a_tool_refuses_an_argument_it_does_not_declare`
    and `test_a_bound_server_refuses_a_call_that_still_names_the_account` end with
    `. Nothing was sent.` — the import of `is_loopback_only` fails the module (ADR-0063,
    decisions 5 and 6).
    `tests/test_tasks_write.py` (sdk-google-mail) —
    `test_the_read_server_is_no_write_server_and_keeps_its_tools` reads the `read_only` of
    `mcp_write.build()` and `mcp.build()` in place of `is_write_server`, and
    `test_the_write_server_serves_the_write_tasks_only` calls
    `assert_write_tools(mcp_write.build(), list(WRITE_TASKS.values()), read_server=read_server,
    router=router)` — the import of `is_write_server` fails the module, and the check reads the
    write tool set (ADR-0063, decision 5).
    `tests/test_account_lock.py` (sdk-google-mail) — the refusal that
    `test_the_bound_read_server_answers_for_the_bound_account_only` compares ends with
    `. Nothing was sent.` — the adapter's refusal says that the tool did not run (ADR-0063,
    decision 6).
    `tests/test_tasks.py` (sdk-faostat) — the servers of `test_get_data_tool_cap_note_names_paging`,
    `test_get_series_tool_cap_note_names_since_and_until`,
    `test_list_task_tool_cap_note_names_search` and
    `test_list_bulk_datasets_tool_cap_note_names_search` built as
    `build_server(ToolSet(SOURCE, [task], caps=...))` — a slug beside its tasks fails with a
    `TypeError` (ADR-0063, decision 1).
    `tests/test_slices.py` (sdk-usda-psd) — the server of
    `test_a_cut_series_names_the_filters_that_narrow_it` built as
    `build_server(ToolSet("usda-psd", [tasks.get_time_series], caps=...))` — a slug beside its
    tasks fails with a `TypeError` (ADR-0063, decision 1).
    `tests/test_contract.py` (sdk-faostat, sdk-x) — the refusal that
    `test_a_tool_refuses_an_argument_it_does_not_declare` compares ends with
    `. Nothing was sent.` — a test of core's own answer, which ADR-0063, decision 8, takes out of
    a source's tests at this adoption (ADR-0063, decision 6).
    `tests/test_tasks.py` (sdk-usda-psd, sdk-usda-esr, sdk-usda-wasde, sdk-usda-gats,
    sdk-usda-nass, sdk-comtrade, sdk-eurostat, sdk-x) — the refusals that
    `test_the_adapters_refuse_a_bad_argument_before_the_task_runs`,
    `test_a_tool_refuses_an_argument_it_does_not_declare`,
    `test_a_tool_error_answer_is_flagged_and_an_undeclared_argument_refused`,
    `test_get_data_tool_refuses_an_argument_its_schema_refuses` and
    `test_an_argument_the_schema_refuses_is_an_error_answer` compare whole end with
    `. Nothing was sent.` — a test of core's own answer, which ADR-0063, decision 8, takes out of
    a source's tests at this adoption (ADR-0063, decision 6).
    `src/xippios/mcp/packages.py` (xippios-mcp) — a package's tools read from its tool set,
    `tool_name(tool_set.source, fn)` for each `fn` of `mcp.build().tasks`, in place of the import
    of `xippios.core._tasks.is_bulk_task` — a tool set holds tools alone, and the host reads no
    private name of core (ADR-0063, decision 4).
    `src/xippios/mcp/servers.py` (xippios-mcp) — `register_tasks(server, tool_set)` with
    `dataclasses.replace(tool_set, tasks=..., caps=...)` for an include or exclude list, the write
    rule from `tool_set.read_only`, and `register_tasks` and `quiet_request_logging` from
    `xippios.core.mcp` — the slug form and `is_write_server` left (ADR-0063, decisions 1, 4 and
    5).
    `src/xippios/mcp/app.py` and `src/xippios/mcp/cli.py` (xippios-mcp) — `quiet_request_logging`
    from `xippios.core.mcp` in place of `xippios.core.mcp.server` — a host takes core's names by
    their pinned path (ADR-0063, decision 4).
    `tests/test_servers.py` (xippios-mcp) — `test_a_group_with_an_exclude_list`,
    `test_the_write_server_alone_is_the_packages_own` and
    `test_the_write_server_with_an_exclude_list` read `Built.write` or the package's tool set in
    place of `is_write_server` — the import of `is_write_server` fails the module (ADR-0063,
    decision 5).
- The built-answer check follows no body to where it is served and reads no declaration of
  its collecting module: a kind of §10 or the input's sentence marks any place, and `READERS`
  and `ALLOWED` leave with the test of a stale entry. A source collects the check by its line
  alone, a body handed to its own function is no place, and a helper that serves a recording
  where and as it was recorded builds its answer with `response_from_fixture`.
  (ADR-0064, §10, https://github.com/xippios/sdk-core/issues/483)
  - Hand-apply: `tests/test_built_answers.py` (sdk-cashctrl) — its own check gives way to the
    collecting line alone, without the `READERS = frozenset({"merge_custom"})` and the entry of
    `ALLOWED` for `serve_by_start` that the note of 0.4.1 carried over — core reads neither, so
    the five bodies that its tests hand to `merge_custom` are no places, and no test breaks by
    the two declarations left out.
    `tests/test_tasks.py` (sdk-cashctrl) — `serve_by_start` (lines 685 to 697 on its `main`)
    answers each request with `response_from_fixture` of the page's recording, loaded by
    `load_fixture`, in place of `answer_with` on the page's decoded body, and
    `test_the_count_kept_is_the_last_pages_and_never_corrected` (line 835), which changes a
    page in memory under its mark of kind 4, serves its pages through `answer_with` as the test
    above it does — no entry of `ALLOWED` covers the helper any more, so until it changes the
    check fails on its two unmarked calls, in
    `test_list_journal_entries_without_limit_collects_every_page` (line 772) and
    `test_start_without_limit_collects_every_page_from_start` (line 790).
    `tests/test_built_answers.py` (each source whose render of sdk-template 0.4.1 wrote it, none
    on its `main` of 2026-11-24) — the two empty declarations `READERS` and `ALLOWED` and the
    comment above them leave — core reads neither, and no test breaks.
- `fetch_pages` is the one walk of offset pages and takes the place of `paginate_offset` with
  `collect`, which leave with their `max_items` and `limit`: its `fetch` answers a page's items
  with upstream's count, it sends no request at or past that count, and it refuses with
  `InvalidRequestError` and returns nothing once it needs more pages than its bound `most`. The
  refusal names the count, the bound, the task's paging argument, the requests sent, the page
  reached and the total of pages, and a stop rule and a key that drops a repeated item come
  with the walk, the first with one consumer and the second with none yet.
  (ADR-0034, ADR-0061, ADR-0059, §4, https://github.com/xippios/sdk-core/issues/480)
  - Hand-apply: `src/xippios/cashctrl/tasks.py` (sdk-cashctrl) — `_offset_pages` collects
    through `fetch_pages(fetch, page_size=PAGE_SIZE, most=..., paging="start with limit",
    source=SOURCE)`, its `fetch` answering `(page.data, page.total)`, so that its list of totals
    and its guard past the count leave while its branch for one page stays, about 36 lines
    less, and `list_journal_entries`, `list_persons`, `list_orders` and `list_history`, the four
    tasks that call it, state the bound in their docstrings and their tools' notes, while the
    module docstring's paragraph on the lists (lines 28 to 39 on its `main`) and the `limit` of
    `_offset_pages`'s docstring (lines 299 and 300) name `fetch_pages` and the bound in place of
    `paginate_offset` — every test that imports `tasks.py` fails at the import of `collect` and
    `paginate_offset` until the port stands, and the walk's tests of `tests/test_tasks.py`,
    among them `test_collecting_stops_at_upstreams_total_without_a_further_request` and
    `test_the_count_kept_is_the_last_pages_and_never_corrected`, pass after it unchanged, and no
    test reads the two docstrings.
    `src/xippios/usda/esmis/tasks.py` (sdk-usda-esmis) — `_Pages` leaves, about 40 lines, and
    `search_publications`, `list_releases` and `list_recent_releases` call `fetch_pages` with a
    `fetch` that sends the page `offset // PAGE_SIZE` and answers `(answer.results,
    _total(answer.pager))`, with `paging="page"` and a bound each, the two release lists passing
    `older_than_since` and `_newest_before(since)` as `stop=`, typed over `Sequence[Release]`,
    only where `since` is given, so that a walk without it is refused by the count after its
    first page, as `list_releases` for WASDE's 703 releases on 29 pages is where the bound is two
    dozen, and the module docstring's item on paging (lines 35 and 36 on its `main`) names
    `fetch_pages` and the bound in place of `_Pages`, whose docstring (lines 205 to 243) leaves
    with it — every test that imports `tasks.py` fails at the import of `collect` and
    `paginate_offset` until the port stands, and
    `test_the_walk_stops_at_total_pages_without_a_request_past_it` calls `tasks._Pages` and is
    written again on `fetch_pages`, and no test reads the module docstring.
    `CLAUDE.md` (sdk-usda-esmis) — the item Tasks of ESMIS specifics (lines 267 to 274 on its
    `main`) says that a paged task without `page` walks with core's `fetch_pages`, under its
    bound and upstream's count and with the two release lists' stop rules, in place of
    `tasks._Pages` with core's `paginate_offset` and `pager.total_pages` — no test breaks, and
    the review holds it.
    `src/xippios/usda/wasde/tasks.py` (sdk-usda-wasde) — `list_releases` without `since` meets
    that refusal of sdk-usda-esmis's walk, so its docstring's 29 requests and the note of its
    tool name the bound and `since`, and `get_release` words its own refusal of a month older
    than the bound's pages reach back to, since the walk's refusal names esmis's `page`, which
    `get_release` does not take — no test breaks offline, since
    `test_list_releases_re_shapes_esmis_releases` walks one page.
- One key class, `KeyAuth(env_var, location=..., name=...)`, sends a key where upstream takes
  it, `location` one of `"query"`, `"header"`, `"bearer"` and `"basic"` and `name` the
  parameter or header, and takes the place of `QueryKeyAuth`, `HeaderKeyAuth`, `BearerAuth`
  and `BasicKeyAuth`, which leave `xippios.core` and `xippios.core.client`. A query key
  registers its name for the redaction as `QueryKeyAuth` did, and the basic user name goes
  with an empty password, since `BasicKeyAuth(password=)` leaves with its class.
  (ADR-0059, §7, https://github.com/xippios/sdk-core/issues/473)
  - Hand-apply: `src/xippios/usda/nass/_client.py` (sdk-usda-nass) — at `:19` and `:97`,
    `QueryKeyAuth("key", API_KEY_ENV, source=SOURCE)` becomes `KeyAuth(API_KEY_ENV,
    location="query", name="key", source=SOURCE)` with its import — the four key classes are
    one, and until it stands every test fails at the import of `_client.py`.
    `src/xippios/comtrade/_client.py` (sdk-comtrade) — at `:26` and `:224`,
    `HeaderKeyAuth("Ocp-Apim-Subscription-Key", API_KEY_ENV, source=SOURCE)` becomes
    `KeyAuth(API_KEY_ENV, location="header", name="Ocp-Apim-Subscription-Key",
    source=SOURCE)` with its import — until it stands every test fails at the import of
    `_client.py`.
    `src/xippios/x/_client.py` (sdk-x) — at `:9` and `:192`, `BearerAuth(API_KEY_ENV,
    source=SOURCE)` becomes `KeyAuth(API_KEY_ENV, location="bearer", source=SOURCE)` with
    its import — until it stands every test fails at the import of `_client.py`.
    `scripts/record_fixture.py` (sdk-x) — at `:127`, `:680` and `:685`, the two
    `BearerAuth(API_KEY_ENV, ...)` become `KeyAuth(API_KEY_ENV, location="bearer", ...)`,
    `key=WRONG_KEY` kept — `tests/test_record_fixture.py` fails at the script's import, and
    mypy over `scripts/` at the name.
    `src/xippios/cashctrl/_client.py` (sdk-cashctrl) — at `:36` and `:393`,
    `BasicKeyAuth(TENANTS.var(org, "API_KEY"), source=SOURCE)` becomes
    `KeyAuth(TENANTS.var(org, "API_KEY"), location="basic", source=SOURCE)` with its import
    — until it stands every test fails at the import of `_client.py`.
    `scripts/record_fixture.py` (sdk-cashctrl) — at `:197` and `:1165`,
    `BasicKeyAuth(key_var, key=..., source=SOURCE)` becomes `KeyAuth(key_var,
    location="basic", key=..., source=SOURCE)` — `tests/test_record_fixture.py` fails at the
    script's import, and mypy over `scripts/` at the name.
    `tests/test_client.py` (sdk-usda-gats `:132`, sdk-usda-esr `:116`, sdk-usda-psd `:91`) —
    `auth.header == "X-Api-Key"` becomes `(auth.location, auth.name) == ("header",
    "X-Api-Key")` — the gateway's auth is a `KeyAuth`, whose `name` holds the header, and the
    test fails at `header`.
- `ClientConfig` takes one `read_timeout`, 60 s by default, in place of `Timeouts`, which
  leaves, and core keeps the other timeouts at 10 s each. What no source calls leaves the
  client: `decode_text`, the response branch and `delimiter=` of `decode_csv`, which reads a
  comma-separated file or text stream, `decode_json` from the two lists, while it stays in its
  module, `RenewingBearerAuth(margin=)`, the bearer renewed 60 s before it lapses and its
  attribute `margin` kept at that value, the client's `async with`, whose place `aclose()`
  takes, and the second strip of a cached answer's wire headers.
  (ADR-0059, §6, §7, https://github.com/xippios/sdk-core/issues/475)
  - Hand-apply: `src/xippios/comtrade/_client.py` (sdk-comtrade) — at `:32`, `:57`, `:204`
    and `:233`, `TIMEOUTS = Timeouts(read=180.0)` with `timeouts=TIMEOUTS` becomes
    `read_timeout=180.0` on its `ClientConfig`, the constant a float or gone from `__all__`,
    as `CLAUDE.md` names it — `Timeouts` leaves, and until it stands every test fails at the
    import of `_client.py`.
    `tests/test_tasks.py` (sdk-comtrade) — at `:61` and `:1138-1139`,
    `test_read_timeout_is_three_minutes_the_rest_family_defaults` asserts
    `config.read_timeout == 180.0` in place of `TIMEOUTS`' four fields — the other three are
    core's and no field of the config, and the test fails at the import of `TIMEOUTS` or at
    `config.timeouts`.
    `scripts/refresh_reference.py` (sdk-usda-nass) — at `:267`,
    `timeouts=replace(configured.timeouts, read=READ_TIMEOUT)` becomes
    `read_timeout=READ_TIMEOUT` — the config has no `timeouts`, and
    `tests/test_refresh_reference.py` fails at `:271-282`, whose asserts then read
    `configured.read_timeout == 60.0`, `config.read_timeout` inside the block and the
    request's `timeout` extension `{"connect": 10.0, "read": 300.0, "write": 10.0, "pool":
    10.0}`.
    `src/xippios/google/mail/_consent.py` (sdk-google-mail) — at `:254`, the code exchange's
    `timeout=config.timeouts.to_httpx()` becomes `timeout=httpx.Timeout(10.0,
    read=config.read_timeout)` — the exchange is sent outside core's client and keeps the
    family's timeouts, and mypy fails at `timeouts`, as the consent does at its exchange.
    `tests/test_live.py` (sdk-eurostat `:226`) — `test_list_datasets_upstream_toc_still_reads`
    takes `httpx.Timeout(10.0, read=config.read_timeout)` in place of
    `config.timeouts.to_httpx()` — mypy fails at `timeouts`, and the live test at its call.
    `tests/test_live.py` (sdk-comtrade `:50`, sdk-eurostat `:71`, sdk-faostat `:74`,
    sdk-usda-esmis `:49`, sdk-usda-esr `:59`, sdk-usda-gats `:62`, sdk-usda-nass `:27`,
    sdk-usda-psd `:46`, sdk-usda-wasde `:152`, sdk-x `:53`) — `test_upstream_answers` reads
    `config.timeouts.to_httpx()`, and the adoption deletes the probe, which leaves in this
    release with the family check's contract tests
    (https://github.com/xippios/sdk-core/issues/477), so no source edits it first — until
    it leaves, mypy fails at `timeouts`.
- `compare_fetched` leaves `xippios.core.refresh`, and the family check's test
  `test_family_fetched_md_agrees_with_the_snapshot` leaves with its loader of the snapshot
  script: `--check` at a refresh is the one comparison of a snapshot, and each refresh writes
  `FETCHED.md` whole. A source deletes nothing at its adoption and its first refresh on this core
  writes its `FETCHED.md` whole, while the frame keeps ending the file with the mark of its form
  and the family check's own test of the row of `OBSERVED.md` stays.
  (ADR-0062, §3, https://github.com/xippios/sdk-core/issues/483)
- `list_task` loses `source=`, which no source passes, and the tenant list's `meta.source` is its
  registry's source.
  (ADR-0036, https://github.com/xippios/sdk-core/issues/475)
- `NO_TENANT_TASKS` leaves with its reads: `bind_tasks` refuses every task that takes no
  tenant but the tenant list, so a bound server serves the tenant's tasks and the tenant list,
  and the family check excepts the tenant list alone. No source declares it, and a task that
  touches no tenant waits for the first source that has one.
  (ADR-0036, §7, https://github.com/xippios/sdk-core/issues/475)
- `Tenants.client_for` keeps one client per tenant until `Tenants.reset()`, the one way to a new
  client. It replaces a digest of the tenant's variables that built a new client when one
  changed and closed the one it replaced, since no code of the family changes them after start.
  (ADR-0036, https://github.com/xippios/sdk-core/issues/475)
  - Hand-apply: `tests/test_registry.py` (sdk-cashctrl) —
    `test_a_changed_subdomain_builds_a_new_client` and `test_a_changed_key_builds_a_new_client`
    (lines 173 to 185 on its `main`) are deleted — both fail once a changed variable keeps the
    client, which `test_reset_drops_every_cached_client` (line 188) still renews.
    `src/xippios/cashctrl/_client.py` (sdk-cashctrl) — the docstrings of `_build` (lines 380
    and 381) and `client_for` (lines 402 to 405) say that the registry keeps one client per
    organisation until `TENANTS.reset()` — core keeps no digest, and no test breaks.
    `src/xippios/cashctrl/tasks.py` (sdk-cashctrl) — the docstring of `_REPORT_TYPES` (lines
    1310 and 1311) loses "and a changed subdomain or key builds a new one" — no client is
    rebuilt but by `TENANTS.reset()`, and no test breaks.
    `src/xippios/google/mail/_client.py` (sdk-google-mail) — the module's docstring (lines 28
    to 30) and the docstring of `client_for` (lines 393 to 396) say that the registry keeps one
    client per account until `TENANTS.reset()`, in place of a client kept under a digest of the
    refresh token — core keeps no digest, and no test breaks.
- `Tenants` loses `validate=` and `hints=` to their one consumer, sdk-cashctrl. `field` returns
  a value stripped, and a source that knows its shape checks it and raises a `ConfigError` that
  names the variable and no value. `var_prefix=` stays, with its one consumer, sdk-google-mail.
  (ADR-0036, ADR-0059, §7, https://github.com/xippios/sdk-core/issues/473)
  - Hand-apply: `src/xippios/cashctrl/_client.py` (sdk-cashctrl) — the `Tenants(...)` call
    loses `validate=` and `hints=` (lines 123 and 124 on its `main`), and one function of about
    ten lines reads `TENANTS.field(org, "SUBDOMAIN")`, passes it to `check_subdomain` and on a
    refusal raises, outside the `except`, the `ConfigError` that core raised, which names the
    variable, the tenant and the hint and quotes no value, for `_build` (line 384) and
    `check_org` (line 141) to call in place of `TENANTS.field`, and the docstring of
    `check_subdomain` (lines 108 and 109) names that function's `ConfigError` in place of
    core's — core checks no value, so until the call loses the two keywords every test fails
    at the import of `_client.py` with a `TypeError`, and then
    `test_a_missing_or_malformed_subdomain_is_a_config_error` and
    `test_a_malformed_subdomain_says_what_the_variable_should_hold` of `tests/test_registry.py`
    (lines 211 and 223) hold the package's check as they held core's.
    `tests/test_registry.py` (sdk-cashctrl) — the docstring of
    `test_a_malformed_subdomain_says_what_the_variable_should_hold` (line 226) names the
    package's own check in place of `Tenants(hints=...)` — the parameter has left core, and no
    test breaks.
- Two records state what a source package returns and how each feature works in every source:
  ADR-0060, the boundary of a source package in six sentences, which conventions §14 hold word
  for word, with the four rules of a record that a package shapes itself, and ADR-0061, the one
  way of each of twelve features, each rule standing once in the section of its subject. The
  family check gains two tests that hold a source from its adoption of 0.5.0,
  `test_family_read_tasks_start_with_a_read_verb`, a read task named `list_`, `get_`, `search_`,
  `count_` or `download_`, and `test_family_readings_stand_beside_their_text`, a reading
  `<stem>_number` or `<stem>_label` beside the text field of its stem. ADR-0028, ADR-0001,
  ADR-0020, ADR-0034, ADR-0041, ADR-0047 and ADR-0011 each take one sentence that points to them.
  (ADR-0060, ADR-0061, §1, §2, §3, §4, §5, §6, §8, §10, §14,
  https://github.com/xippios/sdk-core/issues/474)
  - Hand-apply: `src/xippios/cashctrl/tasks.py` (sdk-cashctrl) — `export_accounts`,
    `export_journal_entries`, `export_orders` and `export_persons`, which write a file to
    `dest`, renamed `download_accounts`, `download_journal_entries`, `download_orders` and
    `download_persons`, their tools with them, and the problems that `_check_list_arguments`,
    `_report_problems` with `_refuse` and `_check_report_file` gather raised at the first one
    — `test_family_read_tasks_start_with_a_read_verb` fails on each of the four, and
    `tests/test_tasks.py::test_every_problem_is_named_at_once` asserts the joined message
    (ADR-0061, decisions 3 and 7).
    `src/xippios/cashctrl/tasks_write.py` (sdk-cashctrl) — `_refuse` and its `_check_*` and
    `_choices` helpers raise at the first problem —
    `tests/test_tasks_write.py::test_an_update_refuses_its_arguments_before_any_request`,
    `test_update_order_refuses_its_arguments_before_any_request` and
    `test_an_update_refuses_a_wrong_custom_name_before_the_read` assert every problem at once
    (ADR-0061, decision 7).
    `src/xippios/cashctrl/api/_form.py` (sdk-cashctrl) — `_custom_problems` names the first
    problem — the same three tests (ADR-0061, decision 7).
    `src/xippios/usda/wasde/tasks.py` (sdk-usda-wasde) — `read_report_text` renamed
    `get_report_text`, and `get_balance_sheet`, which picks the matrices of a commodity and a
    region for the caller from the packaged list, leaves with its entry of `MCP_CAPS` —
    `test_family_read_tasks_start_with_a_read_verb` fails on `read_report_text`, and the
    `test_*balance_sheet*` tests of `tests/test_tasks.py` and `test_get_balance_sheet_live`
    leave with the task (ADR-0061, decision 3, ADR-0060, decisions 4 and 8).
    `src/xippios/x/tasks.py` (sdk-x) — `lookup_users` renamed `get_users` —
    `test_family_read_tasks_start_with_a_read_verb` fails on `lookup_users`, and
    `tests/test_contract.py` names the tool (ADR-0061, decision 3).
    `src/xippios/<package>/__init__.py` (sdk-cashctrl, sdk-usda-wasde, sdk-x) — the renamed
    tasks re-exported under their new names — an import of an old name fails.
    `README.md` (sdk-cashctrl, sdk-usda-wasde, sdk-x, sdk-usda-nass, sdk-comtrade,
    sdk-eurostat, sdk-usda-psd, sdk-usda-esr) — the status table's rows follow each rename and
    each task that leaves — `test_family_readme_status_table_lists_the_tasks` fails on a stale
    row.
    `tests/test_live.py` (sdk-cashctrl, sdk-usda-wasde, sdk-x) and
    `tests/test_downloads.py` (sdk-cashctrl) — the renamed tasks called by their new names —
    each call of an old name fails.
    `src/xippios/usda/nass/tasks.py` (sdk-usda-nass) — the thirteen slices of fixed filters over
    `api_GET` leave, `get_crop_progress`, `get_crop_condition`, `get_county_yield`,
    `get_county_production`, `get_acreage`, `get_acreage_forecasts`, `get_production_forecasts`,
    `get_production`, `get_prices_received`, `get_census_farms`, `get_livestock_inventory`,
    `get_milk_production` and `get_grain_stocks`, with `_slice`, `_weekly_series` and
    `_county_series`. `_split_by_year` sets no sum of its counts as `meta.total`, and
    `cv_percent` of the projected records keeps upstream's text with `cv_percent_number`
    beside it — the slices' tests of `tests/test_tasks.py` leave,
    `test_split_by_year_is_real_end_to_end` and the other split tests assert `meta.total`, and
    `test_census_farms_national` and the other `cv_percent` tests assert the number alone
    (ADR-0060, decisions 1, 4 and 8).
    `src/xippios/comtrade/tasks.py` (sdk-comtrade) — the slices `get_bilateral_flows`,
    `get_mirror_flows`, `get_world_trade` and `get_commodity_series` and the ranking
    `get_top_partners` leave, and the comma-separated texts of `get_data`, `get_counts` and the
    Tools tasks, `reporter_code`, `partner_code`, `partner2_code`, `period`, `cmd_code`,
    `flow_code`, `mot_code`, `customs_code` and `aggregate_by`, take lists — the slice and
    mirror tests of `tests/test_tasks.py` leave, and every test that passes a comma-separated
    text breaks (ADR-0060, decisions 4 and 8, ADR-0061, decision 1).
    `src/xippios/comtrade/params.py` (sdk-comtrade) — `SLICE_PINS`, `validate_slice` and
    `validate_mirror_flows` leave with the slices, and the other validators raise at the first
    problem, by core's check where a packaged list judges the value —
    `test_every_list_parameter_is_checked`, `test_every_member_of_an_area_list_is_checked` and
    `test_mirror_flow_problems_are_named_together` assert every problem at once (ADR-0061,
    decision 7).
    `src/xippios/eurostat/tasks.py` (sdk-eurostat) — the tasks that fix filters over one
    operation leave, `get_series`, `get_latest_period`, `get_cross_section`,
    `get_sold_production`, `get_total_production`, `get_trade`, `get_trade_hs` and the bulk
    `download_trade`, and so do `list_cn8` and `list_hs`, which cut one codelist by length under
    names that the list does not carry — their tests of `tests/test_tasks.py` leave (ADR-0060,
    decisions 3, 4 and 8).
    `src/xippios/eurostat/models.py` and `src/xippios/eurostat/parse/sdmx_csv.py`
    (sdk-eurostat) — `SdmxCsvRow.obs_value` keeps upstream's text, with `obs_value_number`
    beside it — `test_parse_sdmx_csv_reads_every_row_as_printed` and the other
    `tests/test_parse.py` tests of the row, and `test_download_trade_ds_045409`, assert the
    number in its place (ADR-0060, decisions 1 and 7).
    `src/xippios/faostat/models.py` and `src/xippios/faostat/parse/bulk_csv.py` (sdk-faostat) —
    `DataRecord.value` and `BulkRecord.value` keep upstream's text, with `value_number` beside
    it — `test_get_data_qcl`, `test_get_data_tool_end_to_end`, `test_get_series_qcl` and
    `test_parse_bulk_csv_reads_every_row_as_printed` assert the number in its place (ADR-0060,
    decisions 1 and 7).
    `src/xippios/usda/psd/tasks.py` (sdk-usda-psd) — the ranking `get_top_countries` leaves with
    `GROUPINGS`, and the pivot `get_balance_sheet`, which keys upstream's records by names of
    the package's own, leaves with the slices, and `get_time_series` bounds one tool call over MCP
    to about two dozen requests, where it spends 100 — the `test_top_countries_*` and
    `test_*balance_sheet*` tests of `tests/test_slices.py` leave (ADR-0060, decisions 3, 4 and
    8, ADR-0061, decision 8).
    `src/xippios/usda/psd/params.py` (sdk-usda-psd) — `country_regions` and
    `validate_region_code` leave with the ranking — `test_country_regions_are_the_packaged_list`
    and the `validate_region_code` tests of `tests/test_params.py` leave, and
    `tests/test_live.py` checks `GROUPINGS` and `country_regions` (ADR-0060, decision 8).
    `src/xippios/usda/esr/tasks.py` (sdk-usda-esr) — the ranking `get_top_destinations` and
    `get_latest_week`, which picks the newest week, leave, and `_vintage` leaves, so that
    `get_exports` and `get_weekly_series` leave `meta.vintage` empty and say why —
    the `tests/test_slices.py` tests of the two tasks leave, and
    `test_vintage_is_none_for_empty_answers` and the tests of `get_exports` assert the computed
    week (ADR-0060, decisions 2 and 8).
    `src/xippios/usda/esr/models.py` (sdk-usda-esr) — the private attribute
    `_release_time_stamp_text` and its validator go, `releaseTimeStamp` reads as a time that
    keeps upstream's fraction of a second with no text beside it, and `meta.vintage` of the
    release list stays upstream's text for the answer's newest record —
    `test_the_release_text_round_trips_and_is_not_serialised` and
    `test_the_release_text_through_a_copy_a_dump_and_a_revalidation` of `tests/test_api.py`
    leave, and `tests/test_tasks.py` and `tests/test_live.py` read the property
    `release_time_stamp_text` (ADR-0060, decisions 1 and 8, https://github.com/xippios/sdk-usda-esr/issues/60, part 3).
    `src/xippios/usda/gats/tasks.py` (sdk-usda-gats) — the six tasks that take their release
    time from another flow's list, `get_census_reexports`, `get_customs_district_exports`,
    `get_customs_district_imports`, `get_customs_district_reexports`,
    `get_census_reexport_series` and `get_un_reexports`, leave `meta.vintage` and
    `published_at` empty and say why, while a series' newest month stays —
    `test_get_census_reexports`, `test_customs_district_tasks`, `test_un_data_tasks`,
    `test_the_un_vintages_are_the_recorded_release_times` and `test_census_series_tasks` assert
    the borrowed release (ADR-0060, decisions 2 and 8).
    `src/xippios/usda/esr/tasks.py` (sdk-usda-esr) — the five call forms
    `get_exports(commodity_code, market_year, *, country_code=None)`,
    `get_weekly_series(commodity_code, country_code, *, start_year, end_year)`,
    `get_release_dates(*, commodity_code=None, since=None)`,
    `list_countries(*, region_id=None, search=None)` and `list_commodities(*, search=None)` —
    a test that passes the country or a filter by position breaks (ADR-0061, decision 5,
    https://github.com/xippios/sdk-usda-esr/issues/60, part 1).
    `src/xippios/<package>/tasks.py` and `tasks_write.py` (every other source) — the arguments
    that identify a record positional, in the order of upstream's path, and every optional
    filter and every other argument of the package's own, `confirm` among them, keyword-only,
    the tenant first and positional as it stands, with one concept at one position in every
    task, which sdk-usda-psd, sdk-comtrade, sdk-x, sdk-eurostat and sdk-usda-gats do not meet
    today — a test that passes a filter by position breaks
    (ADR-0061, decision 5, https://github.com/xippios/sdk-usda-esr/issues/60, part 1).
    `src/xippios/<package>/tasks.py` (sdk-usda-nass, sdk-usda-esmis, sdk-usda-esr) — no data is
    the empty list for a task that returns a list and `NotFoundError` for one that returns a
    record — a test that asserts the other answer breaks (ADR-0061, decision 6).
    `src/xippios/<package>/tasks.py` (sdk-usda-psd, sdk-usda-esmis, sdk-usda-nass,
    sdk-cashctrl) — each task that spends more than one request states the most that one call
    spends, retries counted, in its tool's description, the text of its docstring before
    `Args:` — no test breaks, and the
    review holds it (ADR-0061, decision 8).
    `src/xippios/<package>/tasks.py` (each source with `MCP_CAPS`) — `ResultCap(paged=True)`
    only where a second run sends upstream no request, an answer of a packaged table or of the
    response cache — a test of a paged tool whose task sends a request breaks with its cap
    (ADR-0061, decision 9, ADR-0047 as amended).
    `src/xippios/<package>/tasks.py` (sdk-usda-gats, sdk-eurostat) — a filter of the package's
    own named after upstream's field that it reads, by equality or by prefix, its docstring
    saying that the package filters after the fetch — no test breaks (ADR-0061, decision 2).
    `src/xippios/<package>/_client.py` (sdk-usda-esmis, sdk-usda-esr, sdk-usda-psd,
    sdk-comtrade, sdk-usda-nass) — core's response cache on the client of public data, or one
    sentence of `CLAUDE.md` that says why not — a test that counts a second request to one path
    breaks (ADR-0061, decision 11).
    `tests/` (sdk-cashctrl, sdk-x, sdk-google-mail, sdk-usda-esmis) — an offline test for each
    value set written by hand from upstream's document, which reads it against
    `docs/upstream/` — no test breaks, and the review holds it (ADR-0061, decision 12).
- `naive_time` leaves `xippios.core` for its one consumer, sdk-usda-esr, and `load_table` with
  `load_csv` leave `xippios.core` and `xippios.core.reference` for theirs, sdk-usda-nass: a
  source hands `newer_than` its own reader of its vintage text, whose refusal of a reader that
  does not compare with the releases names no reader of core's, and reads a packaged CSV file
  itself. `assert_list_current` leaves the list of `xippios.core.testing`, since no source
  imports it, and stays in `xippios.core.testing.live`, which calls it.
  (ADR-0059, ADR-0052, https://github.com/xippios/sdk-core/issues/473)
  - Hand-apply: `src/xippios/usda/esr/tasks.py` (sdk-usda-esr) — its reader of `since` stays
    its own, `_since` with `_SINCE_EXAMPLE`, about 40 lines, handed to `newer_than` as `read=`,
    or, on a branch that took core's `naive_time`, that function with `_NAIVE_EXAMPLE` copied in
    from the commit that the handover names and bound to the source's slug — core ships no
    reader of a vintage text, so its `main`, which imports no `naive_time`, breaks no test, and
    on such a branch every test fails at the import of `tasks.py` until the copy stands.
    `src/xippios/usda/nass/params.py` (sdk-usda-nass) — `columns()` reads `columns.csv` itself,
    `load_table` and `load_csv` copied in from the commit that the handover names, about 10
    lines over `csv.DictReader` and `TypeAdapter(list[Column])`, in place of the import of
    `load_table` from `xippios.core` — core reads no CSV file, and until the copy stands every
    test that imports the package, `tests/test_tasks.py` and `tests/test_refresh_reference.py`
    among them, fails at the import of `params.py`.

## [0.4.1] - 2026-11-22

### Added

- `UnknownCode(..., outdated=False)` leaves out the sentence that the packaged list is out of
  date, for a value that is no code of upstream's at all, which no refresh would make one. The
  check of a packaged list refuses every value of its hint table so, such as an ISO alpha-3 code
  where upstream takes integers, and keeps the sentence on every other refusal.
  (ADR-0041, ADR-0045, §5, https://github.com/xippios/sdk-core/issues/430,
  https://github.com/xippios/sdk-core/issues/440)
- `compare_fetched(snapshot)` of `xippios.core.refresh` compares a source's committed
  `FETCHED.md` with its `Snapshot` and sends no request, returning the lines that differ, and
  the family check holds every source to it through the declaration that its
  `scripts/refresh_upstream.py` names `SNAPSHOT`. The frame ends `FETCHED.md` with a line that
  names the file's form, and a file without it or of an older form passes, so an adoption
  passes and a source is held from its first refresh on. What only a response knows, the times,
  ETags, sizes, hashes and what the hooks made from answers, is read back from the file and not
  judged. (ADR-0046, §3, https://github.com/xippios/sdk-core/issues/426,
  https://github.com/xippios/sdk-core/issues/428)
  - Hand-apply: `scripts/refresh_upstream.py` — its `Snapshot` named `SNAPSHOT` at the top
    level, which imports and declares alone, sends no request and writes no file, its run
    under `if __name__ == "__main__":`, and no `linked` where the script links no page — the
    family check loads the script by that name and passes one that names its declaration
    otherwise, so no test breaks without it and the committed `FETCHED.md` goes unheld, and a
    `linked` hook makes the check read back every row that no declared page owns.
- `ResultMeta.names` maps each country parameter of a request to its codes and the names that
  its packaged list holds, `{"country_code": {"CN": "Comoros"}}`, and `names_codes(**codes,
  separator=None)` fills it from the call's arguments on every answer of a task, one
  `PackagedCodes` per parameter. A code the list lacks that reaches the answer unchecked
  withholds the answer with the list's refusal, and an empty `names` is left out of a dumped
  answer, so an answer of a task without such a parameter dumps as before. The family check
  fails at once a task whose parameter holds `country`, `countries`, `area`, `reporter` or
  `partner`, in any case, and is neither named nor exempt in `UNNAMED_CODES` of its tasks
  module with the reason.
  (ADR-0056, §4, https://github.com/xippios/sdk-core/issues/316)
  - Hand-apply: `src/xippios/usda/psd/tasks.py` (sdk-usda-psd) —
    `names_codes(country_code=COUNTRIES)` on `get_balance_sheet`, `get_data`,
    `get_release_dates` and `get_time_series`, `COUNTRIES` declared from `countries` by
    `countryCode` and `countryName` — `test_family_country_codes_are_named_in_the_answer`
    fails without it.
    `src/xippios/usda/gats/tasks.py` (sdk-usda-gats) — `names_codes(partner_code=COUNTRIES)`
    on the six Census tasks and the three customs-district tasks, and
    `names_codes(reporter_code=COUNTRIES, partner_code=COUNTRIES)` on `get_un_exports`,
    `get_un_imports` and `get_un_reexports` and `names_codes(reporter_code=COUNTRIES)` on
    `get_un_release_dates`, `COUNTRIES` declared from `countries` by `countryCode` and
    `countryName` — the family check fails without it on all 13 tasks.
    `src/xippios/usda/esr/tasks.py` (sdk-usda-esr) — `names_codes(country_code=COUNTRIES)` on
    `get_exports` and `get_weekly_series`, `COUNTRIES` declared from `countries` by
    `countryCode` and `countryDescription` — the family check fails without it.
    `src/xippios/comtrade/tasks.py` (sdk-comtrade) — `names_codes(..., separator=",")` on
    `get_data`, `get_counts`, `get_data_availability`, `get_metadata`, `get_trade_balance`,
    `get_bilateral_data` and `get_world_share` and `names_codes(...)` on
    `get_bilateral_flows`, `get_mirror_flows`, `get_commodity_series` and
    `get_top_partners`, every reporter parameter with `Reporters` by `reporterCode` and
    `reporterDesc` and every partner parameter with `partnerAreas` by `PartnerCode` and
    `PartnerDesc`, and the four slice tasks' docstrings name the numeric code alone — the
    family check fails without it on all 11 tasks.
    `src/xippios/comtrade/params.py` (sdk-comtrade) — `_resolve_iso3` and the alpha-3 branch
    of `_resolve_area` → the refusal of `check` with a hint table keyed by the alpha-3 codes
    of `Reporters` and `partnerAreas`, each naming its code, so `"CHE"` is refused naming
    `757 (Switzerland)` — the decision of https://github.com/xippios/sdk-core/issues/375, a
    breaking change that makes its release a minor.
    `tests/test_tasks.py` (sdk-comtrade) — `test_bilateral_flows_resolve_iso3_codes_before_the_call`,
    `test_iso3_codes_resolve_to_the_codes_upstream_data_uses` and
    `test_mirror_flows_resolve_iso3_codes_and_ask_monthly_data_for_months` → the refusal that
    names the code, and every other test that passes an alpha-3 code to a slice task, the
    end-to-end tests of the tools and the route among them, passes `"757"`, `"842"` and the
    other numeric codes — each fails once `_resolve_iso3` goes, since an alpha-3 code is
    refused.
    `tests/test_live.py` (sdk-comtrade) — `test_get_bilateral_flows_live` and
    `test_get_mirror_flows_live` pass `"757"` and `"842"` in place of `"CHE"` and `"USA"` —
    both fail in the nightly run once `_resolve_iso3` goes.
    `README.md` (sdk-comtrade) — the slice examples pass the numeric codes and the slice
    tasks' paragraphs name UN Comtrade's codes alone — they name the alpha-3 codes that the
    tasks refuse.
    `src/xippios/eurostat/tasks.py` (sdk-eurostat) — `names_codes(reporters=COUNTRIES,
    partners=COUNTRIES)` on `get_trade`, `get_trade_hs` and `download_trade` and
    `names_codes(reporters=COUNTRIES)` on `get_sold_production` and `get_total_production`,
    `COUNTRIES` declared from `cxt_free_iso` by `code` and `label` — the family check fails
    without it on all 5 tasks, and a country inside `get_data`'s `filters` stays unnamed
    until its row decides (https://github.com/xippios/sdk-eurostat/issues/52).
    `src/xippios/faostat/tasks.py` (sdk-faostat) — `names_codes(area=..., separator=",")` on
    `get_series` and `area` and `area_cs` of `get_data` in `UNNAMED_CODES` with their reasons,
    since under `area_cs` an M49 code can be an FAO code of another country, until its row
    decides (https://github.com/xippios/sdk-faostat/issues/34) — the family check fails
    without it on both tasks.
- `QueryTooLarge(count, *, limit, narrow, bound=False, request=None, source=None)`, an
  `InvalidRequestError`, refuses a query over upstream's per-call record limit, and core words
  its message from the count, the limit, what narrows the query and, for the error a source's
  `classify` maps, the request it names. `fetch_counted(count, fetch, *, limit, empty,
  narrow, source=None)` sends the count first, answers a count of 0 with the task's empty answer
  and no data request, refuses a count over the limit before the data request and returns the
  data with the count, for `meta.total`. A count that is no `int`, a float such as `1234.0`
  included, raises `TypeError`, a fault of the source's code, which reads upstream's count into
  an `int`.
  (ADR-0053, §5, https://github.com/xippios/sdk-core/issues/317)
  - Hand-apply: `src/xippios/comtrade/errors.py` (sdk-comtrade) — `QueryTooLarge` deleted,
    `RECORD_LIMIT` and `MAX_PERIODS` kept, and its two pieces of advice kept as the texts its
    tasks pass as `narrow` — core's class now.
    `src/xippios/comtrade/tasks.py` (sdk-comtrade) — the gate of `get_data` →
    `fetch_counted(count, fetch, limit=RECORD_LIMIT, empty=[], narrow=..., source=SOURCE)`,
    which may set `meta.total` from the count, and `_bounded` → core's `QueryTooLarge(bound,
    limit=RECORD_LIMIT, narrow=..., bound=True, source=SOURCE)` — the copy core now holds.
    `tests/test_tasks.py` (sdk-comtrade) — `test_query_too_large_is_an_invalid_request_for_http_too`
    and `test_a_refusal_that_names_another_task_names_a_served_tool` build the error with
    `limit=` and `narrow=`, and the import of `QueryTooLarge` comes from `xippios.core` — the
    class takes core's arguments.
    `src/xippios/usda/nass/errors.py` (sdk-usda-nass) — `QueryTooLarge` → a subclass of core's
    that keeps `year` and words it in `narrow`, its signature `(count, *, year=None,
    request=None)`, `request` passed on to core's — core words the message.
    `src/xippios/usda/nass/_client.py` (sdk-usda-nass) — the 413 in `classify` →
    `QueryTooLarge(None, request=request_description(response))` — a message about an answer
    names its request (§5).
    `src/xippios/usda/nass/tasks.py` (sdk-usda-nass) — the gate of `get_data` → `fetch_counted`
    in a `try` whose `except` of core's `QueryTooLarge` raises an error with a count of `None`,
    upstream's 413 from the data request, as it is, and otherwise raises the subclass for the
    whole query or for one year, or splits by year — the copy core now holds.
    `tests/test_tasks.py` (sdk-usda-nass) — the prefix that
    `test_split_refuses_a_year_over_the_limit_before_fetching` asserts → core's `query would
    return 57,873,464 records`, the year named in `narrow` — core words the message.
    `src/xippios/eurostat/_client.py` (sdk-eurostat) — its patch decides whether `classify`
    maps upstream's refusal over its limit to `QueryTooLarge` with the count and the limit read
    from upstream's own refusal and `request=request_description(response)`, or a task raises it
    before the request with `bound=True` from
    an estimate read from its arguments, and it takes no runner — it cannot count before it
    asks.
    `src/xippios/faostat/tasks.py` (sdk-faostat) — its patch decides whether `get_data` counts
    with `no_records=true`, its float read into an `int`, against a limit of its own — its
    upstream has no limit, and the runner takes an `int`.
- `Ceiling(most, *, unit, mcp=None, option=None, help=None, source=None)` declares the ceiling
  of a period series once, and its `check`, which a task calls before any request of the call,
  refuses a range over the ceiling in force, naming the range, the ceiling and its unit and,
  below `most`, the option that raises it, then saying that nothing was sent, before its advice,
  and its `add_options` and `apply_options` are a tool set's two hooks for `main`.
  `fetch_periods(periods, fetch, *, skip=())` sends one request per period in the order given,
  passes over a period whose fetch raises one of `skip`, and returns the periods with their
  answers for the task to assemble, its vintage included. When a fetch after the first fails,
  it returns nothing and raises the same error, its message naming the periods answered before
  it by their count, the first and the last.
  (ADR-0054, §4, https://github.com/xippios/sdk-core/issues/315,
  https://github.com/xippios/sdk-core/issues/438, https://github.com/xippios/sdk-core/issues/454)
  - Hand-apply: `src/xippios/usda/esr/tasks.py` (sdk-usda-esr) — the ceiling of
    `_series_range` → `Ceiling(10, unit="market years", source=SOURCE)` and its `check`, and
    the loop of `get_weekly_series` → `fetch_periods(..., skip=(NoDataForYear,))`, the order
    of the range and the release list kept — the copy core now holds.
    `src/xippios/usda/psd/tasks.py` (sdk-usda-psd) — the ceiling of `get_time_series` →
    `Ceiling(100, unit="market years", source=SOURCE)` and its `check`, and its loop →
    `fetch_periods(..., skip=(NoDataForYear,))` — the copy core now holds.
    `src/xippios/usda/gats/tasks.py` (sdk-usda-gats) — `series_ceiling`, `set_series_ceiling`,
    `mcp_add_options`, `mcp_apply_options` and the span check of `_series_months` → one
    `Ceiling(60, unit="months", mcp=24, option="--series-months", help=..., source=SOURCE)`,
    its two hooks under the two names, and the month loop of `_series` → `fetch_periods` over
    the month codes — the copy core now holds, and the removal of `series_ceiling` and
    `set_series_ceiling`, which its changelog and its README name, breaks a caller's call, so
    it takes a `breaking` entry and a minor (§12) unless the port keeps the two names.
    `src/xippios/usda/nass/tasks.py` (sdk-usda-nass) — `split_ceiling`, `set_split_ceiling`,
    `mcp_add_options`, `mcp_apply_options` and the check of `_split_by_year` → one
    `Ceiling(20, unit="years", mcp=5, option="--split-years", help=..., source=SOURCE)`, its
    two hooks under the two names, its `check` on the two-sided split before any call, and its
    two passes → `fetch_periods`, while on the split of `year__GE` alone, which checks after
    its count of the whole range, the port words a refusal of its own that says that the count
    was sent and no data fetched (https://github.com/xippios/sdk-core/issues/454) — the copy
    core now holds, and the removal of `split_ceiling` and `set_split_ceiling`, which its 0.2.0
    entry named, breaks a caller's call, so it takes a `breaking` entry and a minor (§12)
    unless the port keeps the two names (https://github.com/xippios/sdk-usda-nass/issues/86).
    `tests/test_tasks.py` (sdk-usda-gats, sdk-usda-nass) — the refusal of a range over the
    ceiling, the setter's refusal and the option's help → core's wording, the class
    `InvalidRequestError` and the option's name unchanged, but for sdk-usda-nass's
    `test_split_of_year_ge_alone_refuses_more_than_twenty_years_after_the_first_count`, whose
    refusal after the first count stays the source's
    (https://github.com/xippios/sdk-core/issues/454) — the refusals are core's wording now.
    `tests/test_slices.py` (sdk-usda-esr, sdk-usda-psd) — the refusals of a range over the
    ceiling → core's wording, the class `InvalidRequestError` unchanged, and the test that
    lowers the ceiling by patching `SERIES_MAX_YEARS`, sdk-usda-esr's
    `test_the_ceiling_counts_market_years_ends_included` and sdk-usda-psd's
    `test_a_series_may_span_exactly_the_bound`, sets the `Ceiling` instead, neither source
    having a setter or an option — the refusals are core's wording now, and the `Ceiling`
    reads no module constant (https://github.com/xippios/sdk-usda-esr/issues/59).
- `record_task` and `record_task_sync` record every exchange that a task makes, in order,
  through every client the task reaches, each request sent once and none answered from the
  cache, and write them under the task's name as `<case>.json`, `<case>_2.json` and so on. Each
  exchange passes the refusal of a 1xx or a 3xx, the scrub, the rewrite step and the check of
  `record`, and all are written or none, nothing for a task that raises or downloads. sdk-cashctrl
  takes nothing now, since it records exchange by exchange into 44 fixture directories named
  after wrappers, and nor does sdk-x, whose seven tasks make one call each.
  (ADR-0057, §10, https://github.com/xippios/sdk-core/issues/174, https://github.com/xippios/sdk-core/issues/376)
  - Hand-apply: `scripts/record_fixture.py` (sdk-google-mail) — deletes `recording_client`,
    `task_exchanges_async`, `task_exchanges`, the seed of `TENANTS` with its guard and the loop
    of its own `record_task` function that numbers, builds, checks and writes the fixtures, and
    records with `record_task_sync(RECORDED_TASKS[name], DEMO, fixtures=FIXTURES,
    case=args.case, scrub=scrub, rewrite=step, **arguments)`, its step running `rewrite` and
    `check` as for a single exchange (ADR-0048). It keeps the command line, `TASKS`, `WRITE_TASKS`, `task_arguments`,
    `prepare_write` with the write safety rule, `MessageScrub`, `rewrite`, `check` and the lines
    it prints, read from the fixtures returned — core collects the task's exchanges through the
    client the task fetches itself, numbers them and writes all or none.
- `xippios.core.refresh` holds the frame of a source's `scripts/refresh_reference.py`: the
  script declares one `Listed` per packaged list with its fetch, its `Enumeration` and its
  origin and calls `run(lists, package=..., packaged=PACKAGED_LISTS, client=...)`, the one
  `run` of both frames, which still takes a `Snapshot` as it did. The frame refuses lists
  other than those the package declares it ships before a request, fetches every list before
  it writes one, each request sent once and counted, and then writes the packaged files, the
  provenance rows of `reference/README.md` in place under the header each README has and
  `enums.py` in the declared order as one, each made and formatted first. `--only` and
  `--render-only` are the frame's, and a hook before the first request and one after the
  last write carry what a script writes beside its lists.
  (ADR-0051, §3, https://github.com/xippios/sdk-core/issues/321,
  https://github.com/xippios/sdk-core/issues/370)
  - Hand-apply: `scripts/refresh_reference.py` (sdk-comtrade) — ported to fifteen `Listed`,
    the ten value lists first in the order of their class names, its fetches building each
    list as it does now with `_reconcile`, `SUPPLEMENTS`, `EVIDENCE`, the spec lists read
    from the snapshot and the models' check, the origins its README keeps by hand declared,
    `packaged=[*PACKAGED_LISTS, *PACKAGED_TABLES]` and its client passed to `run` — the frame
    writes its files, its rows and its `enums.py` byte for byte as the script does today.
    `scripts/refresh_reference.py` (sdk-eurostat) — ported to nineteen `Listed` whose fetches
    build the TOC with `TocParser` and each codelist at the wrapper's `retrieved_at`,
    `lists.json` and the samples written in `after`, `--samples` and `--only` by a codelist's
    id read before the call, and `packaged=PACKAGED_LISTS` — as above, and its empty
    `enums.py` stays as committed.
    `scripts/refresh_reference.py` (sdk-faostat) — ported to fifteen `Listed` of
    `getCodeList`, `param` the dimension and the origin its path, `packaged=PACKAGED_LISTS`,
    and its count of logins kept around the call — as above, its empty `enums.py` as
    committed.
    `scripts/refresh_reference.py` (sdk-usda-esmis) — ported to two `Listed` whose fetches
    build the agencies and the walk of the publications as now, stamped at their first
    request, their origins made from the list and its note, its client passed to `run` and
    `packaged=[*PACKAGED_LISTS, *PACKAGED_TABLES]` — as above, and it gains `--only`,
    `--render-only` and the count of its requests.
    `src/xippios/usda/esmis/params.py` (sdk-usda-esmis) — `PACKAGED_TABLES = ("agency",
    "publication")` beside its empty `PACKAGED_LISTS` of value lists — the frame refuses
    lists the package does not declare, and esmis declares its two tables nowhere today.
    `scripts/refresh_reference.py` (sdk-usda-esr) — ported to four `Listed`, `unitsOfMeasure`
    with `Enumeration(ids="unitId", names="unitNames")`, the origin made from the list,
    `packaged=PACKAGED_LISTS` in place of its own check and
    `quota_header="x-ratelimit-remaining"` — as above.
    `scripts/refresh_reference.py` (sdk-usda-gats) — ported to five `Listed`, each endpoint its
    `OPERATIONS` entry, the origin made from the list, `unitsOfMeasure` with
    `Enumeration(ids="unitOfMeasureId", names="unitOfMeasureName")` and
    `packaged=PACKAGED_LISTS` — as above, and without its origin a list's row names its
    endpoint alone, where its README names the request and the operation.
    `scripts/refresh_reference.py` (sdk-usda-nass) — ported to eleven `Listed`, `fetch_param`
    building each parameter list at the wrapper's `retrieved_at` and `fetch_derived` each
    derived list, each with its origin, `GET /api/get_param_values?param=<param>` for the
    nine parameter lists and the query of each derived list, `CLASS_NAMES`, `_SPELLED_OUT`
    and the dollar rule as `Enumeration` fields, `columns.csv` parsed in `before` and written
    in `after` on a full run, its read timeout set around the call, and
    `packaged=[*PACKAGED_PARAMS, *DERIVED_LISTS]` — as above, and without the origins
    `--render-only` rewrites the eleven rows of `reference/README.md` to the bare endpoint
    (https://github.com/xippios/sdk-usda-nass/issues/86).
    `scripts/refresh_reference.py` (sdk-usda-psd) — ported to five `Listed`, the two id lists
    with their `Enumeration(ids=..., names=...)`, the origin made from the list and
    `packaged=PACKAGED_LISTS` in place of its own check — as above, and it gains `--only` and
    the count of its requests.
    `scripts/refresh_reference.py` (sdk-usda-wasde) — ported to four `Listed` whose fetches
    build the lists from one download through xippios-usda-esmis, whose client it passes to
    `run`, the origins made from each list's note, the manifest written in `after`, `--keep`
    and `--from` read before the call, and `packaged=PACKAGED_LISTS` in place of its own
    check — as above, and it gains `--only`, `--render-only` and the count of its requests.
    `tests/test_scripts.py` (sdk-comtrade) — `test_refresh_reference_help_prints_usage_and_stops`
    and `test_refresh_reference_render_only_changes_nothing` load the copy's parser and run,
    and break with it gone: the first reads the frame's usage, the second runs `--render-only`
    through `run` — core's tests hold the frame's command line and render.
    `tests/test_refresh_reference.py` (sdk-eurostat, sdk-faostat, sdk-usda-esr,
    sdk-usda-gats, sdk-usda-nass) — the tests that call the copy's `main`, `refresh`,
    `render`, `module`, `metered`, `with_provenance` or `selected` break with it gone and are
    dropped: the run, `--only`, `--render-only`, the meter, the render and the provenance
    rows. The tests of a source's own fetches and hooks stay, sdk-eurostat's of `read_toc`,
    `toc_list` and the codelists, sdk-faostat's of its login count and sdk-usda-nass's of
    `columns_from_snapshot` and its read timeout — core's `tests/refresh/test_reference.py`
    holds the frame's parts.
    `tests/test_params.py` (sdk-usda-esr) —
    `test_the_refresh_script_names_each_lists_upstream_operation` reads the copy's `LISTS`,
    `TABLES` and `ID_LISTS` and breaks with them gone: it reads the port's `Listed`
    endpoints in their place — the operation each list names stays held.
- `xippios.core.testing.built_answers`, which a source collects with one line in
  `tests/test_built_answers.py`, fails on each answer that a test builds or serves at another
  URL, and each body it hands to the package's code, where no mark names its kind of §10 or
  that it is an input of the test, and names the file and the line. Its census, in the same run
  and after every other test, fails a test whose replay answered another request than the
  recorded one without naming the third kind, compared through the recording's redaction. §10
  states the mark, its reach, the input's sentence, which an exchange that a function of the
  module returns to the recorder and the frame's `Response` take, and the census, and the
  collecting module declares the source's own `READERS` and its table `ALLOWED`.
  (ADR-0049, §10, https://github.com/xippios/sdk-core/issues/344, https://github.com/xippios/sdk-core/issues/439)
  - Hand-apply: `tests/test_built_answers.py` — the collecting line,
    `from xippios.core.testing.built_answers import *  # noqa: F403`, which sdk-template
    renders, with `READERS` and `ALLOWED` where the source needs them — the check reaches no
    source before it holds the line.
    `tests/test_built_answers.py` (sdk-cashctrl) — its own check replaced by the collecting
    line, with `READERS = frozenset({"merge_custom"})` and its one entry of `ALLOWED` as it
    stands — core holds the check, and its reader finds the same places in every module.
    `tests/replay_census.py` (sdk-cashctrl) — deleted — the plugin takes the census in the
    same run.
    `tests/*.py` (sdk-usda-esmis 10, sdk-eurostat 31, sdk-usda-psd 20, sdk-usda-nass 20,
    sdk-comtrade 27, sdk-faostat 38, sdk-usda-wasde 14, sdk-usda-gats 40, sdk-usda-esr 34,
    sdk-x 52, sdk-google-mail 49) — every place marked with `§10` and its kind, or as an input
    of the test, the counts measured on 2026-11-21 and an upper bound of the places without a
    mark alone, and every test that the census fails, whose replay answered another request,
    marked as the third kind or narrowed, which those counts leave out: the trial of the
    release counted 6 in sdk-google-mail, 4 in sdk-comtrade, 24 in sdk-usda-nass, 5 in
    sdk-usda-esr, 11 in sdk-x and none in sdk-cashctrl. Of the places, an exchange that a
    function of the module returns to the recorder, in sdk-google-mail's recorder tests, and
    the frame's `Response`, in a test of a hook, may take the input's sentence, and four of
    sdk-google-mail's six census tests answer their recordings once its two write fixtures are
    recorded again (https://github.com/xippios/sdk-core/issues/439) — the collected check
    fails on each place without its mark, and the census on each such test
    (https://github.com/xippios/sdk-core/issues/435).
- `assert_write_tools` holds what a write task's preview shows, in two parts, each off by
  default: `preview_reads=True` fails a write task unless its `Result` has exactly one member
  tagged `performed: Literal[False]`, the preview, that declares `reads: list[str]`, and
  `dry_run=` with `sent=`, the `respx` router, calls each write tool without `confirm` and
  fails a preview that sent a request other than a read, or whose `reads` is not empty exactly
  when it sent none. A read is a `GET`, `HEAD` or `OPTIONS` request unless `is_read=` says
  otherwise. Conventions §8 state that a preview sends no write, that whether it reads first
  is the tool's, said in its docstring with the read's cost, and that it carries `reads`.
  (ADR-0050, §8, https://github.com/xippios/sdk-core/issues/182, https://github.com/xippios/sdk-core/issues/369)
  - Hand-apply: `src/xippios/cashctrl/models.py` (sdk-cashctrl) — the package's own
    `WritePreview` declares `reads: list[str]`, the operations its preview read, and it and
    `WriteResult` stay the package's, since core provides no preview model — the field that
    `preview_reads=True` holds.
    `src/xippios/cashctrl/tasks_write.py` (sdk-cashctrl) — `_preview` sets `reads` from the
    read it made. The eight previews that read their record once with `GET`, the updates and
    deletes of journal entries, persons, orders and order book entries, name its `read.json`,
    such as `["journal/read.json"]`. The six that send no request, the four creates,
    `update_order_status` and `create_order_payment`, set `[]`. Each of the fourteen
    docstrings says whether its preview reads and what the read costs, the eight that their
    preview reads the record once with its `read.json`, one request, and the six that their
    preview sends no request — the rule of §8, which leaves whether a preview reads to the
    source.
    `tests/test_tasks_write.py` (sdk-cashctrl) — `test_the_write_server_serves_write_tasks_only`
    passes `preview_reads=True`, and `dry_run=` with `sent=respx_mock` at the source's choice,
    the eight reads served by their routes and no `is_read`, since it reads with `GET` and
    writes with `POST` — it fails while `WritePreview` lacks `reads`.
    `src/xippios/google/mail/models.py` (sdk-google-mail) — the package's own
    `ComposePreview` and `ActionPreview` declare `reads: list[str]` and stay the package's,
    since core provides no preview model — the field that `preview_reads=True` holds.
    `src/xippios/google/mail/tasks_write.py` (sdk-google-mail) — each of the five previews
    sets `reads` to the operations it read. As the code reads on 2026-11-21, that is
    `["gmail.users.messages.get"]` for the preview of a reply by `create_draft` or
    `send_message` and `[]` for the others, since the previews of `delete_draft`,
    `modify_message` and `trash_message` are built from the arguments alone and send no
    request. Each of the five docstrings says whether its preview reads and what the read
    costs, the two that compose that a reply's preview reads the original once, 20 quota
    units, and the other three that their preview reads nothing — the rule of §8, which
    leaves whether a preview reads to the source.
    `tests/test_tasks_write.py` (sdk-google-mail) —
    `test_the_write_server_serves_the_write_tasks_only` passes `preview_reads=True`, and
    `dry_run=` with `sent=respx_mock` at the source's choice, with an `is_read` that takes the
    token request, a `POST`, that a reply's read sends first — it fails while the two previews
    lack `reads`.
- `xippios.core.testing.live` compares each packaged list with the list upstream serves now in
  the nightly run, and a source collects it in `tests/test_live.py` with one line beside
  `LIVE_LISTS`, each compared list with its `PackagedCodes` and the function that fetches it,
  and `NO_LIVE_LIST`, each list left out with its reason. A code gone, new or changed fails the
  run, the failure names codes and never records, and `assert_list_current(codes, current, *,
  packaged=None)` is the assertion underneath. The family check fails at once a packaged list
  that stands in neither declaration and an entry that names no packaged list.
  (ADR-0055, §10, https://github.com/xippios/sdk-core/issues/319)
  - Hand-apply: `tests/test_live.py` (sdk-usda-esr) — delete `LISTS` and
    `test_packaged_list_equals_the_live_list`, collect `xippios.core.testing.live` and declare
    `commodities`, `countries`, `regions` and `unitsOfMeasure` in `LIVE_LISTS`, each with its
    `PackagedCodes` and its `api` wrapper — the copy core now holds, and
    `test_family_every_packaged_list_is_declared_for_the_live_run` fails without the
    declaration.
    `tests/test_live.py` (sdk-usda-psd) — delete `LISTS` and
    `test_packaged_list_equals_the_live_list`, collect the module and declare `commodities`,
    `commodityAttributes`, `countries`, `regions` and `unitsOfMeasure` in `LIVE_LISTS` with
    their `api` wrappers — the copy core now holds, and the family check fails without it.
    `tests/test_live.py` (sdk-usda-gats) — delete `_keyed`, `LISTS` and
    `test_packaged_list_equals_the_live_list`, collect the module and declare
    `HS6Commodities`, `countries`, `customsDistricts`, `regions` and `unitsOfMeasure` in
    `LIVE_LISTS` with their `api` wrappers — the copy core now holds, and the family check
    fails without it.
    `tests/test_live.py` (sdk-comtrade) — delete the comparisons of `test_list_reporters_live`,
    `test_list_partners_live`, `test_list_codes_live` and `test_list_classifications_live`,
    collect the module and declare `Reporters`, `partnerAreas`, `motCode` and
    `ListofReferences` in `LIVE_LISTS`, each fetched from `api.reference_rows` and read
    through its model, as `scripts/refresh_reference.py` writes the list, and not compared as
    the payload, whose `id` stands where the packaged `motCode` list has `motCode` and whose
    `"True"` the packaged `TradeDataItems` holds as `true`, and each of its eleven other lists
    in `LIVE_LISTS` or in `NO_LIVE_LIST` with its reason, as its patch chooses, the four taken
    from the specification in `NO_LIVE_LIST` — the copy core now holds, and the family check
    fails without the declaration (https://github.com/xippios/sdk-comtrade/issues/60).
    `tests/test_live.py` (sdk-usda-esmis) — delete
    `test_the_packaged_agency_table_matches_upstream_live`, collect the module and declare
    `agency` in `LIVE_LISTS` with `api.agency_find_all`, and `publication` in `LIVE_LISTS`, at
    101 requests a fetch, or in `NO_LIVE_LIST` with its reason, as its patch chooses — the copy
    core now holds, and the family check fails without the declaration.
    `tests/test_live.py` (sdk-usda-wasde) — `vocabulary.differences` in `test_list_tables_live`,
    `test_list_commodities_live` and `test_list_regions_live` → `assert_list_current(codes,
    current, packaged=...)`, both sides masked as today, and `table`, `commodity`, `region` and
    `attribute` in `NO_LIVE_LIST`, each reason naming the test that compares it or why none
    does — the lists come from the session's release file, which no entry of `LIVE_LISTS`
    fetches, and the family check fails without the declaration.
    `src/xippios/usda/wasde/_vocabulary.py` (sdk-usda-wasde) — delete `differences` and the
    functions that name its rows — the copy core now holds.
    `tests/test_live.py` (sdk-faostat) — delete the removed-codes assertion of
    `test_list_elements`, collect the module and declare `element_QCL` in `LIVE_LISTS` with a
    fetch of `api.get_code_list.get_code_list("en", "element", "QCL")`, and each of its
    fourteen other tables in `LIVE_LISTS`, 14 more keyed requests a night, or in `NO_LIVE_LIST`
    with its reason, as its patch chooses — the family check fails without the declaration.
    `tests/test_live.py` (sdk-usda-nass) — collect the module and declare the nine lists of
    `PACKAGED_PARAMS` in `LIVE_LISTS`, 9 keyed requests a night, or in `NO_LIVE_LIST` with
    their reasons, as its patch chooses, and `progress_stages` and `condition_categories` in
    `NO_LIVE_LIST`, since no endpoint serves a derived list — the family check fails without
    the declaration.
    `tests/test_live.py` (sdk-eurostat) — collect the module and declare its nineteen packaged
    lists in `LIVE_LISTS`, 15 more files a night, or in `NO_LIVE_LIST` with their reasons, as
    its patch chooses — the family check fails without the declaration.
- `newer_than(since, items, *, released, read)` keeps the items released strictly later than a
  `since` that takes back a `meta.vintage`, read by the source's reader of its vintage text, and
  `naive_time` is core's reader of a release time printed without a zone, a date alone its
  midnight, which refuses a zone and an unreadable text with `InvalidRequestError`. The task
  still sets `meta.vintage` and `meta.published_at` from the whole answer and reads `since`
  before its request. An item without a release time is kept, since it cannot be shown to be
  no newer, and a release that does not compare with what the reader gave raises `TypeError`
  naming both, a fault of the source's code.
  (ADR-0052, §4, https://github.com/xippios/sdk-core/issues/318)
  - Hand-apply: `src/xippios/usda/esr/tasks.py` (sdk-usda-esr) — `_since` and `_SINCE_EXAMPLE`
    → `read_since = partial(naive_time, source=SOURCE)`, called on `since` before the
    request, and the filter of `get_release_dates` → `newer_than(since, releases,
    released=lambda release: release.release_time_stamp, read=read_since)` — the copy core
    now holds.
    `tests/test_tasks.py` (sdk-usda-esr) — the prefix that
    `test_since_is_refused_before_the_request` and `test_release_dates_since_over_mcp` assert
    → core's, `since must be the meta.vintage text of an earlier call, an ISO date and time
    without a time zone such as '2026-10-06T08:00:00'`, in place of the prefix that names
    `get_release_dates` and ESR's example, the class still `InvalidRequestError` and the
    reasons `it is not an ISO date and time` and `it carries a time zone` kept — the refusal
    is core's wording now.
    `src/xippios/usda/psd/tasks.py` (sdk-usda-psd) — the `since` test in the filter of
    `get_release_dates` and the all-or-nothing check of `get_latest_release` →
    `newer_than(since, ..., released=_release, read=validate_since)`, with `validate_since`
    still called before the request — the copy core now holds, its wording unchanged.
- `ResultCap(paged=True)` gives an MCP tool the adapter's own `offset`, the rows of the answer
  already shown, so the task runs again and the note of a cut answer names the call for the
  next rows, `continue with offset=200`. `ResultCap(keep="last")` keeps the newest rows of a
  series ordered oldest first, and its `offset` counts from the last row, so a continuation
  walks to older rows. Both default to what every cap does today, a tool without them
  declares no `offset` and writes its notes as before, and a write task or a task that takes
  `offset` itself is refused a paged cap.
  (ADR-0047, §8, https://github.com/xippios/sdk-core/issues/314)
  - Hand-apply: `src/xippios/cashctrl/tasks.py` (sdk-cashctrl) — `paged=True` in `MCP_CAPS`
    for `list_accounts`, `list_cost_centers`, `list_custom_fields` and the other lists that
    upstream returns whole, the four lists that record `start` left as they are — their cut
    lists reach the last row over MCP (https://github.com/xippios/sdk-cashctrl/issues/87).
    `src/xippios/comtrade/tasks.py` (sdk-comtrade) — `paged=True` in `MCP_CAPS` for
    `get_world_trade`, `get_data`, `get_data_availability`, `get_bilateral_data` and
    `get_mirror_flows` — each cut answer reaches its last row
    (https://github.com/xippios/sdk-comtrade/issues/35).
    `src/xippios/eurostat/tasks.py` (sdk-eurostat) — `paged=True, keep="last"` for
    `get_series`, and `paged=True` for `get_data` where its answer is a list of rows or a
    model of one list — a series shows its latest period first
    (https://github.com/xippios/sdk-eurostat/issues/51).
    `src/xippios/faostat/tasks.py` (sdk-faostat) — `paged=True` for `get_data`, `list_items`
    and the other list tools, `keep="last"` for `get_series` — the notes that named
    `page_number` or a raised bound shrink to the filters
    (https://github.com/xippios/sdk-faostat/issues/32).
    `src/xippios/google/mail/tasks.py` (sdk-google-mail) — no entry, since `get_thread` keeps
    its `start` and `get_message` is one record, which a paged cap does not reach — its notes
    stay as they read (https://github.com/xippios/sdk-google-mail/issues/38).
    `src/xippios/usda/esmis/tasks.py` (sdk-usda-esmis) — `paged=True` for
    `list_publications`, which reads the packaged table, the three tools that take `page`
    left as they are — all 2,008 rows of one agency are reachable
    (https://github.com/xippios/sdk-usda-esmis/issues/34).
    `src/xippios/usda/esr/tasks.py` (sdk-usda-esr) — `paged=True, keep="last"` for
    `get_exports`, whose every-country answer is one request, and `keep="last"` alone for
    `get_weekly_series`, which stays unpaged since a second run spends one request per market
    year, up to 11 — the newest weeks come first
    (https://github.com/xippios/sdk-usda-esr/issues/28).
    `src/xippios/usda/gats/tasks.py` (sdk-usda-gats) — `paged=True` for the sixteen cut tools
    its issue counts, `get_census_exports` among them, and `keep="last"` for the three series
    tools — each continuation downloads the answer again, since no data answer is cached
    (https://github.com/xippios/sdk-usda-gats/issues/32).
    `src/xippios/usda/nass/tasks.py` (sdk-usda-nass) — `paged=True` for `list_param_values`,
    nine of whose lists are packaged and the rest one keyed call, `get_data` left unpaged,
    whose second run split by year spends up to 41 keyed calls that are never cached, and
    `get_county_yield`, `get_county_production` and `get_census_farms` paged only where one
    run is one keyed call — a list past 1,000 values reaches its last value
    (https://github.com/xippios/sdk-usda-nass/issues/55).
    `src/xippios/usda/psd/tasks.py` (sdk-usda-psd) — `paged=True` for `get_latest_release`,
    `get_data`, `get_release_dates` and `get_time_series`, and `keep="last"` for the two
    ordered oldest first where the patch keeps the newest — every cut answer reaches its last
    row (https://github.com/xippios/sdk-usda-psd/issues/31).
    `src/xippios/x/tasks.py` (sdk-x) — no entry, since X bills every page that a second run
    fetches, and a page with two lists stays a preview — its notes stay as they read
    (https://github.com/xippios/sdk-x/issues/35).
    `tests/test_org_lock.py` (sdk-cashctrl) —
    `test_the_bound_read_server_reaches_the_bound_organisation_only` reads that
    `cashctrl_list_currencies` takes `offset` where it read that it takes no arguments — the
    refusal of an argument that a tool does not declare names those it takes, a paged tool's
    `offset` among them (https://github.com/xippios/sdk-cashctrl/issues/134).
    `tests/test_tasks.py` (sdk-usda-esr, sdk-usda-psd, sdk-usda-nass, sdk-usda-gats) — the
    refusal of an undeclared argument names `offset` last among the arguments of a paged tool,
    in `test_the_adapters_refuse_a_bad_argument_before_the_task_runs` for sdk-usda-esr's
    `get_exports` and sdk-usda-psd's `get_data`, and in
    `test_a_tool_error_answer_is_flagged_and_an_undeclared_argument_refused` for
    sdk-usda-nass's `list_param_values` and, where it is paged, sdk-usda-gats's
    `list_countries` — as above (https://github.com/xippios/sdk-usda-esr/issues/59,
    https://github.com/xippios/sdk-usda-nass/issues/86).
    `tests/test_contract.py` (sdk-faostat) —
    `test_a_tool_refuses_an_argument_it_does_not_declare` reads that `list_domains` takes
    `search, offset` where it is paged — as above.
- `record`, `record_sync` and `fixture_from_response` take `rewrite=`, a source's own step, a
  `Rewrite` of `xippios.core.testing`, that returns the scrubbed `Fixture` rewritten with the
  values it replaced, and nothing is written
  while one of those values is left in the URL, a header value, a body or a string decoded from
  a JSON body. The order is the scrub, the step, the check and the one write, and `send_once`
  and `send_once_sync` send a recording's one request without the write, so no recorder builds
  a client for one attempt.
  (ADR-0048, §10, https://github.com/xippios/sdk-core/issues/322, https://github.com/xippios/sdk-core/issues/281, https://github.com/xippios/sdk-core/issues/439)
  - Hand-apply: `scripts/record_fixture.py` (sdk-x) — deletes the client built with
    `RetryPolicy(max_attempts=1)`, `exchange`, `survivors`, `_strings`, `_masked` and its calls
    of `fixture_from_response` and `write_fixture`, and records with
    `record_sync(client, ..., rewrite=step)`, the step running `unknown_answered`, `rewrite` and
    the 256 KiB test and returning the values `rewrite` replaced, stripped. It keeps the command
    line, `refusal` with `ADMITTED` and `WRAPPERS`, the estimate, `--wrong-key` as `auth=`, the
    summary and the rewrite rules — core runs the step and checks its values.
    `tests/test_record_fixture.py` (sdk-x) — the two tests of `survivors` assert the refusal of
    `fixture_from_response(..., rewrite=step)`, which names the place, `response body`, where
    `survivors` named the key's path — the check and its message are core's.
    `scripts/record_fixture.py` (sdk-google-mail) — the single exchange sends with
    `send_once_sync` through the demo account's client, the token request with `auth=None` and
    `--garbage-bearer` as `auth=`, and builds its fixture with
    `fixture_from_response(response, scrub=..., rewrite=step)`, the step running `rewrite` and
    `check` and raising `ValueError` on a leak, while a task's exchanges pass the same step
    through `record_task_sync`. It keeps `MessageScrub`, the text rules, `check`, the command
    line and the write safety rule, and deletes `recording_client` with its capture of a task,
    as the note of `record_task` says (https://github.com/xippios/sdk-core/issues/174) — the
    single exchange needs no client of its own, and core records the exchanges of a task.
    `scripts/record_fixture.py` (sdk-cashctrl) — deletes `recording_client`, sends with
    `send_once_sync(client_for(DEMO), ...)`, `--wrong-key` as `auth=`, and passes
    `TenantScrub(...).apply` as the step of `fixture_from_response(..., rewrite=...)`, which
    returns the pair of the rewritten fixture and no value of its own, `(rewritten, [])`, since
    its verify by pattern refuses what survives, the subdomain in any case among them. It
    keeps `TenantScrub` with its verify by pattern, `check`, the reminder after a write, the
    guards, whose reads of `order/read.json` and `order/bookentry/read.json` are sent once by
    `send_once` through the demo organisation's own client, which retries a 5xx, a read that
    core refuses as a 1xx or 3xx refusing the write, and its refusal of another 2xx and of a
    binary body at a file path — the one-attempt client and the refusal of a 1xx or 3xx are
    core's, and a step that returns the fixture alone raises `TypeError`.
    `tests/test_record_fixture.py` (sdk-cashctrl) — `test_the_recording_client_never_retries`
    goes with `recording_client`, `test_a_5xx_is_recorded_after_one_request` sends through
    the demo organisation's own client, `test_secrets_are_redacted_plain_and_percent_encoded`,
    `test_the_host_then_the_secrets_then_the_rewrite` and
    `test_the_verify_passes_a_clean_fixture` unpack the pair that `apply` returns, and the
    redirect of `test_a_file_path_writes_no_answer_but_an_error_or_a_refusal` asserts the
    refusal of `send_once`, which names the method, the path and the status, where the
    recorder's own check of a file path's answer named the file path — the recorder builds no
    client of its own, `send_once` refuses the 302 before that check reads it, and
    `test_an_order_write_naming_an_unmarked_or_unreadable_order_is_refused` holds one read of
    each order, which a guard that reads through the retrying client exceeds
    (https://github.com/xippios/sdk-cashctrl/issues/134).
    `scripts/cut_sample.py` (sdk-usda-wasde) — `fetch` sends with
    `send_once(AsyncClient(config), chosen.url)` in place of the client built for one attempt
    and `client.request(..., raise_on_error=False)`, and keeps its refusal of every status but
    200, its samples, its sha256 test and `write_download_fixture` — the one send is core's.
- `xippios.core.refresh` holds the frame of a source's `scripts/refresh_upstream.py`: the
  script declares a `Snapshot` with its pages, its attribution and its hooks and calls
  `run(snapshot)`, and the fetch, the attribution check, which reads an image's alternative
  text and passes a statement recorded with a link only as the text of that link,
  `FETCHED.md`, the write and `--check` are core's, in the standard library alone. Hooks
  carry what some sources do beyond the template's skeleton: `Credentials` for keyed samples
  with `--keyless`, a file kept as recorded, one page split into several files, a second
  origin after a 403, a wait on a 429, a section of the source's own and a note made from
  the answer. `FETCHED.md` takes one form in every source, each ETag in a code span on a row
  with the allowlist mark and the table `Not fetched` under its heading even when it has no
  row.
  (ADR-0046, §3, https://github.com/xippios/sdk-core/issues/320,
  https://github.com/xippios/sdk-core/issues/340,
  https://github.com/xippios/sdk-core/issues/415,
  https://github.com/xippios/sdk-core/issues/425,
  https://github.com/xippios/sdk-core/issues/437)
  - Hand-apply: `scripts/refresh_upstream.py` — ported to a `Snapshot` declaration run by
    `xippios.core.refresh.run`, its `# /// script` block dropped, its frame code deleted
    and its own code kept as hooks: sdk-comtrade
    `linked` for the bundle and its products, `reduce` for the Help Center articles, `note`
    for the note that each article's and product file's answer gives and `sections` for
    "Products found", sdk-eurostat `quota_wait`, `keep_recorded` with
    `canonical` for its WADL, `pause=5.0` and `reduce`, sdk-faostat `credentials` with its
    samples `keyed`, `reduce` for the terms, `note` for its checks and notes and `canonical`
    for `processing_time`, sdk-google-mail `reduce` alone, every note of its pages static,
    sdk-usda-esmis `linked` for
    the newest release and `reduce` for the calendar excerpt, its followed redirect to
    another host recorded by its status, sdk-usda-esr, sdk-usda-gats and sdk-usda-psd
    `note` and `linked` for the FAS portal kit, `reduce` for their part of the shared
    document and `sections` for how their parts of the two documents compare, which needs
    both rows, sdk-usda-nass `reduce` and a `vocabulary` of the phrases on its api page that
    state nothing new, sdk-usda-wasde `origin` for USDA's CDN origin,
    `linked` and `reduce`, and sdk-x `canonical` for its scope lists and `reduce`, its
    footer's page declared without a file and with `stable=False`, since the frame searches a
    page whole. sdk-google-mail, sdk-usda-wasde and sdk-x check each page's title in `reduce`
    from a table of their own, since core's `Page` holds no title, and sdk-faostat and
    sdk-usda-esmis keep their check of their YAML document's `info` in a hook, since the
    frame parses a JSON document alone. Each `info.license`, `info.termsOfService` and
    `info.contact` that a JSON document holds is recorded as a `Statement` from it, sdk-x's
    `info.contact` among them — the
    frame's rules reach a source through core and no longer through twelve copies, the
    source's page files stay byte for byte as its hooks make them, and the frame stops on
    such an `info` field that the attribution does not record
    (https://github.com/xippios/sdk-core/issues/435).
    `scripts/refresh_upstream.py` (sdk-cashctrl) — ported with `split` for its one page,
    its word check inside it, `note` for the files that keep a nested table as HTML and
    `sections` for its vendor examples, its attribution recording "Terms of Service" from
    its page with its link to https://cashctrl.com/en/about/terms, which the error handling's
    text links, and its footer's copyright notice from its page, which the frame reads in the
    logo's alternative text and checks on every run, its own check of the notice in `split`
    deleted, and six things of its script given up: `--from-file`, its
    run from a saved copy of the page that spends no request, since the frame takes no
    option of a source's own, its own User-Agent, which names its repository, for the
    family's, its request for the page gzipped, since the frame asks for each page as it
    is, at the cost of a larger transfer and no byte of its files, the removal of an
    entry's file at the top of `docs/upstream/` once the table of contents drops the entry,
    which the frame makes in the subdirectories it writes to alone, so the port puts its
    entries under one or removes such a file by hand, `--check` naming no leftover, the
    fragment of its entry in each split file's row of `FETCHED.md`, `index.html#/order`,
    since the frame's row of a file split from a page names the page's URL, the file's
    first line keeping the fragment, and its check that the notice stands in the footer's
    logo, since the frame checks the notice on the page and tells no part of a page apart —
    the frame carries none of the six while one source alone needs it, and stops on the link
    while the attribution does not record it
    (ADR-0023, decision 2, ADR-0046, decisions 2 and 7,
    https://github.com/xippios/sdk-cashctrl/issues/134).
    `docs/upstream/FETCHED.md` — rewritten once by the first run of the ported script, in
    the frame's form, every row with an ETag gaining the code span and the mark and the
    403 rows moving to `Not fetched`, a run that stops until the attribution records what it
    finds in an image's alternative text or a linked statement's words outside its link,
    which no offline run shows — the frame writes it alone (ADR-0028, decision 4,
    ADR-0046, decision 7).
    `tests/test_refresh_upstream.py` — its tests of what the frame now does, the render of
    `FETCHED.md` with its sentences, the row of `OBSERVED.md` and the table `Not fetched`,
    the write with the removal of a file no longer produced, and `--check` with its
    comparison of the committed `FETCHED.md`, deleted with the copy, since core's
    `tests/refresh/test_upstream.py` holds each, and its tests of the source's own hooks and
    of what its `Snapshot` declares kept, calling the hooks or reading the declaration, as
    `docs/handover.md` names each test per source — the tests call `render_fetched`, and
    all but sdk-eurostat's `write_snapshot` and `Response`, which the port deletes from the
    script, and §15, items 3 and 4, delete a copy with its tests.
- Where a source keeps `docs/upstream/OBSERVED.md`, the family check holds it to three rules
  and fails at once: `FETCHED.md` lists the file in a row of its own at any width, every note
  ends with a paragraph that opens with `Probe: <date>` or `Observed: <date>`, and every file
  that a code span of the file cites from the repository's root exists. A source without the
  file passes all three. sdk-eurostat fails the row until its patch writes it.
  (ADR-0044, §3, https://github.com/xippios/sdk-core/issues/348)
  - Hand-apply: `tests/test_observed.py` (sdk-usda-esmis) — delete
    `test_fetched_md_lists_observed_md_in_a_row_of_its_own` and
    `test_every_note_ends_with_its_probe_and_its_date`, and keep
    `test_every_recording_a_note_cites_is_a_fixture`, whose bare fixture names the family
    check does not read — the family check holds the row and the probe's label and date.
    `tests/test_observed.py` (sdk-usda-wasde) — delete
    `test_fetched_md_lists_observed_md_in_a_row_of_its_own` and the label and date of
    `test_every_note_ends_with_what_it_was_observed_in_and_its_date`, and keep its cited file
    in each note, `test_every_file_a_note_was_observed_in_exists` for the release files and
    the paths under `docs/upstream/`, `test_the_layouts_name_the_release_files_they_were_written_from`
    and `test_the_notes_are_observed_md_and_no_layout_md_remains` — the family check holds the
    row, the label and the date.
    `tests/test_observed.py` (sdk-usda-esr) — delete `test_every_file_the_notes_cite_exists`,
    `test_fetched_md_lists_observed_md_in_a_row_of_its_own` with its sentence of
    `FETCHED.md`, the copy's "Nothing here was edited by hand", which the first run of the
    ported snapshot script words as the frame does, and the label and date of
    `test_every_note_ends_with_its_probe`, and keep each probe's operation, recording or
    request and the dates of its recordings, the pointers of
    `test_the_rules_point_to_the_notes` and `test_no_probe_stands_outside_the_notes` — the
    family check holds the row, the label and date and the cited files, and the whole of
    `FETCHED.md` from that first run on.
    `tests/test_observed.py` (sdk-cashctrl) — delete `test_every_file_the_notes_cite_exists`,
    `test_fetched_md_lists_observed_md_in_a_row_of_its_own` with its row as the file's last
    line and its sentence, the copy's form, which the first run of the ported snapshot script
    replaces with the frame's, its row standing before `Not fetched`, and the label and date
    of `test_every_note_ends_with_its_probe`, and keep the count of 20 notes, each probe's
    operation, recording or answer not kept and the dates of its recordings, the documented
    operations, the pointers and `test_the_package_keeps_no_probe` — the family check holds
    the row, the label and date and the cited files, and the whole of `FETCHED.md` from that
    first run on.
    `tests/test_refresh_upstream.py` (sdk-faostat) — delete
    `test_every_file_a_note_cites_exists` and the label and date of
    `test_every_note_ends_with_its_probe_its_date_and_its_operation`, and keep its count of 12
    notes and each probe's operation or request — the family check holds the label and date and
    the cited files.
    `docs/upstream/FETCHED.md` (sdk-eurostat) — the row of `OBSERVED.md`, which
    `scripts/refresh_upstream.py` writes at its next run —
    `test_family_fetched_md_lists_observed_md_in_a_row_of_its_own` fails without it.
- `PackagedList.codes(code, name=None, *, fold_case=False, list_name=None, source=None)`
  declares a packaged list's code field, name field and folding once, and the `PackagedCodes`
  it returns checks an argument in one call, `check(param, value, *, hints=None,
  otherwise=None, closest=None, reason=None)`, which returns the value as given or raises
  `UnknownCode`. A value of the other type than the list's codes is refused with
  `InvalidRequestError`, which names the integer or the text to pass, or for another text the
  codes the source's strategy names, else those whose name holds it, and then the reason.
  `names`, `name_of` and `in` read the declared list as the check compares it.
  (ADR-0045, §5, https://github.com/xippios/sdk-core/issues/313,
  https://github.com/xippios/sdk-core/issues/418, https://github.com/xippios/sdk-core/issues/432)
  - Hand-apply: `src/xippios/usda/esr/params.py` (sdk-usda-esr) — `_codes` and
    `_validate_code` → a declaration per list and `check(param, value, closest=_closest,
    reason=_REASON)`, `_closest` taking a `Mapping`, and a text, for which it returns no pair
    so that core names the codes by name — the copy core now holds, and the tests of a text
    given for an integer code take core's wording.
    `src/xippios/usda/psd/params.py` (sdk-usda-psd) — `_codes` and `_validate_code` → a
    declaration per list and `check(param, value, hints=COUNTRY_HINTS, reason=...)`, and
    `validate_attribute_id` → `check` on the integer list — the copy core now holds.
    `src/xippios/usda/nass/params.py` (sdk-usda-nass) — `_packaged` and `_check_value` → a
    declaration per parameter with `fold_case=True` and `check(param, value,
    otherwise=..., reason=...)` — the copy core now holds.
    `src/xippios/usda/gats/params.py` (sdk-usda-gats) — `_codes`, `validate_country_code` and
    `validate_customs_district_id` → `check(param, value, closest=..., otherwise=...,
    reason=...)` — the copy core now holds.
    `src/xippios/comtrade/params.py` (sdk-comtrade) — the `UnknownCode` branches of
    `_check_list` and `_check_areas` → `check`, with `fold_case=True` for `customsCode` and
    without it for `motCode`, the area codes converted to integers first, while an unknown
    `flowCode` stays one of the problems gathered into one `InvalidRequestError` — the copy
    core now holds (https://github.com/xippios/sdk-comtrade/issues/60).
    `src/xippios/faostat/tasks.py` (sdk-faostat) — `_check_codes` → `check(dimension, code,
    reason=...)` on a declaration with `list_name=` of its table — the copy core now holds.
    `src/xippios/eurostat/tasks.py` (sdk-eurostat) — `_labels` and `_check_code` → `check(param,
    value, hints=..., reason=...)` on a declaration with `list_name=` of its codelist — the
    copy core now holds.
    `src/xippios/usda/wasde/tasks.py` (sdk-usda-wasde) — the refusals of `table` and
    `commodity` → `check(param, value, closest=..., reason=...)`, the closest codes described
    as today — the copy core now holds.
    `src/xippios/usda/esmis/tasks.py` (sdk-usda-esmis) — the check of `agency_acronym` in
    `list_publications` → `check("agency_acronym", agency_acronym, reason=...)` — the copy core
    now holds.
- After a run of the live tests, the testing plugin's summary prints the requests that the
  live tests sent, by host, `requests sent by the live run: 15 (api.example.org: 15)`, so a
  release PR reads its count of live calls from the log of each run. A run that built a
  `Tenants` registry names no host, since a tenant's host names the tenant. A run whose live
  tests all skip at their setup prints a count of 0, and a run in which no live test was set
  up with the gate open prints nothing new.
  (ADR-0030, ADR-0035, https://github.com/xippios/sdk-core/issues/335)

### Changed

- Conventions §12 say what a core patch keeps compatible: a source's package and what its
  callers see, while a check of `xippios.core.testing` that a record makes stricter, a test of
  the family check or the recorder's refusal of an answer, may fail a source's own test at the
  lock's move, and the handover lists each such check of a release. A core PR's ADR may name a
  fourth reason for code with one consumer beside the three of ADR-0023, decision 3, the
  maintainer's decision on the closed design question of the step that adds the code, which is
  the reason of `naive_time` and `record_task`. The handover lists the checks of 0.4.1 that a
  source meets at the lock's move, and three records name the maintainer's answer on their
  questions.
  (ADR-0058, ADR-0052, ADR-0057, §12, https://github.com/xippios/sdk-core/issues/455, https://github.com/xippios/sdk-core/issues/456)
- A recorder writes `REDACTED` in place of the value of a field of a request that it must not
  keep and drops none of them, as conventions §10 now say, so that the census of built answers
  compares a replay with its recording key by key. Core's census compares what it compared,
  as strict for every source. (ADR-0048, §10, https://github.com/xippios/sdk-core/issues/439)
  - Hand-apply: `scripts/record_fixture.py` (sdk-google-mail) — `raw` in a write's request
    body written as `REDACTED`, where `MessageScrub` dropped the key, and `check` refusing a
    request's `raw` only where it holds another value — the census reads a key that the
    recording lacks as another body.
    `tests/test_record_fixture.py` (sdk-google-mail) — the assertions on a recorded write's
    request body read `"raw": "REDACTED"` where they read no `raw` — the recorder keeps the
    key.
    `tests/test_tasks_write.py` (sdk-google-mail) — the assertions on the recorded bodies of
    `send_message/ok.json` and `create_draft/ok.json` read `"raw": "REDACTED"` — the recorder
    keeps the key.
    `tests/fixtures/send_message/ok.json` (sdk-google-mail) — recorded again with the changed
    recorder, in a pull request before the adoption, a keyed write on the demo mailbox that
    needs the maintainer's go and a budget — the census names `test_send_message_sends_it` and
    `test_send_message_over_mcp` as answering another body until then.
    `tests/fixtures/create_draft/ok.json` (sdk-google-mail) — recorded again in the same pull
    request and the same run — the census names `test_create_draft_stores_the_message_as_a_draft`
    and `test_create_draft_over_mcp` as answering another body until then.
- sdk-core's pull requests start the organization's checks from one trigger file each,
  `conventions.yml` and `adr-index.yml`, in place of `organization.yml`, and keep their checks
  `conventions / conventions` and `adr-index / adr-index`, while a push to `main` or a
  dispatch starts the review of a range. A variable `WORKFLOW_CONVENTIONS` or
  `WORKFLOW_ADR_INDEX` of `off` switches a check off, and CI and the release train take no
  switch. The release train's workflow is titled `Publish`, which sdk-template copies into
  every source with the rest of `publish.yml`.
  (§13, https://github.com/xippios/sdk-core/issues/407)
- The conventions read version 1.29, which a source's adoption of core 0.4.1 names in its
  fragment. `docs/handover.md` gains "Core 0.4.1" and "Adopting core 0.4.1", which list the
  changes of the release that a source's callers see, each with its issue and the entry that a
  source's changelog takes, and the conventions' rules changed since 1.28, each with what a
  source does for it, and the port of each source as the trial of the release on six sources
  corrected it. The definition of done's Adoption PR block and the review checklist's item 12
  hold an adoption of a core release against both lists of its section.
  (§15, https://github.com/xippios/sdk-core/issues/334, https://github.com/xippios/sdk-core/issues/349,
  https://github.com/xippios/sdk-core/issues/435)
- The recorder refuses an answer of a 1xx or a 3xx status, which is no final answer of its
  operation, on every path: `send_once`, `record` and `fixture_from_response` raise before
  anything is written, the message naming the method, the path, the status and what to record
  instead. A final answer is still kept whatever its status, a 4xx or a 5xx included, and no
  fixture of the twelve sources holds a 1xx or a 3xx.
  (ADR-0048, §10, https://github.com/xippios/sdk-core/issues/364)
  - Hand-apply: `tests/test_record_fixture.py` (sdk-cashctrl) —
    `test_the_host_then_the_secrets_then_the_rewrite`, which hands a built 302 to
    `fixture_from_response` as its input, builds a 200 — `fixture_from_response` refuses a 1xx
    or 3xx, so the test fails at the lock's move
    (https://github.com/xippios/sdk-cashctrl/issues/134).
- The conventions state the cases that the reviews of the sources' adoptions of core 0.4.0
  settled, each as one sentence that cites ADR-0043. An adoption's entry names the core bound,
  the template's tag and the conventions' version as they stand after it, under `breaking`
  where it brings a core minor and `changed` where it brings none, and a release's pull request
  rewords no entry and cites a green run of `live.yml` on the commit of `main` it starts from.
  §10 settles three cases between the kinds of a body that a test serves where it was not
  recorded, and §5 names the two kinds of a source's own messages that name no request.
  (ADR-0043, §5, §10, §12, §15, https://github.com/xippios/sdk-core/issues/377)
- `docs/adr.md` opens each record's line with its anchor, so a link to `docs/adr.md#0014` lands
  on ADR-0014, and lists the records in force first and the superseded ones after them.
  `docs/adr.json` keeps its order. `scripts/adr_index.py` is the version the organization's
  repositories share, byte for byte, and runs as `python3 -I scripts/adr_index.py`.
  (https://github.com/xippios/sdk-core/issues/350)

### Fixed

- The first line of `.github/workflows/publish.yml` cites the release train's standing record,
  ADR-0039, decision 6, where it cited ADR-0018's amendment (b), which ADR-0039 supersedes. No
  step of the workflow changes. sdk-template copies the file from core, so its next adoption of
  core takes the line, and a source gets it from that template release by `copier update`.
  (ADR-0039, §12, https://github.com/xippios/sdk-core/issues/323)

## [0.4.0] - 2026-11-18

### Added

- The fifteen records that carried three amendments or a reversal are restated, each as the
  decision stands, in ADR-0028 to ADR-0042, which supersede ADR-0003, ADR-0004, ADR-0005,
  ADR-0008, ADR-0009, ADR-0010, ADR-0012, ADR-0013, ADR-0014, ADR-0015, ADR-0016, ADR-0018,
  ADR-0019, ADR-0022 and ADR-0024. The old records keep their numbers as history. The
  conventions, now version 1.28, the README, the review checklist, the definition of done and
  core's docstrings cite the standing record, as `ADR-NNNN, decision N`, and a standing
  record's dated point as `ADR-NNNN, amendment YYYY-MM-DD, point x`.
  (ADR-0028, ADR-0029, ADR-0030, ADR-0031, ADR-0032, ADR-0033, ADR-0034, ADR-0035, ADR-0036,
  ADR-0037, ADR-0038, ADR-0039, ADR-0040, ADR-0041, ADR-0042,
  https://github.com/xippios/sdk-core/issues/196, https://github.com/xippios/sdk-core/issues/272)
- Core defines the types of the package contract by which a host serves a source:
  `EnvVar(name_or_pattern, *, secret, required)` from `xippios.core`, a variable the package
  needs, and `ToolSet` from `xippios.core.mcp`, what its `build(**options)` returns: its tasks
  as its lock binds them, caps, instructions, version, `main`'s two hooks, `read_only` and
  `loopback_only`. `build_server(tool_set)` builds a source's server from its tool set,
  `register_tasks(server, tool_set)` registers one on a server a host builds from several,
  and `tool_set.option_defaults()` gives the options its hooks take without a command line,
  or raises `ValueError` for one that has no default. `serve_tenants(server, build, ...)`
  builds a multi-tenant source's bound server from the tool set its `build(lock)` returns,
  named as `server` is.
  (ADR-0023, ADR-0026, §7, §8, https://github.com/xippios/sdk-core/issues/245)
  - Hand-apply: `src/xippios/<package>/_client.py` — declare the variables it reads as
    `EnvVar` entries, in the list sdk-template 0.4.0 renders beside `SOURCE`
    (https://github.com/xippios/sdk-template/issues/81) — the file is the source's own, and a
    host reads the list.
    `src/xippios/<package>/mcp.py` — `server = build_server(SOURCE, [getattr(tasks, name) for
    name in tasks.__all__], version=..., instructions=..., caps=...)` → `build()` returning
    `ToolSet(SOURCE, tool_functions(tasks), caps=getattr(tasks, "MCP_CAPS", None),
    instructions=..., version=..., add_options=..., apply_options=...)`, `server =
    build_server(build())`, and `main` given the tool set's hooks in place of
    `getattr(tasks, "mcp_add_options", None)` — sdk-template 0.4.0 renders it
    (https://github.com/xippios/sdk-template/issues/159), so a host serves what the entry
    point serves.
    `src/xippios/cashctrl/mcp.py` (sdk-cashctrl) — after the serve command's entry, `build`
    (lines 27 to 35) → `def build(lock: TenantLock | None = None) -> ToolSet:` returning
    `ToolSet(SOURCE, bind_tasks(tool_functions(tasks), lock), caps=getattr(tasks,
    "MCP_CAPS", None), instructions=tenant_instructions(INSTRUCTIONS, lock),
    version=__version__)`, the import of `MCPServer` (line 9) deleted and `ToolSet` and
    `tool_functions` imported beside `build_server` (line 10), `server = build()` (line 38) →
    `server = build_server(build())`, and the entry point as that entry writes it,
    `serve_tenants(server, build, TENANTS, noun="organisation", check=check_org)` —
    `serve_tenants` builds the bound server from the tool set.
    `src/xippios/cashctrl/mcp_write.py` (sdk-cashctrl) — after the serve command's entry,
    `build` (lines 27 to 37) → returning `ToolSet(SOURCE, bind_tasks(tool_functions(tasks_write),
    lock), caps=getattr(tasks_write, "MCP_CAPS", None),
    instructions=tenant_instructions(INSTRUCTIONS, lock), version=__version__,
    read_only=False)`, the imports as in `mcp.py` (lines 10 and 11), `server = build()` (line
    40) → `server = build_server(build(), name="xippios-cashctrl-write")`, and the entry
    point `serve_tenants(server, build, TENANTS, noun="organisation", check=check_org)` —
    the bound write server takes its name from `server`, as it does
    today.
    `src/xippios/google/mail/mcp.py` (sdk-google-mail) — after the serve command's entry,
    `build` (lines 35 to 43) → `def build(lock: TenantLock | None = None) -> ToolSet:`
    returning `ToolSet(SOURCE, bind_tasks(tool_functions(tasks), lock), caps=getattr(tasks,
    "MCP_CAPS", None), instructions=tenant_instructions(INSTRUCTIONS, lock,
    bound=BOUND_INSTRUCTIONS), version=__version__, loopback_only=True)`, the imports as in
    sdk-cashctrl's `mcp.py` (lines 11 and 12), `server = build()` (line 46) → `server =
    build_server(build())`, and the entry point `serve_tenants(server, build, TENANTS,
    check=check_account)` — the read server is held to loopback by core, as ADR-0025
    decides for this source's read server, bound or not.
    `src/xippios/google/mail/mcp_write.py` (sdk-google-mail) — after the serve command's
    entry, `build` (lines 39 to 48) → returning `ToolSet(SOURCE,
    bind_tasks(tool_functions(tasks_write), lock), caps=getattr(tasks_write, "MCP_CAPS",
    None), instructions=tenant_instructions(INSTRUCTIONS, lock, bound=BOUND_INSTRUCTIONS),
    version=__version__, read_only=False)`, the imports as in `mcp.py` (lines 15 and 16),
    `server = build()` (line 51) → `server = build_server(build())`, and the entry point
    `serve_tenants(server, build, TENANTS, check=check_account)` — as
    above.
    `src/xippios/mcp/packages.py` (xippios-mcp) — `<path>.mcp.server` and `<path>.tasks`
    (`mcp_write` and `tasks_write` for `:write`), `tasks.__all__` and `MCP_CAPS`, lines 135
    to 159, and `Package.server`, `functions`, `tools` and `caps`, lines 69 to 72 → the
    `ToolSet` of `<path>.mcp.build()` (`mcp_write.build()`), its tools the `__name__` of
    each of `tool_set.tasks` — the contract carries what the host read by name.
    `src/xippios/mcp/servers.py` (xippios-mcp) — `_package_built`, lines 99 to 113, the
    package's own server and its `is_write_server` check → `build_server(tool_set)` per
    endpoint, its kind `tool_set.read_only`, and `_host_built`, lines 127 to 150,
    `register_tasks(server, slug, [package.functions[name] for name in kept], caps=caps or
    None, read_only=not package.ref.write)` → `register_tasks(server,
    dataclasses.replace(tool_set, tasks=kept, caps=cut))`, which carries `loopback_only`
    too, then `tool_set.apply_options(tool_set.option_defaults(), server)` for a tool set
    with hooks — a server the host builds lacked the package's hooks, version, instructions
    and hold (ADR-0026, amendment 2026-10-30, part (a)).
    `src/xippios/mcp/app.py` (xippios-mcp) — `_check_mounted_once`, line 98 and lines 142
    on, goes — every endpoint's server is built from its tool set, so no server object
    serves two endpoints.
- `nearest(value, codes, *, n=3)`, exported from `xippios.core` beside `closest`, names
  up to `n` known integer codes nearest to `value` by number with their names, nearest
  first and the lower of two equally near, for `UnknownCode`'s `closest`. `codes` is keyed
  by the integer or by its text, and each pair keeps its code as `codes` keys it: the
  strategy that sdk-usda-esr and sdk-usda-gats each carried.
  (ADR-0022, ADR-0023, §5, https://github.com/xippios/sdk-core/issues/107)
  - Hand-apply: `src/xippios/usda/esr/params.py` (sdk-usda-esr) — `_closest` (lines 76
    to 93): its first pass, `sorted(codes, key=lambda code: (abs(code - value), code))[:2]`
    (line 87), → `[code for code, _ in nearest(value, codes, n=2)]`, imported from
    `xippios.core` (line 24), and the local name `nearest` of line 87 renamed, since it
    would shadow the import. Its digit pass stays, ESR's own, so `999` still names
    `1001` and `902`, and `1040` still `104`, and the tests of `tests/test_params.py` pass
    unchanged — core takes the second copy (ADR-0023, decision 4).
    `src/xippios/usda/gats/params.py` (sdk-usda-gats) — `_nearest` (lines 409 to 412) and
    its call (line 449) → `nearest(customs_district_id, codes)`, imported from
    `xippios.core` beside `closest` (line 38): the same three ids, keyed by their text,
    in the same order, so `test_an_unknown_customs_district_names_the_nearest_ids` passes
    unchanged — as above.
- `RenewingBearerAuth`, in `xippios.core.client.auth` and exported with `BearerToken`, is the
  base of an upstream that exchanges a login or a refresh token for a short-lived bearer. The
  source writes `token_request` and `read_token`, and the base keeps the bearer until `margin`
  (60 s) before its expiry, exchanges once more on a 401 (`renew_on`), runs the first exchange
  single-flight and streams a download through it. The testing plugin pins the placeholder on
  every credential that a token request reads through `credential`, and a variable unset or
  empty is still its `ConfigError`.
  (ADR-0025, ADR-0013, §7, §10, https://github.com/xippios/sdk-core/issues/156)
  - Hand-apply: `src/xippios/faostat/_client.py` (sdk-faostat) — `LoginAuth` (lines 173 to
    333) becomes a `RenewingBearerAuth` that keeps what is FAOSTAT's. It sets
    `renew_on = REFUSED`, and its `__init__(*, source, base_url, clock)` keeps `login_url` and
    calls `super().__init__(source=source, clock=clock)`. Its `token_request` is `_login`
    (lines 237 to 250), reading `self.credential(USERNAME_ENV)` and
    `self.credential(PASSWORD_ENV)`, without the `User-Agent` copy, which the base makes. Its
    `read_token` parses `Auth` with `_keep`'s `ValidationError` (lines 280 to 289) and returns
    `BearerToken(result.access_token, result.expires_in)`. Its `token_refused` returns
    `_login_refused(response, source=self.source, hint=...)` where `_credentials_refused`
    holds, else `super().token_refused(response)`, which quotes nothing of the answer. Its
    `credential_help` returns the account text of `_credential` (lines 130 and 131). Deleted
    are `_credential` (lines 120 to 133), `EXPIRY_MARGIN` (lines 96 and 97, and line 412 of
    `__all__`), `reset`, `_current`, `_keep`, `_sign`, `async_auth_flow` and `sync_auth_flow`,
    and the imports `os`, `threading`, `AsyncGenerator`, `Generator`, `SecretStr`,
    `ConfigError`, `UpstreamError` and `error_from_response`, while `BearerToken` and
    `RenewingBearerAuth` are imported from `xippios.core`. The module docstring names core's
    `RENEWAL_MARGIN` for `EXPIRY_MARGIN` (line 14) and core's `token_refused` for
    `error_from_response` (lines 22 and 23), and the class docstring drops "Two requests that
    start together before the first login has answered may each log in" (lines 185 and 186).
    Its importers hold as written: `api/auth_login.py` (`LOGIN_PATH`), and
    `tests/test_api.py`, `tests/test_tasks.py`, `tests/test_refresh_reference.py`
    (`auth.reset()`) and `tests/test_live.py` (`auth.async_auth_flow`) — core's base carries
    the flow, single-flight, and it takes this flow's way of reading the token answer alone on
    the async client only. FAOSTAT refuses a bearer with a 401 or a 403 (ADR-0025, amendment
    2026-11-18, point c).
    `tests/test_client.py` (sdk-faostat) — the import of `EXPIRY_MARGIN` (line 52) goes, and
    `test_the_token_lapses_expires_in_less_the_margin_after_the_login` reads `timed.margin`
    (line 190). The other tests of `LoginAuth` hold as written, the sync flow's refusal
    included, since core's message says "async client only" — the margin is core's.
    `CLAUDE.md` (sdk-faostat) — "and two requests that start together before the first login
    answers may each log in" (lines 214 and 215) goes, "(queue row 252)", the label of the
    row that asked core for this base (lines 16 and 212), names core's `RenewingBearerAuth`, and "core's `error_from_response`" (line 218) is core's
    `token_refused`, which quotes nothing of the answer — the base exchanges once for both.
    `src/xippios/google/mail/_auth.py` (sdk-google-mail) — `RefreshTokenAuth(EnvKeyAuth)`
    (line 154) becomes a `RenewingBearerAuth` that keeps what is Google's. Its signature
    stays, and its `__init__` sets `self.env_var` and calls `super().__init__` with `source`,
    `clock` and `credentials=None if key is None else {env_var: key}`. Its `token_form` reads
    `self.credential` for the client id, the secret and the refresh token that `self.key()`
    read (line 268). Its `token_request` builds the POST to `TOKEN_URL` without the
    `User-Agent` copy. Its `keep` (lines 278 to 339) splits in two: `read_token` keeps the
    granted scopes and `refresh_token_expires_in` under `_state` and returns
    `BearerToken(answer.access_token, answer.expires_in)`, and `token_refused` returns the
    `invalid_grant` `AuthError` and the `invalid_client` `ConfigError`, else
    `super().token_refused(response)`, which quotes nothing of the answer where
    `error_from_response` quoted it. Its `credential_help` returns `_credential`'s text for
    the two client variables and "export it or pass the key explicitly" for the refresh
    token's. Deleted are the comment that names the row asking core for this base (lines 1
    to 3), `_credential` (lines 110
    to 124), `EXPIRY_MARGIN` (lines 76 and 77, and line 59 of `__all__`),
    `requires_response_body` (line 202), `_access_token` and `_lapses_at`, `reset`,
    `_current`, `apply` and `auth_flow`, and the imports `os`, `Generator`, `EnvKeyAuth`,
    `UpstreamError` and `error_from_response`, while `BearerToken`, `RenewingBearerAuth` and
    `XippiosError` are imported from `xippios.core`. The docstrings name the base for
    `EnvKeyAuth.key` and `auth_flow` (lines 8 to 10) and for the plugin's pin (lines 28 and
    29), and they drop "may each refresh" (lines 166 and 167) and the buffering of every
    answer (lines 173 to 175). Its importers hold as written: `_client.py`, `_tenants.py`,
    `_cli.py` and `_consent.py`, `tests/test_consent.py`, and `scripts/record_fixture.py`,
    whose `token_form()` and `refresh_auth(DEMO, key=...)` keep their meaning — core takes the
    flow that reads the token answer alone and runs on the async client only, so no other
    answer, a download's included, is buffered and no sync flow is left. The refresh token is
    read at each refresh, not cached, and a variable counts as unset when it is empty, as
    `EnvKeyAuth` reads one, and goes out as it stands, unstripped.
    `tests/test_tasks.py` (sdk-google-mail) — `granted()` calls `auth.read_token(...)` for
    `auth.keep(...)` (line 202) — `read_token` keeps the scopes.
    `tests/test_auth.py` (sdk-google-mail) — the import of `EXPIRY_MARGIN` (line 28) goes,
    `test_a_token_is_renewed_within_the_margin_of_its_expiry` takes the auth from
    `demo_client(clock)` and reads `auth.margin` (lines 110 and 112), and the docstring's
    `EnvKeyAuth.key` (line 5) is `RenewingBearerAuth.credential` — the margin and the pin are
    core's.
    `tests/conftest.py` (sdk-google-mail) — the comment's "as the refresh token, pinned on
    EnvKeyAuth" (line 22) names every credential of the refresh, pinned on
    `RenewingBearerAuth.credential` — the same.
    `CLAUDE.md` (sdk-google-mail) — `RefreshTokenAuth` (lines 16 and 33) is named a subclass
    of core's `RenewingBearerAuth`, without "queue row 252", the label of the row that asked
    core for the base — core 0.4.0 brings it.
- A multi-tenant source's bound server, its serve command and its write server's check come
  from core again, out of sdk-cashctrl's and sdk-google-mail's copies: `TenantLock`,
  `bind_tasks` and `tenant_instructions` from `xippios.core`, `serve_tenants` from
  `xippios.core.mcp`, and `assert_write_tools` and `keep_reserved_tenants` from
  `xippios.core.testing`. No tool of a server that `bind_tasks(tasks, TenantLock(TENANTS,
  "acme"))` binds takes `org`, the registry's `param`, so a call that names it is refused,
  and `serve_tenants(server, build, TENANTS, check=...)` is an entry point's `--org`, which
  checks the tenant at startup. `await assert_write_tools(...)` checks a
  write server against its write tasks, `confirm: bool = False` last, and
  `keep_reserved_tenants(TENANTS)` in `tests/conftest.py` leaves the tests the reserved
  tenant alone.
  (ADR-0014, ADR-0024, ADR-0025, §7, §8, https://github.com/xippios/sdk-core/issues/166)
  - Hand-apply: `src/xippios/cashctrl/_org_lock.py` (sdk-cashctrl) — deleted — core's
    `TenantLock`, `bind_tasks` and `tenant_instructions` are this copy: `OrgLock("org",
    name)` is `TenantLock(TENANTS, name, noun="organisation")`, whose sentence reads as
    `lock_sentence`'s did, and `instructions(base, lock)` is `tenant_instructions(base,
    lock)`, the same text.
    `src/xippios/cashctrl/_cli.py` (sdk-cashctrl) — deleted, its subdomain check (line 55)
    moved to `_client.py` — core's `serve_tenants` is this copy, `--org` with `ORG_HELP`'s
    text and `TENANTS.require` before the build.
    `src/xippios/cashctrl/_client.py` (sdk-cashctrl) — `check_org(org)`, which calls
    `TENANTS.field(org, "SUBDOMAIN")`, added after `TENANTS` (line 105) and to `__all__`
    (line 49) — `serve_tenants` runs the source's own startup check, so a missing or
    malformed subdomain still stops a bound server at startup, with the same message.
    `src/xippios/cashctrl/mcp.py` (sdk-cashctrl) — the imports of `serve` from `_cli` and of
    `OrgLock`, `bind_tasks` and `instructions` from `_org_lock` (lines 13 and 15) → `from
    xippios.core import TenantLock, bind_tasks, tenant_instructions`, with `serve_tenants`
    beside `build_server` (line 10) and `TENANTS` and `check_org` beside `SOURCE` (line 14),
    then `OrgLock` (line 27) → `TenantLock`, `instructions(INSTRUCTIONS, lock)` (line 33) →
    `tenant_instructions(INSTRUCTIONS, lock)` with no `bound=`, `serve(server, build)` and
    its comment (lines 43 to 46) → `serve_tenants(server, build, TENANTS,
    noun="organisation", check=check_org)`, and the docstring's `_cli`, `_org_lock` (line 6)
    → core's `serve_tenants` — the server, its options and its instructions are what they
    were, `INSTRUCTIONS` and then the lock's sentence when bound.
    `src/xippios/cashctrl/mcp_write.py` (sdk-cashctrl) — as in `mcp.py`: the imports (lines
    11 and 14 to 16), `OrgLock` (line 27), `instructions` (line 34), `serve` (line 45) and
    the docstring's `_cli` (line 5) — as there.
    `tests/conftest.py` (sdk-cashctrl) — `DEMO_PAIR` and `_strip_productive_organisations`
    with its call (lines 16 and 21 to 33) → `keep_reserved_tenants(TENANTS)` from
    `xippios.core.testing`, then `os.environ.pop("CASHCTRL_API_KEY", None)`, and the
    fixtures as they stand — core strips by the registry's scheme, sdk-google-mail's
    behaviour, so it removes `CASHCTRL_ORGS` and every organisation's pair but demo's and
    keeps a variable the scheme names for no organisation, where the copy removed every
    `CASHCTRL_*` variable but the demo pair, and the second line keeps the scaffold's key,
    which nothing reads, out of the tests as before.
    `tests/test_tasks_write.py` (sdk-cashctrl) — the copy of `assert_write_tools`,
    `_confirm_problem`, `_tool_names` and `_serves` with its comment (lines 161 to 254)
    deleted, `assert_write_tools` imported from `xippios.core.testing` (line 48), the
    helper's own tests from `create_thing` to
    `test_assert_write_tools_names_tools_with_the_underscored_source` (lines 281 to 423)
    deleted, and the imports they leave unused deleted too, `APIRouter` (line 42),
    `MCPServer` (line 43), `router_from_tasks` (line 45), `build_server` (line 46) and
    `is_write_server` and `register_tasks` (line 47), with
    `test_the_write_server_serves_write_tasks_only` (line 257) as it stands — core's
    `tests/testing/test_adapters.py` holds the helper's tests.
    `tests/test_org_lock.py` (sdk-cashctrl) — the tests of the lock and the command deleted
    (lines 90, 98, 119, 138, 158, 165, 175, 190, 211, 232, 246, 256, 270, 280, 349, 361 and
    404), with `TOOL`, `REQUEST_LOGGERS`, `EchoServers` and `locked` (lines 33, 35, 42 to 68
    and 83 to 84) and the imports they leave unused, the imports of `serve` and of
    `_org_lock` (lines 27 and 29) → `from xippios.core import TenantLock, bind_tasks`,
    `LOCK` (line 39) → `TenantLock(TENANTS, DEMO, noun="organisation")`, `TENANTS` imported
    from `_client`, `bind(task, LOCK)`
    (lines 107 and 150) → `bind_tasks([task], LOCK)[0]`, the organisation list's test (line
    197) on `mcp.build()` and `mcp.build(LOCK)` for `EchoServers`, and
    `test_a_missing_or_malformed_subdomain_fails_at_startup` (line 330) through `mcp.run()`
    with `sys.argv` set as the entry points' test of an undeclared organisation (line 288)
    sets it — core's `tests/test_tenant_lock.py` and `tests/mcp/test_cli.py` hold the tests
    of the lock and the command, and what stays tests the package's own wiring, its tasks
    bound, `--org` with `check_org` on both entry points, its instructions and its write
    server on loopback.
    `CLAUDE.md` (sdk-cashctrl) — Organisations' `_org_lock.py` (lines 31 to 36) and the
    `--org` bullet's `_cli.py`, `_org_lock.py` and `bind_tasks` (lines 55 to 58) → core's
    `TenantLock`, `bind_tasks` and `serve_tenants`, the Demo only paragraph's strip (line
    83) → core's `keep_reserved_tenants`, which removes `CASHCTRL_ORGS` and every
    organisation's pair but demo's, with the scaffold's `CASHCTRL_API_KEY` beside it, the
    Layout's `_org_lock.py` and `_cli.py` lines (136 to 137) dropped, and
    `assert_write_tools` (lines 171 and 211) → core's — the kit is core's again.
    `src/xippios/google/mail/_account_lock.py` (sdk-google-mail) — deleted — core's
    `TenantLock`, `bind_tasks` and `tenant_instructions` are this copy:
    `AccountLock("account", name)` is `TenantLock(TENANTS, name)`, its noun the
    parameter's, and `instructions(base, lock, bound=...)` is `tenant_instructions(base,
    lock, bound=...)`, the form core takes where the two copies differ.
    `src/xippios/google/mail/_cli.py` (sdk-google-mail) — deleted, its refresh token check
    (lines 96 to 102) moved to `_client.py`, and `REMOTE_REFUSAL` goes with it, so the read
    server's refusal of `--http` on a remote `--host` is core's `main`'s,
    `xippios-google-mail is a read server held to loopback and carries no authentication`,
    followed by the loopback hosts and `--allow-remote`, and comes after the account check,
    where the copy refused the host first with its own text — core's `serve_tenants` is this
    copy, `--account` with `ACCOUNT_HELP`'s text and `TENANTS.require` before the build, and
    `main` judges loopback on the server `apply_options` returns.
    `src/xippios/google/mail/_client.py` (sdk-google-mail) — `check_account(account)`, which
    raises `_cli.py`'s `ConfigError` (lines 96 to 102) when `TENANTS.var(account,
    "REFRESH_TOKEN")` is unset or blank, with `CONSENT_COMMAND` imported from `_auth` (line
    48), added after `TENANTS` and to `__all__` (line 58) — `serve_tenants` runs the
    source's own startup check, so an unset refresh token still stops a bound server at
    startup, its message naming the variable and the consent command and no source.
    `src/xippios/google/mail/mcp.py` (sdk-google-mail) — the imports of `AccountLock`,
    `bind_tasks` and `instructions` from `_account_lock` and of `serve` from `_cli` (lines
    15 to 16) → `from xippios.core import TenantLock, bind_tasks, tenant_instructions`, with
    `serve_tenants` beside `build_server` (line 12) and `TENANTS` and `check_account` beside
    `SOURCE` (line 17), then `AccountLock` (line 35) → `TenantLock`,
    `instructions(INSTRUCTIONS, lock, bound=BOUND_INSTRUCTIONS)` (line 41) →
    `tenant_instructions(INSTRUCTIONS, lock, bound=BOUND_INSTRUCTIONS)`, `serve(server,
    build)` and its comment (lines 51 to 54) → `serve_tenants(server, build, TENANTS,
    check=check_account)`, and the docstring's `_cli`, `_account_lock`
    (line 6) → core's `serve_tenants` — the server, its options and its instructions are
    what they were.
    `src/xippios/google/mail/mcp_write.py` (sdk-google-mail) — as in `mcp.py`: the imports
    (lines 16 and 19 to 21), `AccountLock` (line 39), `instructions` (line 45), `serve` and
    its comment (lines 56 to 58) and the docstring's `_cli`, `_account_lock` and the read
    server's own loopback check (lines 9 to 11) — as there.
    `tests/conftest.py` (sdk-google-mail) — `DEMO_TOKEN`, `_ACCOUNT_TOKEN` and
    `_strip_productive_accounts` with its call (lines 26 to 43), `import re` (line 6) and
    the comment's first two lines (lines 1 to 2) → `keep_reserved_tenants(TENANTS)` from
    `xippios.core.testing`, with the fixtures and the write audit as they stand — core's
    strip is this copy's, so it removes `GOOGLE_ACCOUNTS` and every account's refresh token
    but demo's and keeps the client pair.
    `tests/test_tasks_write.py` (sdk-google-mail) — the copy of `assert_write_tools`,
    `_confirm_problem`, `_tool_names` and `_serves` with its comment (lines 165 to 261)
    deleted, `assert_write_tools` imported from `xippios.core.testing` (line 43), the
    helper's own tests from `create_thing` to
    `test_assert_write_tools_names_tools_with_the_underscored_source` (lines 307 to 447)
    deleted, `_tool_names(read_server)` in
    `test_the_read_server_is_no_write_server_and_keeps_its_tools` (line 286) → `{tool.name
    for tool in await read_server.list_tools()}`, and the imports left unused deleted,
    `APIRouter` (line 37), `MCPServer` (line 38), `router_from_tasks` (line 40),
    `build_server` (line 41) and `register_tasks` (line 42), with
    `test_the_write_server_serves_the_write_tasks_only` (line 264) as it stands — core's
    `tests/testing/test_adapters.py` holds the helper's tests.
    `tests/test_account_lock.py` (sdk-google-mail) — the tests of the lock and the command
    deleted (lines 98, 108, 129, 148, 168, 175, 185, 195, 216, 236, 252, 262, 295, 305, 350,
    362, 369 and 490), with `TOOL`, `REQUEST_LOGGERS`, `EchoServers` and `locked` (lines 41,
    43, 50 to 76 and 91 to 92) and the imports they leave unused,
    `test_the_loopback_rule_comes_before_the_account` (line 436) deleted too, since core's
    `main` judges loopback on the server `apply_options` returns, after the account, the
    imports of `_account_lock` and `_cli` (lines 29 to 36) → `from xippios.core import
    TenantLock, bind_tasks`, `REMOTE_REFUSAL not in err` (line 465) dropped, `LOCK` (line
    47) → `TenantLock(TENANTS, DEMO)`, `TENANTS` imported from `_client`, `bind(task, LOCK)`
    (lines 117 and 160) →
    `bind_tasks([task], LOCK)[0]`, `test_the_account_list_shows_the_bound_account_only`
    (line 202) on `mcp.build()` and `mcp.build(LOCK)` for `EchoServers`, and
    `test_a_listed_account_without_its_refresh_token_fails_at_startup` (line 276) through
    `mcp.run()` with `sys.argv` set as the entry points' test of an undeclared account (line
    313) sets it — core's `tests/test_tenant_lock.py` and `tests/mcp/test_cli.py` hold the
    tests of the lock and the command, and what stays tests the package's own wiring, as in
    sdk-cashctrl.
    `CLAUDE.md` (sdk-google-mail) — the Layout's `_account_lock.py` and `_cli.py` lines (35
    to 39) dropped, `conftest.py`'s strip (line 87) → core's `keep_reserved_tenants`,
    `test_tasks_write.py`'s `assert_write_tools, copied from sdk-cashctrl` (lines 111 to
    112) → core's, and `(_account_lock, through _cli.serve)` (line 346) → core's
    `TenantLock` through `serve_tenants` — the kit is core's again.
- `decode_csv` reads an open text stream beside a path and a response, such as a gzip or
  ZIP member that the source opens with the stdlib: row by row, a leading byte order mark
  stripped, and left open for the caller that opened it. Its errors name the stream's file
  name without the directories, `stream` for one without a name, and a binary stream is
  refused with `TypeError`, naming `io.TextIOWrapper`.
  (ADR-0019, ADR-0023, §6, https://github.com/xippios/sdk-core/issues/89)
  - Hand-apply: `src/xippios/eurostat/parse/sdmx_csv.py` (sdk-eurostat) — `_gzip_records`
    (lines 102 to 105) yields from `decode_csv(text, source=SOURCE)` where it built its own
    `csv.DictReader(text)`, inside the same `_reading` and `_text(path, packed=True)`,
    which stay for `_header` and the gzip errors. The module docstring's sentence that
    the gzip file is read with the stdlib's `csv.DictReader` "since `decode_csv` takes a
    path or a response, not an open stream" (lines 23 to 30) says that both files' rows
    are read through `decode_csv`, a gzip file's as a stream — core reads the stream, and
    `tests/test_parse.py`'s `test_parse_sdmx_csv_refuses_text_that_is_not_utf8` (line
    300) and `test_parse_sdmx_csv_refuses_csv_the_csv_module_cannot_read` (line 317) pass
    unchanged, since core names a `gzip.open` stream by its file's name.
    `src/xippios/faostat/parse/bulk_csv.py` (sdk-faostat) — `parse_bulk_csv` (lines 124
    to 150) reads the table's rows through `decode_csv(io.TextIOWrapper(raw,
    encoding="utf-8-sig", newline=""), source=SOURCE)`, and its header for the check of a
    column named twice apart, from a first `archive.open(member)`, as sdk-eurostat's
    `_header` reads its own, since `decode_csv` gives rows as mappings, in which a column
    named twice is one key. `_reading` keeps its ZIP branch, and the module docstring's
    "`decode_csv` takes a path or a response, not an open stream" (lines 26 to 34) goes —
    core reads the stream. The errors of the rows' reading then name the member alone,
    not `<member> in <zip>`: `tests/test_parse.py`'s
    `test_parse_bulk_csv_refuses_text_that_is_not_utf8` (line 278) expects
    `f"faostat: {table_name(RL)} is not UTF-8 text: invalid start byte"`, and
    `test_parse_bulk_csv_refuses_csv_the_csv_module_cannot_read` (line 290)
    `f"faostat: {table_name(RL)} is not CSV the csv module reads: ..."`.
- `AsyncClient.post_json` and `delete_json` send a write through `request`, with
  `classify`, the hooks and the retry rule for a write, and decode its JSON answer as
  `get_json` decodes a read's, `None` for an answer with no body, a 204 say. A write
  wrapper no longer calls `request` and decodes the answer itself. `get_json` still
  refuses an empty body.
  (ADR-0015, ADR-0023, §6, https://github.com/xippios/sdk-core/issues/178)
  - Hand-apply: `src/xippios/google/mail/api/drafts_create.py` (sdk-google-mail) —
    `client.request("POST", "drafts", json=...)` and `decode_json(response, ...)` (lines 48
    and 49) → `await client.post_json("drafts", json=...)`, parsed as before, and the import
    of `decode_json` (line 20) goes — core's write call replaces the request and the decode,
    its `ValidationError` naming the path the wrapper passes.
    `src/xippios/google/mail/api/messages_send.py` (sdk-google-mail) — lines 46 and 47 →
    `client.post_json("messages/send", json=body)`, and the import of `decode_json` (line
    19) goes — the same.
    `src/xippios/google/mail/api/messages_modify.py` (sdk-google-mail) — lines 51 and 52 →
    `client.post_json(f"messages/{quote(id, safe='')}/modify", json=body)`, and the import
    of `decode_json` (line 16) goes — the same.
    `src/xippios/google/mail/api/messages_trash.py` (sdk-google-mail) — lines 35 and 36 →
    `client.post_json(f"messages/{quote(id, safe='')}/trash")`, and the import of
    `decode_json` (line 13) goes — the same.
    `src/xippios/google/mail/api/drafts_delete.py` (sdk-google-mail) —
    `client.request("DELETE", ...)` (line 32) → `client.delete_json(...)`, and the
    docstring's "a success's body, empty, is not read" (line 24) → `delete_json` returns
    `None` for it — core reads the 204 that `delete_draft/ok.json` records as `None`.
    `src/xippios/cashctrl/api/_form.py` (sdk-cashctrl) — `post_form`'s `request` and its
    own decode (lines 242 to 252) → `return await client_for(org).post_json(path,
    data=fields, headers={"Content-Type": FORM_CONTENT_TYPE})`, and `BODY_LIMIT` and
    `ValidationError` leave the import (line 39) — the same, its `ValidationError` now
    carrying the decoder's reason after "is not JSON".
    `src/xippios/faostat/api/auth_login.py` (sdk-faostat) — `client.request("POST",
    LOGIN_PATH, data=..., auth=None)` and `decode_json(response, source=SOURCE,
    path=LOGIN_PATH)` (lines 47 to 50) → `client.post_json(LOGIN_PATH, data=...,
    auth=None)`, and the import of `decode_json` (line 21) goes — the same.
- `record` and `record_sync` read at most `max_read_bytes` of a response body, 32 MiB by
  default (`xippios.core.testing.record.MAX_READ_BYTES`): past it the reading stops and the
  recording raises, naming the method, the path and the bound, and writes nothing.
  `None` reads the body whole. (ADR-0019, §10, https://github.com/xippios/sdk-core/issues/62)
- `xippios.core.errors.request_description(response)`, exported from `xippios.core`,
  gives the method and path that core's error messages name, `GET /v1/series`, so a
  source's `classify` words the errors it maps with it instead of a copy of its own.
  (ADR-0005, §5, https://github.com/xippios/sdk-core/issues/62)
  - Hand-apply: `src/xippios/eurostat/_client.py` (sdk-eurostat) — `_where` (lines 102 to
    104) and its five uses → `request_description` — core's description.
    `src/xippios/x/_client.py` (sdk-x) — `_where` (lines 96 to 98) and its use at line
    146 → `request_description` — core's description.
    `src/xippios/google/mail/_client.py` (sdk-google-mail) — the inline `where` of line
    247 → `request_description(response)` — core's description.
    `src/xippios/google/mail/_auth.py` (sdk-google-mail) — the inline `where` of line 297
    → `request_description(response)` — core's description.
    `src/xippios/faostat/_client.py` (sdk-faostat) — the inline
    `{request.method} {request.url.path}` of lines 166, 376 and 383 →
    `request_description(response)` — core's description.
    `src/xippios/usda/esmis/_client.py` (sdk-usda-esmis) — the inline
    `{request.method} {path}` of line 124 → `request_description(response)`, line 115
    keeping its raw path, which shows the encoded slash — core's description.
- `Scrub` takes `response_secrets`, a function of the response that returns values that
  must never be written, such as the tokens of a login or a refresh answer, which the
  credential rule does not name (`AccessToken` is one word). Each value is scrubbed and
  verified as the named ones are, so such an exchange records through `record_sync`.
  (ADR-0024, §10, https://github.com/xippios/sdk-core/issues/164)
  - Hand-apply: `scripts/record_fixture.py` (sdk-google-mail) —
    `Scrub(secrets=[*secret_values(), *answer_tokens(response)])` at lines 1058 to 1061
    and 1089 to 1091 → `Scrub(secrets=secret_values(), response_secrets=answer_tokens)`,
    `rewrite` keeping its list for the encoded forms — core reads and verifies the
    answer's tokens.
- `sent_bodies(route)` gives the bodies a route received, oldest first, a JSON body
  decoded and a form as a mapping of its fields, credentials `REDACTED` by the rule of
  `sent_urls`, `None` for a request without one, so a test asserts a write's body
  without keeping a request from `route.calls` in its frame.
  (ADR-0013, §10, https://github.com/xippios/sdk-core/issues/183)
  - Hand-apply: `tests/test_tasks_write.py` (sdk-cashctrl) — `sent_body` (lines 100 to
    102), a list of pairs read from `route.calls` → `sent_bodies(route)[-1]`, compared
    with `dict(recorded_body(...))` or a `dict` of the preview's payload, the fields'
    order then unchecked — no request in the test's frame.
    `tests/test_tasks_write.py` (sdk-google-mail) — `sent_body` (lines 98 to 100) →
    `sent_bodies(route)[-1]`, and line 854's empty body → `sent_bodies(route)[-1] is
    None` — no request in the test's frame.
    `tests/test_record_fixture.py` (sdk-google-mail) — the JSON read from `sent.calls` at
    line 712 → `sent_bodies(sent)[-1]["raw"]` — no request in the test's frame.
    `tests/test_consent.py` (sdk-google-mail) — the form read from `token.calls` at line
    160 → `sent_bodies(token)[-1]` — no request in the test's frame.
- `Tenants` and `list_task` are back in core, exported from `xippios.core` out of the module
  `xippios.core.tenants`: a multi-tenant source's tenants declared in the environment, one
  client each, which closes the client that a changed variable replaces, and the tool that
  names them. `Tenants(source, var_prefix=..., param=...)` takes the variables' prefix
  apart from the source slug, so its errors name the source, and `list_task(...,
  source=...)` names the `meta.source` of a registry that several sources share, the
  registry's slug by default.
  (ADR-0014, ADR-0024, ADR-0025, https://github.com/xippios/sdk-core/issues/166)
  - Hand-apply: `src/xippios/cashctrl/_tenants.py` (sdk-cashctrl) — deleted — core's module
    is this copy, the close of a replaced client included, and its default prefix is the
    slug's, `CASHCTRL`.
    `src/xippios/cashctrl/_client.py` (sdk-cashctrl) — `from xippios.cashctrl._tenants
    import Tenants` (line 45) → `from xippios.core import Tenants`, and the docstring's
    sentence on `_tenants.py` (lines 9 to 11) names core's `Tenants`, the declaration
    (line 97) as it stands but for `param="org"`, which core's `Tenants` requires — core's
    registry reads the same variables.
    `src/xippios/cashctrl/tasks.py` (sdk-cashctrl) — `from xippios.cashctrl._tenants import
    list_task` (line 79) → `from xippios.core import list_task`, and the docstring's
    `_tenants.list_task` (line 9) → core's `list_task`, the call (line 2273) as it stands
    — as above.
    `src/xippios/cashctrl/_org_lock.py` (sdk-cashctrl) — the import of `_LISTS_TENANTS`
    from `_tenants` (line 36) → `_LISTS_TENANTS = "__xippios_lists_tenants__"` in the
    module — core's `list_task` sets that mark, so the bound server still lists the bound
    organisation alone until core's lock wrapper replaces the file.
    `tests/test_tenants.py` (sdk-cashctrl) — deleted, with its import of the copy (line 30)
    — core's `tests/test_tenants.py` holds its tests, the one that a replaced client is
    closed among them.
    `tests/test_registry.py` (sdk-cashctrl) — the docstring's lines 3 to 6, which name
    `_tenants.py` and `tests/test_tenants.py` → core's `Tenants`, tested in core — as above.
    `tests/test_tasks.py` (sdk-cashctrl) — the docstring of `TENANT_LIST` (line 51) → core's
    `list_task` — as above.
    `CLAUDE.md` (sdk-cashctrl) — Organisations, `_tenants.py` and `_tenants.list_task` (lines
    28, 31 to 34 and 52) → core's `Tenants` and `list_task`, and the Layout's `_tenants.py`
    and `test_tenants.py` lines (135, 173) dropped — the registry is core's again.
    `src/xippios/google/mail/_tenants.py` (sdk-google-mail) — deleted — core's module is
    this copy, `list_task`'s `source=` included, where the two copies differ.
    `src/xippios/google/mail/_client.py` (sdk-google-mail) — `from
    xippios.google.mail._tenants import Tenants` (line 55) → `from xippios.core import
    Tenants`, the declaration's first argument, `"google"` (line 105) → `SOURCE,
    var_prefix="GOOGLE"` with `param="account"`, which core's `Tenants` requires, and the
    docstring's lines 10 to 11 and 22 to 23 → core's
    `Tenants`, whose errors name `google-mail` — the variables keep the shared prefix, and
    an unknown account's `InvalidRequestError` and the registry's `ConfigError` name the
    source, `google` before, in an HTTP problem's `source` too (ADR-0025, amendment
    2026-11-18, (b), https://github.com/xippios/sdk-core/issues/279).
    `src/xippios/google/mail/tasks.py` (sdk-google-mail) — `from
    xippios.google.mail._tenants import list_task` (line 34) → `from xippios.core import
    list_task`, `source=SOURCE` dropped from the call (line 112), and the docstring's
    `_tenants.list_task` (line 8) → core's `list_task` — the registry names the source now.
    `src/xippios/google/mail/_account_lock.py` (sdk-google-mail) — the import of
    `_LISTS_TENANTS` from `_tenants` (line 41) → `_LISTS_TENANTS =
    "__xippios_lists_tenants__"` in the module — as in sdk-cashctrl's `_org_lock.py`.
    `src/xippios/google/mail/_cli.py` (sdk-google-mail) — the import of `_is_set` from
    `_tenants` (line 42) → `os.environ.get(variable, "").strip()` in its one use (line 97)
    — core keeps `_is_set` private, until core's serve command replaces the file.
    `tests/test_tasks.py` (sdk-google-mail) — the docstring of `TENANT_LIST` (line 49) →
    core's `list_task`, and `test_list_accounts_lists_the_declared_names_only` (line 95)
    asserts `TENANTS.source == SOURCE` and `TENANTS.var("work", "REFRESH_TOKEN") ==
    "GOOGLE_WORK_REFRESH_TOKEN"` — the registry names the source, its variables the prefix.
    `CLAUDE.md` (sdk-google-mail) — the Layout's `_tenants.py` line (34) dropped — the
    registry is core's.
- `Gateway(source, data_path=...)` maps FAS's empty `text/plain` 404 on the source's data
  paths to `xippios.core.data_gov.NoDataForYear`, a `NotFoundError` with the request's
  `path` whose text says that the year it names holds no data. It replaces the
  `NoDataForYear` and the `classify` branch that sdk-usda-psd and sdk-usda-esr each carried.
  (ADR-0009, ADR-0023, §7, https://github.com/xippios/sdk-core/issues/106)
  - Hand-apply: `src/xippios/usda/psd/_client.py` (sdk-usda-psd) — `Gateway(SOURCE,
    data_path=DATA_PATH)`, the empty-404 branch of `classify` keeps its plain
    `NotFoundError` and loses the `NoDataForYear` return (lines 89 to 94), and the
    docstrings name `xippios.core.data_gov.NoDataForYear` (lines 15 and 76) — core maps it.
    `src/xippios/usda/psd/errors.py` (sdk-usda-psd) — deleted, `NoDataForYear` being all
    it holds — core's class replaces it.
    `src/xippios/usda/psd/tasks.py` (sdk-usda-psd) — `from xippios.core.data_gov import
    NoDataForYear` (line 55), `_absent` passes `source=exc.source` (line 152), and the
    docstring names core's class (line 391) — core's class takes its source as a keyword.
    `tests/test_client.py` (sdk-usda-psd) — the import of line 39 from
    `xippios.core.data_gov` — the module it named goes.
    `tests/test_tasks.py` (sdk-usda-psd) — the import of line 18, the same — the same.
    `tests/test_slices.py` (sdk-usda-psd) — the import of line 40, the same — the same.
    `CLAUDE.md` (sdk-usda-psd) — the Layout drops `errors.py` (line 41) and the fixtures'
    facts name core's `NoDataForYear` (line 206) — the same.
    `src/xippios/usda/esr/_client.py` (sdk-usda-esr) — `Gateway(SOURCE,
    data_path=DATA_PATH)`, the empty-404 branch of `classify` keeps its plain
    `NotFoundError` and loses the `NoDataForYear` return (lines 100 to 105), and the
    docstrings name core's class (lines 15 and 79) — core maps it.
    `src/xippios/usda/esr/errors.py` (sdk-usda-esr) — deleted, `NoDataForYear` being all
    it holds — core's class replaces it.
    `src/xippios/usda/esr/tasks.py` (sdk-usda-esr) — `from xippios.core.data_gov import
    NoDataForYear` (line 97) and `_absent` passes `source=exc.source` (line 237) — core's
    class takes its source as a keyword.
    `src/xippios/usda/esr/api/get_country_data.py` (sdk-usda-esr) — the docstring names
    core's class (line 15) — the module it named goes.
    `src/xippios/usda/esr/api/get_all_countries_data.py` (sdk-usda-esr) — the docstring
    names core's class (line 18) — the same.
    `src/xippios/usda/esr/params.py` (sdk-usda-esr) — the docstring names core's class
    (line 50) — the same.
    `tests/test_client.py` (sdk-usda-esr) — the import of line 48 from
    `xippios.core.data_gov` — the same.
    `tests/test_tasks.py` (sdk-usda-esr) — the import of line 26, the same — the same.
    `tests/test_slices.py` (sdk-usda-esr) — the import of line 44, the same — the same.
    `CLAUDE.md` (sdk-usda-esr) — the fixtures' facts name core's `NoDataForYear` (line
    81) and the Layout drops `errors.py` (line 126) — the same.
- `register_data_name(name)` of `xippios.core.redaction` declares a parameter whose name
  holds the whole word `token` data, a paging cursor such as X's `next_token`, so that
  `meta.request`, a recorded fixture and replay keep its value. Every other name with a
  whole-word `token` stays a credential, and `token`, `access_token`, `refresh_token`,
  `id_token` and a name with another credential word are refused with `ValueError`.
  (ADR-0019, §4, §10, https://github.com/xippios/sdk-core/issues/184)
  - Hand-apply: `src/xippios/x/_client.py` (sdk-x) — `register_data_name("next_token")`
    and `register_data_name("pagination_token")` at import — X's cursors are data.
    `src/xippios/x/tasks.py` (sdk-x) — the module docstring (lines 28 and 29) and the
    `Args:` of the five paged tasks (lines 273, 327, 386, 432 and 475) say that
    `meta.request` keeps the token as sent, no longer `REDACTED` — the same.
    `tests/test_tasks.py` (sdk-x) — the token as sent, for `REDACTED`, in the docstring
    of line 203 and the asserts of lines 218, 223, 266 and 323, and the comparisons of
    lines 265 and 322 with the `next_token=REDACTED` that the page-2 fixtures recorded
    leave `next_token` out until a PR records them again — the same.
    `tests/test_api.py` (sdk-x) — the token as sent, for `REDACTED`, at lines 283, 357, 384
    and 528, and the comparisons of lines 282 and 356 with the page-2 fixtures leave
    `next_token` out — the same.
    `tests/test_probe_accounts.py` (sdk-x) — the cursors as sent, for `REDACTED`, at line
    232 — the same.
    `CLAUDE.md` (sdk-x) — the fixtures' paragraph (lines 335 to 340) and the task layer's
    `meta` (line 383) say that the cursors are data, and that the two page-2 fixtures
    keep `next_token=REDACTED` until recorded again — the same.
- `FixtureResponse.sample` marks a download's replay fixture whose body is the sample its
  parser tests read, with the whole file's `original_bytes` and `sha256`, so the download
  replays that file and `truncated` keeps meaning the recorder's cut. `FixtureResponse`,
  `write_fixture` and `load_fixture` refuse a fixture with both marks, with either and without
  those two fields, or with them on a whole body. (ADR-0020, §10,
  https://github.com/xippios/sdk-core/issues/125)
  - Hand-apply: `scripts/cut_sample.py` (sdk-usda-wasde) — the replay fixture's `truncated` →
    `sample`, and the download fixtures written again — a sample is no first part of
    upstream's answer.
- `xippios.core.testing` exports `write_fixture(fixture, path)`, which writes a `Fixture` laid
  out as `record` writes it, and `fixture_text(fixture)`, which gives that text, so a recorder
  step that rewrites a fixture writes it as core does. `write_fixture` took a response before
  and was no export: `write_fixture(fixture_from_response(response), path)` does what it did.
  (ADR-0024, §10, https://github.com/xippios/sdk-core/issues/125)
  - Hand-apply: `scripts/record_fixture.py` (sdk-cashctrl, sdk-google-mail, sdk-x) — `to_json`
    and `_CUT_MARKS` → `fixture_text`, the file's write → `write_fixture` — core's writer.
    `scripts/cut_sample.py` (sdk-usda-wasde) — the JSON dump and its write →
    `write_fixture` — core's writer.
- `record`, `record_sync` and `fixture_from_response` take `array_key=`, with which
  `max_bytes=` cuts the array of a top-level key of a JSON object, `{"data": [...]}`, the rest
  of the object kept as upstream wrote it, and `keep="last"`, which keeps an array's last whole
  elements, for a list ordered oldest first. A JSON object without `array_key` is still
  refused. (ADR-0019, §10, https://github.com/xippios/sdk-core/issues/127)
- `Answer` is generic over its payload: `get_answer(path, parse=T, endpoint=...)` parses
  the payload into `T` and returns an `Answer[T]`, and a wrapper returns
  `Answer(value, answer.retrieved_at)` for a value it derives from the payload. It
  replaces the pairs of a value and its `retrieved_at` that sources kept of their own.
  (ADR-0015, ADR-0023, §6, https://github.com/xippios/sdk-core/issues/123)
  - Hand-apply: `src/xippios/comtrade/api/reference.py` (sdk-comtrade) — `ReferenceFile[T]`
    goes, `reference_rows` returns `Answer[list[dict[str, Any]]]` from
    `get_answer(..., parse=_ReferenceFile, endpoint=...)`, and `reference` returns
    `Answer[list[M]]`, reading `.payload` and `.retrieved_at` where it unpacked
    `rows, retrieved_at = await reference_rows(name)` — core's typed answer replaces the
    pair (ADR-0023, decision 4).
    `src/xippios/comtrade/api/__init__.py` (sdk-comtrade) — the import and `__all__` drop
    `ReferenceFile` — the class goes.
    `src/xippios/comtrade/tasks.py` (sdk-comtrade) — `list_commodities_async` reads
    `fetched.payload` for `fetched.rows` — `Answer` names the rows `payload`.
    `scripts/refresh_reference.py` (sdk-comtrade) — `_rows` reads `answer.payload` for
    `answer.rows`, and `_table` reads `.payload` and `.retrieved_at` where it unpacked
    `rows, fetched = sync(api.reference_rows)(file)` — `Answer` is not a tuple and names
    the rows `payload`.
    `tests/test_tasks.py` (sdk-comtrade) — `.payload` for `.rows` — `Answer` names the
    rows `payload`.
    `tests/test_live.py` (sdk-comtrade) — `.payload` for `.rows`, four times — `Answer`
    names the rows `payload`.
    `src/xippios/usda/nass/api/get_param_values.py` (sdk-usda-nass) — `ParamValues` goes,
    and `get_param_values` returns `Answer[list[str]]` — core's typed answer replaces the
    pair (ADR-0023, decision 4).
    `src/xippios/usda/nass/api/__init__.py` (sdk-usda-nass) — the import and `__all__`
    drop `ParamValues` — the class goes.
    `src/xippios/usda/nass/tasks.py` (sdk-usda-nass) — `.payload` and `.retrieved_at`
    where it unpacked `values, retrieved_at = await api.get_param_values(param)` —
    `Answer` is not a tuple.
    `scripts/refresh_reference.py` (sdk-usda-nass) — `.payload` and `.retrieved_at` where
    it unpacked `values, retrieved_at = fetch(param)` — `Answer` is not a tuple.
    `tests/test_tasks.py` (sdk-usda-nass) — `.payload` and `.retrieved_at` where it
    unpacked `values, retrieved_at = await api.get_param_values("sector_desc")` —
    `Answer` is not a tuple.
- `build_server(..., loopback_only=True)` holds a read server to loopback as a write
  server is held: `main` serves it over `--http` on a loopback `--host` only unless
  `--allow-remote` is passed. `is_loopback_only(server)` answers for both kinds and
  `LOOPBACK_HOSTS` lists the hosts, both exported from `xippios.core.mcp`, and
  `register_tasks` takes `loopback_only` too. The usage line and the prefix of `main`'s
  errors name the entry point that runs instead of `server.name`, and the refusal and the
  help of `--allow-remote` name the server's kind.
  (ADR-0025, ADR-0026, §8, https://github.com/xippios/sdk-core/issues/167)
  - Hand-apply: `src/xippios/google/mail/mcp.py` (sdk-google-mail) — `build_server(...,
    loopback_only=True)` for the read server — core holds it to loopback now.
    `src/xippios/google/mail/_cli.py` (sdk-google-mail) — the loopback check in
    `apply_options` and the copy of `_LOOPBACK_HOSTS` deleted — core's `main` refuses the
    host itself.
    `tests/test_account_lock.py` (sdk-google-mail) — the `xippios-google-mail: error:`
    assertions name the entry point, with `sys.argv` set as the `entry_point` fixture of
    core's `tests/mcp/test_cli.py` sets it, and the remote refusal of the read server
    asserts core's message — `main`'s errors name the entry point that runs, `pytest` in
    a test run, and the source's own check is gone.
    `tests/test_org_lock.py` (sdk-cashctrl) — the `xippios-cashctrl: error:` assertions
    name the entry point, with `sys.argv` set as in sdk-google-mail — as there.
    `src/xippios/mcp/app.py` (xippios-mcp) — the copy of `_LOOPBACK_HOSTS` →
    `LOOPBACK_HOSTS`, and `is_write_server` → `is_loopback_only` in the loopback check — an
    endpoint with `auth: none` holds a loopback-only read server as it holds a write server.
    `tests/test_app.py` (xippios-mcp) — `test_the_loopback_hosts_are_cores`, which reads
    `core_cli._LOOPBACK_HOSTS`, deleted with the copy, and the loopback cases parametrized
    on `LOOPBACK_HOSTS` — core exports the list.
- `xippios.core.mcp` exports `register_tasks`, `is_write_server` and
  `quiet_request_logging`, and `tool_functions(tasks)`, the functions of `tasks.__all__`
  that become tools, with `BULK_TASKS` read from the module it is given. `tool_functions`
  refuses an entry of `__all__` whose function carries another `__name__`, since a tool's
  name, an `MCP_CAPS` key and a `BULK_TASKS` entry read that name. A source's `mcp.py`
  passes `tool_functions(tasks)` to `build_server`, and a host imports nothing from
  `xippios.core.mcp.server` or `xippios.core._tasks`.
  (ADR-0023, ADR-0026, §8, https://github.com/xippios/sdk-core/issues/170)
  - Hand-apply: `src/xippios/mcp/packages.py` (xippios-mcp) — `is_bulk_task` from
    `xippios.core._tasks` → the names of `tool_functions(tasks)` — the private helper
    leaves the host's imports.
    `src/xippios/mcp/servers.py`, `src/xippios/mcp/app.py` and `src/xippios/mcp/cli.py`
    (xippios-mcp) — the imports from `xippios.core.mcp.server` → `xippios.core.mcp` — core
    exports what the host imports.
    `src/xippios/google/mail/_cli.py` (sdk-google-mail) — `is_write_server` from
    `xippios.core.mcp.server` → `xippios.core.mcp` — as above.

### Changed

- Conventions §12 has a source's adoption of a core minor take a minor, since it moves the
  core bound, and a release's section say internal labels in plain words, and §15, the
  definition of done and the review checklist say what binds the host xippios-mcp, its
  adoption PR without `copier update` included. §7 keeps every credential variable unread by
  whoever works in a repository, a `_TOKEN` among them, §10 has a live run take
  `--tb=short --assert=plain`, and the header has a convention that seems wrong followed
  and said in the pull request. The two review documents say what a pull request's count of
  live calls covers and why, and the checklist raises the conventions version once per core
  release.
  (ADR-0005, ADR-0009, ADR-0018, ADR-0026, §7, §10, §12, §15,
  https://github.com/xippios/sdk-core/issues/185,
  https://github.com/xippios/sdk-core/issues/172,
  https://github.com/xippios/sdk-core/issues/211,
  https://github.com/xippios/sdk-core/issues/219,
  https://github.com/xippios/sdk-core/issues/208,
  https://github.com/xippios/sdk-core/issues/270)
- The secret scan of `.pre-commit-config.yaml` skips the line on which the fixture recorder
  writes a cut or sampled body's sha256, so a fixture that holds one needs no audited entry
  in `.secrets.baseline`. Every other line is still scanned, a body stored base64 included,
  which keeps its audited entry. Its comment says that `.copier-answers.yml` can name a
  key's variable, which a keyless source's does not.
  (ADR-0019, https://github.com/xippios/sdk-template/issues/42,
  https://github.com/xippios/sdk-core/issues/210)
- Conventions §8 gives a tool whose result is one upstream document or table that an agent
  reads whole, a report, a statement, a table's page or a matrix, a cap of its own with the
  rows and bytes it needs and a note that says how to read a part of it, as a reference
  tool has. (ADR-0016, §8, https://github.com/xippios/sdk-core/issues/91)
- Conventions §5 names the third point at which `InvalidRequestError` is raised, from a
  successful answer the task cannot serve as asked, and what a refusal of a code names in
  its place, the closest codes or its parent and the codes listed under its name. A
  refusal that lists the codes an upstream answer holds lists at most 20 of each list, then
  how many more, and §5 says where the packaged-list check applies: a code whose answer was
  never recorded, a list upstream refuses itself, a filter key with an operator, another
  coding system, a code upstream's live answer lacks, and the case upstream compares.
  (ADR-0007, ADR-0022, §5, https://github.com/xippios/sdk-core/issues/69,
  https://github.com/xippios/sdk-core/issues/110)
- Conventions §10 names the five kinds of body a test may serve where it was not recorded,
  each saying where it comes from, and `mount_fixture`'s docstring how far `url=` moves a
  recording. A sample of a file over the cap that cannot be cut by bytes is written by a
  script from one download, its row saying what it keeps, and a pull request deletes the
  fixture it leaves replayed by nothing. §10 names the fixture directory of a wrapper
  recorded only through tasks, of two wrappers of one name and of an auth flow's exchange.
  (ADR-0003, ADR-0018, ADR-0020, §10, https://github.com/xippios/sdk-core/issues/64,
  https://github.com/xippios/sdk-core/issues/100,
  https://github.com/xippios/sdk-core/issues/118,
  https://github.com/xippios/sdk-core/issues/147)
- Conventions §8: an error that a tool can return and that names another task, the one to
  call instead or the list task that names the known values, names that task's MCP tool
  too, as sdk-usda-nass's does: `list_param_values('state_alpha') lists the known values
  (over MCP, the tool usda_nass_list_param_values).` A task of `BULK_TASKS`, which has no
  tool, is named alone.
  (ADR-0022, §8, https://github.com/xippios/sdk-core/issues/111)
  - Hand-apply: `src/xippios/cashctrl/tasks_write.py` (sdk-cashctrl) — the messages that
    name `list_order_categories` (line 279), `create_person` (line 289), `update_order`
    (line 2263) and `list_accounts` (line 2358) → each names the task's tool beside it,
    `cashctrl_<task>`, and the tests that pin a message follow it — §8.
    `src/xippios/comtrade/errors.py` (sdk-comtrade) — `QueryTooLarge`'s advice naming
    `get_counts` (line 53) → its tool beside it — as above.
    `src/xippios/comtrade/params.py` (sdk-comtrade) — the reasons naming `list_codes`
    (line 232) and the list task of `{task}` (line 305), and the refusals naming
    `get_commodity_series` (lines 1008 and 1017), `get_data` (line 1048) and
    `get_bilateral_data` (line 1140) → each tool beside its task — as above.
    `src/xippios/eurostat/tasks.py` (sdk-eurostat) — the refusals naming `get_data`
    (lines 558, 617, 671 and 747), `get_cross_section` (line 622), `list_codes` (lines
    1007, 1018, 1116 and 1278), `list_products` (line 1114), `list_cn8` and `list_hs`
    (line 1272) and the task of `{task}` (line 1119) → each tool beside its task — as
    above.
    `src/xippios/faostat/_client.py` (sdk-faostat) — the refusal naming `list_domains`
    (line 384) → its tool beside it — as above.
    `src/xippios/faostat/tasks.py` (sdk-faostat) — the refusal naming `get_data` (line
    510) → its tool beside it — as above.
    `src/xippios/google/mail/tasks.py` (sdk-google-mail) — the refusal naming
    `list_messages` (line 235) → its tool beside it — as above.
    `src/xippios/usda/esmis/tasks.py` (sdk-usda-esmis) — the refusals naming
    `search_publications` (lines 497 and 708) and `list_releases` (line 628) → each tool
    beside its task — as above.
    `src/xippios/usda/gats/errors.py` (sdk-usda-gats) — `HS6_REASON`, naming
    `list_hs6_commodities` (line 46) → its tool beside it — as above.
    `src/xippios/usda/gats/params.py` (sdk-usda-gats) — the messages naming
    `list_countries` (lines 235, 251 and 389), `list_customs_districts` (lines 438 and
    452) and `list_hs6_commodities` (line 561) → each tool beside its task — as above.
    `src/xippios/usda/psd/params.py` (sdk-usda-psd) — the messages naming
    `get_world_data` (lines 63 and 270), `list_commodity_attributes` (lines 196 and 210),
    and `list_regions` with `list_countries` (lines 254, 269 to 271 and 285) → each tool
    beside its task — as above.
    `src/xippios/usda/wasde/tasks.py` (sdk-usda-wasde) — the reasons naming `list_tables`
    (line 621), `list_commodities` (line 666) and `list_regions` (line 707), and the
    refusal naming `get_table` (line 781) → each tool beside its task — as above.
- `UnknownCode` names a closest code whose name is its own text once, `Did you mean VA?`
  where it wrote `VA (VA)`, and its tail reads `If upstream added it since, the packaged
  list is out of date.`, where it named the maintainers' `/refresh-reference-data`, which
  an agent cannot run. `closest` takes `cutoff=`, 0.6 by default as before, and 0.5
  lets a code of two characters with one of them wrong match, `VS` naming `VA`.
  (ADR-0022, §5, https://github.com/xippios/sdk-core/issues/111)
  - Hand-apply: `tests/test_tasks.py` (sdk-comtrade) — `REFUSED_756` (lines 275 to 276)
    and `REFUSED_C16` (lines 740 to 741) end with the old tail, so the tests that compare
    a message with them fail: lines 294, 755, 783, 1687, 1860, 2516, 2750, 3292 and 3323
    → the new tail in both constants — core's tail changed.
    `tests/test_tasks.py` (sdk-eurostat) —
    `test_get_total_production_refuses_a_product_its_list_lacks` (lines 1872 to 1873) →
    the new tail — as above.
    `tests/test_params.py` (sdk-usda-esr) —
    `test_the_recorded_unknown_commodity_is_refused_naming_the_nearest` (lines 197 to
    198) → the new tail — as above.
    `tests/test_params.py` (sdk-usda-gats) —
    `test_the_recorded_unknown_partner_is_refused_without_a_close_code` (line 184) and
    `test_an_unknown_customs_district_names_the_nearest_ids` (line 432), which assert
    `/refresh-reference-data` in the message, and
    `test_the_membership_check_names_the_parameter_it_was_given_as` (lines 560 to 561) →
    the new tail — as above.
    `tests/test_params.py` (sdk-usda-psd) — `test_unknown_commodity_code_names_the_closest`
    (lines 133 to 134) and
    `test_an_unknown_code_without_a_close_match_still_reads_as_sentences` (lines 274 to
    275) → the new tail — as above.
    `src/xippios/usda/nass/params.py` (sdk-usda-nass) — `_check_value`'s own
    `Did you mean` hint (lines 122 to 124) → `hint` passed only when `close` is empty, the
    `list_param_values` sentence kept — `UnknownCode` names each bare value once, the same
    text.
- `record` and `record_sync` send once through the client they are given, whatever its
  `RetryPolicy` says, and never answer from the cache, so a 429 or a 5xx is recorded as it
  came and spends no second request. A source with a quota or a bill no longer builds a
  client on `RetryPolicy(max_attempts=1)` to record through `record`.
  (ADR-0015, §10, https://github.com/xippios/sdk-core/issues/148)
- Conventions §4 sets a file task's `meta.endpoint` to the file's name as upstream names
  it, `wasde1026.xml` rather than the file kind `wasde.xls`, and a list packaged from a
  released file names that file the same way. A download of an operation's answer keeps
  the operation's name, a file whose name carries the dataset's name is named by the part
  that every dataset's file shares, sdk-faostat's `All_Data_(Normalized).csv`, and a file
  read from the publisher's own origin or mirror keeps its name, the mirror's URL in
  `meta.request`.
  (ADR-0020, §4, §6, https://github.com/xippios/sdk-core/issues/135,
  https://github.com/xippios/sdk-core/issues/244,
  https://github.com/xippios/sdk-core/issues/280,
  https://github.com/xippios/sdk-core/issues/276)
- Conventions §4 reads the period-series rules for an upstream with no release calendar,
  a task that fetches one period, a split mode of a free-form query and the note on a
  series tool's ceiling, which counts the upstream calls one tool call spends. A
  paginated task over a list unbounded by nature or a metered upstream may return one
  upstream page per call, its cursor on its data, and collect nothing.
  (ADR-0012, ADR-0022, §4, https://github.com/xippios/sdk-core/issues/136,
  https://github.com/xippios/sdk-core/issues/238,
  https://github.com/xippios/sdk-core/issues/177)
  - Hand-apply: `src/xippios/usda/esr/tasks.py` (sdk-usda-esr) — the docstrings of
    `get_exports`, `get_latest_week` and `get_top_destinations` say that an empty list
    may be a market year not yet released — they answer one market year without reading
    the release list, and ESR answers an unreleased year with `[]`.
    `src/xippios/usda/nass/tasks.py` (sdk-usda-nass) — the docstring of each task that
    fetches one year says that an empty answer may be a year not yet released — Quick
    Stats names no release.
- Conventions §4 settles four cases of a release's time and `vintage`. The naive flag also
  marks a time whose printed zone upstream's own calendar and files contradict, kept with
  its offset dropped, and a release identifier that is a day or a month stays in `vintage`
  with `published_at` empty. A frozen feed whose answers carry their own releases keeps
  each answer's release in `vintage`, and a parameter that takes back a vintage keeps what
  is strictly later, keeps the whole answer's meta and refuses a value with a zone.
  (ADR-0022, §4, https://github.com/xippios/sdk-core/issues/53,
  https://github.com/xippios/sdk-core/issues/108,
  https://github.com/xippios/sdk-core/issues/119,
  https://github.com/xippios/sdk-core/issues/158)
- A tool's error answer sets `isError` on its result beside the family's text,
  `error: <ErrorClass>: <message>`: the answer to a `XippiosError` that the task raises, to
  arguments that the tool's schema refuses and to an argument that it does not declare, so
  a client tells it from data without reading the text. `mcp_call_text` returns the text
  of an answer so flagged and still fails an unknown tool or a task that crashed.
  (ADR-0026, §8, https://github.com/xippios/sdk-core/issues/168)
- A route answers an argument that a typed parameter refuses, a value outside an enum, a
  missing one or a body that is no JSON object, as problem details before the task runs:
  status 422, title `InvalidRequestError`, detail `<argument>: <message>` as the MCP
  adapter words it, with the count when there are several, and no input value, where
  FastAPI's own 422 answered a `detail` list that echoed the input.
  (ADR-0007, §9, https://github.com/xippios/sdk-core/issues/66)
  - Hand-apply: `tests/test_tasks.py` (sdk-eurostat) —
    `test_get_data_route_refuses_an_argument_its_schema_refuses` (line 443) asserts
    `detail[0]["loc"]` → `answer.json()["detail"] == message`, the text of
    `SCHEMA_REFUSALS` that the tool's test asserts, with the title `InvalidRequestError`,
    and its docstring says that core answers it — the route answers problem details.
    `tests/test_tasks.py` (sdk-cashctrl) — `test_list_accounts_is_a_post_route` (line 541)
    asserts FastAPI's `literal_error` → `rejected.json()["title"] == "InvalidRequestError"`
    and a detail that starts with `dir: ` — as above.
- Conventions §2 lets a task compose another task of its own `tasks.py`, awaiting its
  `_async` function, so the request, its refusals and the meta live once, and §4 has the
  composing task build its meta through the `ResultMeta` constructor, never `model_copy`.
  A parser of a bulk file kind may return `Iterator[Model]`, a generator that reads the
  file as the records are taken, where every other parser returns `list[Model]`.
  (ADR-0001, ADR-0020, §2, §4, https://github.com/xippios/sdk-core/issues/70,
  https://github.com/xippios/sdk-core/issues/90)
- Conventions §2 and §6 pace each host a source sends to with one limiter: a second base
  URL on the same host goes through the source's one client, a publisher's own origin or
  mirror takes its canonical host's pace with `meta.endpoint` naming the URL sent, or a
  file's name for a file, and a dependent sends nothing to its dependency's host. `classify` maps the shapes upstream
  documents and, where it documents none, the shapes the source recorded, each backed by
  a fixture that a test passes to it, which the review checklist's item 3 checks.
  (ADR-0008, ADR-0010, §2, §4, §6, https://github.com/xippios/sdk-core/issues/61,
  https://github.com/xippios/sdk-core/issues/113,
  https://github.com/xippios/sdk-core/issues/239,
  https://github.com/xippios/sdk-core/issues/276)
- Conventions §3 gives what upstream does but never documents one home, the hand-written
  `docs/upstream/OBSERVED.md`, each note naming its probe or the files it was written
  from, and the review checklist's item 2 counts a parameter traceable there as traced.
  `FETCHED.md` lists the pages a snapshot leaves out under `Not fetched` with their
  reason, a page behind a login with its status and redirect host, and a sample under
  `docs/upstream/samples/` is documentation with its row, never a test fixture.
  (ADR-0003, §3, https://github.com/xippios/sdk-core/issues/55,
  https://github.com/xippios/sdk-core/issues/103)
- The recorder drops the response headers that only identify a request, such as
  `x-amz-cf-id`, `x-request-id` and `x-transaction-id`
  (`xippios.core.testing.fixtures.REQUEST_ID_HEADERS`), so a new recording brings no audited
  entry of the secret scan for them. `ETag` and `x-amz-version-id` stay.
  (ADR-0019, §10, https://github.com/xippios/sdk-core/issues/161)
- The response cache stores an answer only once `get_answer` has decoded it and, with
  `parse=`, parsed it, so a 200 whose body fails is requested again on the next call
  instead of answering from the cache until its entry expires. `get`, `get_json`,
  `request` and `record` still read the cache and store nothing.
  (ADR-0015, §6, https://github.com/xippios/sdk-core/issues/122)
- `cap_result` cuts the rows of a result whose `data` is a model that holds one list, and
  no other field a list, once it passes the byte bound: the rows are cut as a list
  result's are, with the usual note, and the model's other fields stay whole, where the
  model was a note and a preview until now. Within the byte bound such a model returns
  whole, and a model with no list or with two, or whose other fields alone pass the
  bound, is still the preview.
  (ADR-0016, §8, https://github.com/xippios/sdk-core/issues/131)
  - Hand-apply: `tests/test_tasks.py` (sdk-cashctrl, sdk-x) — a test that expects a note
    and a preview from a model over its cap (`get_report_data`, `count_posts`) → its rows
    cut, its other fields whole and the cut note — the cut of a model's rows.
    `CLAUDE.md` (sdk-cashctrl, sdk-x) — the lines that say such a result is cut whole into
    a note and a preview → its rows are cut and its other fields kept — the same cut.

### Fixed

- `parse_decimal` gives `None` for the texts `NaN`, `Infinity` and `sNaN` and every other
  result that is no finite number, where it gave `Decimal('NaN')`, `Decimal('Infinity')`
  and `Decimal('sNaN')`, as its docstring promised for anything that is not a number.
  Every finite text reads as before.
  (ADR-0008, https://github.com/xippios/sdk-core/issues/128)
  - Hand-apply: `src/xippios/usda/wasde/parse/wasde_xml.py` (sdk-usda-wasde) — `_value`
    (lines 198 to 201), whose `is_finite()` guard (line 201) → `return parse_decimal(text)`,
    `tests/test_parse.py`'s `NaN` and `Infinity` cases (lines 377 to 378) passing
    unchanged — core gives `None` for them.
- `render_enums` keeps a camelCase hump in a default class name, after a lower-case letter
  or a digit, `attributeId` giving `AttributeId` where it gave `Attributeid` and
  `partner2Code` `Partner2Code`, and a key without a hump keeps its name, `state_alpha`
  and `STATE_ALPHA` `StateAlpha`. The default gives every class name that sdk-comtrade,
  sdk-usda-esr, sdk-usda-gats, sdk-usda-nass and sdk-usda-psd commit, but sdk-usda-nass's
  `ProgressStage` and `ConditionCategory`, which stay in its `class_names`, so no class a
  source commits changes its name and a re-render under conventions §15 item 6 writes the
  same module.
  (ADR-0008, https://github.com/xippios/sdk-core/issues/95)
  - Hand-apply: `scripts/refresh_reference.py` (sdk-usda-esr, sdk-usda-gats,
    sdk-usda-psd) — the line `class_names[id_field] = id_field[:1].upper() +
    id_field[1:]` (esr line 125, gats line 148, psd line 142), the `class_names` dict
    (lines 113, 139 and 130) and its argument to `render_enums` (lines 126, 149 and 143)
    → dropped: the default gives `UnitId`, `UnitOfMeasureId`, and `UnitId` and
    `AttributeId` — the default gives the line's name for an id field in camelCase with no
    upper-case run and no separator, as each of these is. For another id field the line
    stays: it keeps `countryISO` as `CountryISO` and `unit_id` as `Unit_id`, where the
    default gives `CountryIso` and `UnitId`.
    `scripts/refresh_reference.py` (sdk-cashctrl, sdk-faostat, sdk-google-mail, sdk-x) —
    the same line (line 110 in sdk-cashctrl, sdk-google-mail and sdk-x, 181 in
    sdk-faostat), its dict (98, 169) and its argument (111, 182) → dropped, since none of
    the four renders a list yet, as long as each id list it takes up later has such an id
    field — as above.
    `scripts/refresh_reference.py` (sdk-comtrade) — `class_names=class_names` in the
    `render_enums` call (line 483) → dropped, the dict of line 478 kept for the order of
    line 479: the default gives the ten names it sets, each key in camelCase with no
    upper-case run — as above.
- A sync task whose coroutine raises `SystemExit` or `KeyboardInterrupt`, or awaits a task
  that does, hands it to its caller, and the background loop serves the next call, where
  the loop's thread ended and that call and every later one waited for ever. So a script
  may exit from inside a sync task with its status. `sync` of a callable without a
  `__name__`, a `functools.partial` say, raises a `TypeError` that names
  `functools.update_wrapper`, where it raised an `AttributeError`.
  (ADR-0002, https://github.com/xippios/sdk-core/issues/77)
  - Hand-apply: `scripts/refresh_reference.py` (sdk-usda-esmis) — the docstring of
    `Refused` (lines 58 to 63) drops its reason, that a `SystemExit` raised in the
    coroutine stops the loop's thread and leaves the caller waiting for ever. `Refused`
    may stay as the walk's refusal that `main` turns into its exit — core hands a
    `SystemExit` back to the caller.
- The docstrings of `fixture_path`, `replay_fixture`, `ReplayFixture` and the fixture
  module name the fixture directory after the wrapper function, or the task for an
  exchange recorded through a task, as conventions §10 has it since 1.22. The parameter
  keeps its name, `endpoint`. (ADR-0003, §10, https://github.com/xippios/sdk-core/issues/97)
- Both adapters keep the metadata of an `Annotated` task parameter: a `Field` constraint,
  a description or a validator reaches the tool's input schema and argument check and the
  route's parameters, where it was dropped and enforced by nobody. A tool answers a value
  that the constraint refuses as any refused argument, and a route as 422.
  (ADR-0007, ADR-0014, §8, §9, https://github.com/xippios/sdk-core/issues/68)
- A cache miss through `get_answer` carries the time its entry was stored, one reading of
  the clock for both, taken when the answer arrived and before the decode and the parse,
  so a later hit and the miss that stored it report one `retrieved_at` and a test
  asserts them equal.
  (ADR-0015, §4, https://github.com/xippios/sdk-core/issues/79)
- `register_tasks` and `router_from_tasks` skip a bulk task behind a wrapper whose own
  `__module__` names another module, a tenant lock's, when its `__wrapped__` leads to the
  task. A wrapper that keeps neither wraps `tool_functions(tasks)`, which leaves the bulk
  tasks out first.
  (ADR-0019, https://github.com/xippios/sdk-core/issues/170,
  https://github.com/xippios/sdk-core/issues/155)
- `quiet_request_logging` sets the `httpx2` and `httpcore2` loggers to `WARNING` with
  `httpx` and `httpcore`, so the `mcp` SDK's own HTTP client logs no request URL either.
  The testing plugin gives all four levels back after every test.
  (ADR-0005, ADR-0013, §10, https://github.com/xippios/sdk-core/issues/176)
- A cut that shows no row, since the first row alone passes the byte bound, says so in its
  note, `the first row alone exceeds the byte cap` or `the row at offset <start> alone
  exceeds the byte cap`, and names no resume offset. Until now it ended `resume with
  start=<start>`, the start the call had just used, so a tool that followed the note asked
  for the same row again.
  (ADR-0016, §8, https://github.com/xippios/sdk-core/issues/175)

### Security

- The client's `auth` goes to the base URL's origin only, so a file link on another host
  gets no key unless the call passes an `httpx.Auth` of its own, and a signed link in
  `meta.request` reads its signature (`sig`, `X-Amz-Signature`) `REDACTED`. A request sent
  with `auth=None` or to another origin spends no quota: the `QuotaPolicy` neither holds it
  back nor reads its answer, the limiter still paces it, and the api.data.gov gateway's
  `classify` reads the base URL's answers alone. Every request carries the extensions
  `xippios_auth` and `xippios_origin`, which say where its credentials go.
  (ADR-0015, ADR-0019, ADR-0009, §4, §6, §7, https://github.com/xippios/sdk-core/issues/163)
  - Hand-apply: `src/xippios/comtrade/_client.py` (sdk-comtrade) — the comment above `auth`
    (lines 206 to 213) says that the keyless reference files and public operations take
    the pace alone, no longer `policy` — a spent key quota holds no keyless call back.
    `src/xippios/comtrade/api/get_comtrade_releases.py` (sdk-comtrade) — the module
    docstring (lines 12 to 14) drops "and its `policy`: once upstream has said the key's
    quota is spent, this call is held back too" — the same.
    `src/xippios/comtrade/api/get_world_share.py` (sdk-comtrade) — the module docstring
    (lines 14 to 16), the same sentence — the same.
    `CLAUDE.md` (sdk-comtrade) — the reference files' "and a spent quota holds it back
    too" (line 70) and the public operations' "and `policy`, so a spent key quota holds
    them back too" (lines 77 and 78) go — the same.

### Breaking

- A multi-tenant source declares the parameter that names a tenant once, on its registry,
  `Tenants(..., param="org")`, required, and a server bound to one tenant no longer serves a
  task unbound: `bind_tasks` refuses, with `ValueError` naming the task and the parameter, a
  task that lacks it, where it returned the task as it was, unless it is the tenant list or
  its module names it in `NO_TENANT_TASKS`, beside `BULK_TASKS`, as touching no tenant. The
  family check gains `test_family_tasks_take_one_tenant`, which holds every task of a source
  with a `Tenants` registry, with no opt-in, to the registry's `param` once, required with
  no default, a `str`, the same two excepted, and `serve_tenants` takes its option from the
  registry and `TenantLock(TENANTS, "acme")` takes the registry, where both took a `param`
  of their own. Conventions §7 states the line for core and for a source's own tasks: one
  tenant per task, required, names only from the tenant list, nothing shared between
  tenants.
  (ADR-0036, §7, §8, https://github.com/xippios/sdk-core/issues/298,
  https://github.com/xippios/sdk-core/issues/299)
  - Hand-apply: `src/xippios/cashctrl/_client.py` (sdk-cashctrl) — `param="org",` after
    `list_var="CASHCTRL_ORGS",` in the declaration `TENANTS = Tenants(...)` (line 97) —
    core's `Tenants` requires the parameter that names a tenant, and the family check holds
    each of the 46 tasks to it, which takes `org` once, required, a `str`.
    `src/xippios/google/mail/_client.py` (sdk-google-mail) — `param="account",` after
    `list_var="GOOGLE_ACCOUNTS",` in the declaration `TENANTS = Tenants(...)` (line 104) —
    as above, for the 11 tasks, which take `account`.
- `download` refuses a `dest` that is a directory, or whose directory does not exist, with
  `InvalidRequestError` in the client's source's name, where it raised `ValueError`, with
  the same two texts and still before anything is sent, `before_request` included. Code
  that caught `ValueError` for it catches `InvalidRequestError`. Its documents and
  `Downloaded`'s state the mode of the file it writes, `0600`, as `tempfile.mkstemp`
  creates it, also over a file of another mode.
  (ADR-0019, ADR-0007, §5, §6, https://github.com/xippios/sdk-core/issues/152)
  - Hand-apply: `src/xippios/eurostat/tasks.py` (sdk-eurostat) — `_target` (lines 1508 to
    1522) goes, and `download_dataset_async` (line 1651) and `download_trade_async` (line
    1767) pass `Path(dest)` — core refuses a bad `dest` with eurostat's two texts before
    any request, as `tests/test_tasks.py` asserts at lines 1482, 1485, 2650 and 2653,
    which pass unchanged.
    `src/xippios/eurostat/api/sdmx.py` (sdk-eurostat) — `data_query`'s `Raises:` names
    `InvalidRequestError` for a bad `dest` where it names `ValueError` (line 195) — core's
    refusal is the taxonomy's.
    `src/xippios/cashctrl/api/_download.py` (sdk-cashctrl) — the docstrings of `check_dest`
    and `download` drop "where core's `download` raises `ValueError`" (lines 96 to 98 and
    128 to 130). `check_dest` stays, since `download` streams into a temporary file of its
    own, which core's check never sees, and a report's tree is read before it — core no
    longer raises `ValueError`.
- A tool refuses an argument that it does not declare before it runs, whatever its value,
  and names the ones it declares, where the argument was dropped and the tool ran with its
  default:
  `error: InvalidRequestError: yaer: Not an argument of this tool; it takes series_id, year`.
  So a call that still names a tenant on a server that a lock binds is refused, where it
  ran for the bound tenant.
  (ADR-0014, §8, https://github.com/xippios/sdk-core/issues/84)
  - Hand-apply: `tests/test_org_lock.py` (sdk-cashctrl) —
    `test_a_call_that_still_passes_org_is_answered_for_the_bound_org` (line 175) goes with
    the lock's tests that the note on the lock's return deletes, since core's
    `tests/test_tenant_lock.py` holds the refusal,
    `error: InvalidRequestError: org: Not an argument of this tool; it takes note`, and
    `test_the_bound_read_server_reaches_the_bound_organisation_only` (line 216) → calls
    `cashctrl_list_currencies` with `{}`, its `{"org": "xa"}` refused — core refuses an
    argument that no tool of a bound server declares.
    `CLAUDE.md` (sdk-cashctrl) — the sentence that a call that still passes `org` is not
    refused, observed under core 0.3.0 → core's argument check refuses it, naming the
    tool's arguments — as above.
    `tests/test_account_lock.py` (sdk-google-mail) —
    `test_a_call_that_still_passes_account_is_answered_for_the_bound_account` (line 185)
    goes with the lock's tests that the note on the lock's return deletes, as in
    sdk-cashctrl,
    and `test_the_bound_read_server_answers_for_the_bound_account_only` (line 221) →
    calls `google_mail_get_profile` with `{}`, its `{"account": "xa"}` refused — as above.

## [0.3.2] - 2026-11-17

No behavior changes: the code is that of 0.3.0 but for a docstring. The repository's own
`.github/` names nothing that stands around it, its organization's checks start on no label
as sdk-template renders them for a source, and the family check's docstring tells a source's
two CI steps as sdk-template 0.3.3 renders them. A source takes nothing by hand: its bound
`~=0.3.0` takes 0.3.2.

### Changed

- `.github/workflows/organization.yml` runs on the opening, a push, a reopening and an edit
  of a pull request, no longer on `labeled`, and neither of its jobs has a condition of its
  own, as sdk-template renders the file for a source: GitHub reports a head's checks from
  its newest run, and a label set at the opening started a run that skipped both jobs.
  `.github/CODEOWNERS` no longer owns `/rules/**`, a path that the same render drops and
  that holds no file here. (https://github.com/xippios/sdk-template/issues/152,
  https://github.com/xippios/sdk-core/issues/231)
- `.github/CODEOWNERS` is the repository's own file: its header says so, and it names the
  paths that sdk-template renders for a source, without the lines under `src/` and of
  `workspace.toml`, `composer.json` and `package.json`, which matched no file here. The
  comment of `.github/workflows/publish.yml` names the maintainer who approves the `pypi` run
  by role and says that nobody pushes the tag by hand, and no step of the workflow changes.
  (https://github.com/xippios/sdk-core/issues/224, https://github.com/xippios/sdk-core/issues/215)

### Fixed

- The docstring of `xippios.core.testing.family` describes the two CI steps of a source as
  sdk-template 0.3.3 renders them: every pull request but Dependabot's brings an entry, a
  fragment under `changelog/` or a change of `CHANGELOG.md`, and no branch name exempts a
  release or an adoption. A fixture that a pull request only moves is neither added nor
  changed under the cap, as ADR-0019's amendment of 2026-11-13 reads it.
  (ADR-0019, §12, https://github.com/xippios/sdk-core/issues/209)

## [0.3.1] - 2026-11-13

Documents only: the code is that of 0.3.0. With conventions 1.26 and 1.27 the documents say
what a change must satisfy wherever a repository is worked and leave out how a change lands,
the 27 decision records have an index, a change's entry is a fragment under `changelog/`,
and `README.md` lists the documents. The release also carries the documentation that waited
since 0.3.0: conventions 1.22 to 1.25 and the records of Google Mail, the host and X
(ADR-0025 to ADR-0027).

### Added

- `.github/CODEOWNERS` names the paths whose change needs the maintainer's review: of the
  repository's own files, `.github/`, `.claude/`, `CLAUDE.md` and `pyproject.toml`.
  (https://github.com/xippios/sdk-core/pull/190, https://github.com/xippios/sdk-core/pull/198)
- The 27 decision records have an index, `docs/adr.md` for people and `docs/adr.json` for
  machines, which `scripts/adr_index.py` writes from the records' headers. With `--check` it
  writes nothing and exits 1 when either file is stale, a record's first line does not read
  `# ADR-NNNN: <title>` or two records take one number. Each header reads
  `Status: <status> · Date: <date>`, then its other fields, and `docs/reports/` holds the dated
  reports a record cites.
  (https://github.com/xippios/sdk-core/issues/193)
- Every change brings its changelog entry as a fragment, a file of its own under `changelog/`
  holding its bullet, which the release assembles into its section of `CHANGELOG.md`.
  `changelog/README.md` gives a fragment's name, its bullet and its Hand-apply note, for a
  change that a source's adoption follows by hand.
  (https://github.com/xippios/sdk-core/issues/197)

### Changed

- The records carry what conventions 1.26 changed. ADR-0018's amendment of 2026-11-13 names
  each rule it changes and gains (p): the clause that bound a source starting on a git pin of
  core 0.3.0 left the header, since every such source bounds `xippios-core~=0.3.0` from PyPI.
  ADR-0019 gains an amendment for §10's reading that a fixture a pull request only moves is
  neither added nor changed, and ADR-0027 gives its probe's count of requests and no longer
  what they cost. (ADR-0018, ADR-0019, ADR-0027, §10,
  https://github.com/xippios/sdk-core/issues/221)
- Conventions 1.27: §13 names `xippios/.github` as the organization's repository whose
  reusable workflows are called at `@main`, where it named the retired gates' repository.
  §12 has a dependent that bundles its adoption with feature work say so in its release's
  section of `CHANGELOG.md`, where it said a briefing. (ADR-0018, ADR-0021, §12, §13,
  https://github.com/xippios/sdk-core/issues/207)
- A pull request runs the organization's checks from `xippios/.github`:
  `.github/workflows/organization.yml` calls the conventions review as the job
  `conventions` and the ADR-index check as the job `adr-index`, and `gates.yml`, which
  called the two workflows of the retired gates, is deleted. `mypy --strict` reads
  `scripts/` beside `src` and `tests`. (§11, §13,
  https://github.com/xippios/sdk-core/issues/191,
  https://github.com/xippios/sdk-core/issues/206)
- The repository works alone: `README.md` lists its documents under `## Documents`, each by
  its URL on GitHub, and `CLAUDE.md` gives the package, its layout, its commands and its
  code rules and links that list.
  `.claude/settings.json` allows the checks and local git and no push, pull request or
  merge, and the pull request template copies the definition of done, the fragment under
  `changelog/` among it, as a reminder that the description need not tick.
  (ADR-0018, https://github.com/xippios/sdk-core/issues/191,
  https://github.com/xippios/sdk-core/issues/202,
  https://github.com/xippios/sdk-core/issues/216)
- Conventions 1.26: the documents say what a change must satisfy wherever a repository is
  worked and no longer how it lands, so §13, §15, the definition of done and the review
  checklist drop the merge classes, the auto-merge of an adoption or release PR, the
  branch names and the rule that a PR's description is the checklist. A change's entry is
  a fragment under `changelog/`, which a release PR assembles and deletes as one of the
  files §12 lets it change, and a repository without the folder keeps a line under
  `## [Unreleased]`. §2 names an existing source's rename PR without ambiguity, §10 lets a
  fixture over the cap move with its directory, and the hand-over and the roadmap lose
  their stale sentences. (ADR-0018, §2, §10, §12, §15,
  https://github.com/xippios/sdk-core/issues/203)

### Documentation

- **ADR-0003, amendment 2026-10-28**: fidelity in names is owed to what a consumer sees,
  `meta.endpoint`, the first line of a wrapper's docstring, the snapshot and the
  packaged parameter names; a layer-1 wrapper's module and function carry the upstream
  operation name in snake case, and its fixtures live in a directory named after it; the
  task layer and the MCP tool names are unchanged. **ADR-0018** gets a dated note under
  amendment (e): the gates repository has been `xippios/sdk-gates` since its rename on
  2026-10-27.
- **Conventions 1.22**: §2 names a wrapper module and its function after the upstream
  operation in snake case, from the operation's id in the snapshot (an OpenAPI
  `operationId`, a WADL method id) or else from the path (an `operationId` that restates
  the path, or an opaque one, counting as absent), without a controller prefix every
  operation of the API shares (the FAS APIs' `ESRData_`, `PSDData_`, `GATSData_`), a run
  of capitals one word, a file suffix that tells operations on one path apart kept as
  the last word (the default `.json` dropped) and upstream's spelling kept; the verbatim
  id stays in the wrapper's docstring and in its `endpoint=`, so `meta.endpoint` does
  not change; where operation ids repeat, one module per service holds them; a second
  function on the same endpoint is named after the wrapper with a suffix that says what
  differs, and a helper that calls no endpoint keeps a plain name; an existing source
  renames in one PR of its own right after its core 0.3.0 adoption, never inside it, or,
  already past that adoption, in the first PR of its next version. §10 keeps a wrapper's
  fixtures under `tests/fixtures/<wrapper>/<case>.json`, the case name in lowercase
  snake case with an upstream code written as upstream writes it, and a fixture recorded
  through a task rather than a wrapper lives under the task's name. §15 item 3 makes
  code core removed for its one consumer part of that consumer's adoption, copied from
  the commit core's handover names and listed file by file in the PR description with
  the ADR that moved it; item 8 excepts 1.22's name rule; §15 names `xippios/sdk-gates`
  as the home of the merge classes.
- The definition of done's Adoption PR block and its copy in
  `.github/PULL_REQUEST_TEMPLATE.md`: a line for code copied in from core, the current
  conventions version applied with 1.22's name rule excepted, and `xippios/sdk-gates` as
  the home of the merge classes.
- The review checklist's item 16: a new wrapper's module, function and fixture directory
  follow the name rule, and the verbatim id stays in the first line of its docstring and
  in `endpoint=`.
- **ADR-0025**: Google Mail, sdk-google-mail's decisions. Its read server is held to
  loopback unless `--allow-remote`, checked in its own `apply_options` until core 0.4.0
  carries the `loopback_only` option (row 282, the host its second consumer by the
  session's recommendation, row 296); `RefreshTokenAuth`, an `EnvKeyAuth` whose key is
  the refresh token and whose `auth_flow` renews the access token in memory, is the
  second consumer of a renewing-bearer base for core 0.4.0; a grant's scopes are
  upstream's to enforce, and `classify` maps the refusal to a re-consent `AuthError`;
  the multi-tenant kit (`Tenants`, `list_task`, the binding lock wrapper,
  `assert_write_tools`, the demo-only conftest strip, the serve command) is copied from
  sdk-cashctrl and returns to core in 0.4.0; `get_message` returns a decoded view, a
  projection by MIME role, the faithful tree on the wrapper.
- **ADR-0026**: the host xippios-mcp, a public package that is no source. 0.1.0 runs on
  today's packages, each package's server mounted by path; a group never mixes read and
  write tools, and the tool lists are checked at startup; per-endpoint auth is none or a
  bearer, the bearer the default, with allowed hosts and `transport_security` for a
  reverse proxy; the host applies the loopback rules itself to an endpoint with `auth:
  none` and is `loopback_only`'s second consumer (row 282), the session's recommendation
  (row 296); `isError` is read once core sets it; the `-read` and `-write` names; the
  template's package contract is its 0.2.0 interface; the sources are extras with `>=`
  bounds, an exception to ADR-0021 for the host alone; claude.ai needs an OAuth
  authorization server in front, Pomerium Core the runbook's choice. `CLAUDE.md` lists
  both ADRs.
- **ADR-0014, ADR-0018, ADR-0021, ADR-0022, ADR-0023 and ADR-0024, amended 2026-10-29**:
  ADR-0024's decision 6 is reversed for the kit that returns to core, as its status line
  now says, with a dated line each under ADR-0014 and ADR-0023; ADR-0014's second line
  makes the host the deployment that protects a write server beyond loopback. ADR-0021
  gains the dependency order (a dependent's adoption release follows a dependency's new
  minor right after, a breaking minor only, since a patch reaches the dependent inside
  its bound), the route for a dependency's new surface and a pointer to the host's
  exception; ADR-0022 a reading of 2026-10-29, a load time is never a vintage for a
  source whose only time is a load time; ADR-0018 (g) the version rule, (h) the refresh
  rule and (i) §15's three routes.
- **Conventions 1.23**: the version line applies the conventions to the host
  `xippios-mcp` where ADR-0026 binds it. §1 names `xippios-<source>-mcp-read` and
  `-write` for a source with a write server, lists `google-mail` (the shared namespace
  `google`, Drive later as `google-drive`) with the dated sentence that `mail` is
  Johannes's name for the product upstream calls Gmail, and names
  `GOOGLE_<NAME>_REFRESH_TOKEN`; §3 makes a MIME message's decoded view a projection by
  role; §4 says a load time is never a vintage, for a source whose only time is the time
  upstream loaded the data; §8 names the servers `-read` and `-write` where a write
  server exists, keeps `server.name` the slug, has a host group never mix read and write
  tools, and has an error answer set `isError` from a source's adoption of the core
  release that carries the code (core 0.4.0 as planned, row 283); §12 states the version
  rule (pre-1.0 only a breaking change bumps the minor), the refresh rule (a PR only
  when a record changed or `fetched` goes from a bare date to the full time, otherwise a
  coordination log line the release PR cites) and the dependency order; §13 gains the
  topic `email`; §15 gains three routes, a core release without a template tag, a
  dependency's minor whose new surface the dependent uses and a source frozen on a
  template tag, item 2 not applicable on the first and the third.
- The definition of done's `copier update` line and its last Process line, and their
  copies in `.github/PULL_REQUEST_TEMPLATE.md`: `copier update` not applicable on §15's
  routes (1) and (3); the reference refresh a PR of its own only when a record changed
  or `fetched` went from a bare date to the full time.
- The review checklist's items 12 (§15's item 2 does not apply on §15's routes (1) and
  (3)) and 13 (the refresh rule), and its leak rule, which names `_REFRESH_TOKEN` and
  `_SECRET` beside `_API_KEY`, as `CLAUDE.md`'s now does.
- `docs/handover.md`, "Adopting core 0.3.0", sdk-cashctrl: two dated brackets, its
  template frozen on v0.2.2 (§15's route (3)) and its copy of `client_for`, which closes
  the replaced client.
- **ADR-0027**: X as a metered, content-bearing source, sdk-x's decisions. The first
  release reads with the app's Bearer Token in `X_API_KEY` through `BearerAuth`, and
  posting, user-context auth and owned reads wait for their own ADR; spend is bounded
  outside the code, by the console's spending limit, a dollar budget line in every
  briefing that spends X credit and one billable live call a night, and the 15-minute
  per-endpoint windows are `classify`'s, with no `QuotaPolicy`; fixtures are recorded
  only from @XDevelopers, @USDA and @FAO, the recorder rewriting X Content by key before
  the write and admitting the `most_recent_post_id` expansion only; tasks return one
  upstream page per call with explicit token paging, at most 0.50 USD for posts or 1.00
  USD for users (1.50 USD with `lookup_users`' optional `most_recent_post`), under
  per-tool byte caps that hold a whole page; curated account lists are never packaged.
  Nothing in `xippios.core` changes. `CLAUDE.md` lists it.
- **ADR-0010, ADR-0025 and ADR-0026, amended 2026-10-30**: ADR-0010 leaves per-endpoint
  windows shorter than an hour to `classify` under a fast self-imposed pace, never
  rationed ahead and with no `QuotaPolicy` (row 304); ADR-0025's D-c records the scope
  refusal Gmail sends, HTTP 403 `insufficientPermissions` with an `insufficient_scope`
  challenge, not the 401 `authError` fold, and that permanent deletion and the settings
  writes would each be a third scope set (row 333); ADR-0026 gains host-built servers for
  groups and tool lists, the Forge recipe out of the public repository, the entry point
  `xippios-mcp`, the `-read` and `-write` rule as the operator's, and D114's free host
  minors with the package contract at its first minor after core 0.4.0 and template
  v0.4.0 (row 306).
- **Conventions 1.24**: §1 lists `x` among the sources (ADR-0027); §6 leaves
  per-endpoint windows shorter than an hour to `classify`, with no `QuotaPolicy` until
  row 318 (ADR-0010, amendment 2026-10-30); §13 gains the topic `social-media`
  (ADR-0027).
- **ADR-0016, amended 2026-10-30**: decision 4's byte bound above the default gains a
  second case beside a reference list an agent needs whole, a tool whose result is one
  upstream page that must return whole, to which the row bound never applies, which a cut at the default
  would turn into a preview: a cursor-paged page losing the `next_token` the caller
  needs for the next page, or a bounded lookup (sdk-x's post tools at 128,000 bytes and
  `lookup_users` at 160,000, row 338 item 3); the row bound is unchanged, and where the
  upstream bills per result the tool's docstring states the price. **ADR-0027** names
  that amendment beside ADR-0016's decision 4 in its decision 4 and §8's clause in its
  Consequences, and its Rejected bullet cites ADR-0012's collect-every-page decision by
  its content. The README's cap paragraph names the whole-page case beside the
  reference tool.
- **Conventions 1.25**: §8 gives a tool whose result is one upstream page that must
  return whole a byte bound of its own, beside the reference tool's (ADR-0016,
  amendment 2026-10-30).

## [0.3.0] - 2026-10-27

The family review of 2026-10-25 in one minor: its core items C1 to C11 and C13 to C15
(C12 shipped in 0.2.1), each named below with what it did; the code of ADR-0019 (bulk
downloads and non-JSON payloads) and ADR-0022 (packaged answers and release times),
whose rules 0.2.1 shipped as documentation; and ADR-0024, under which sdk-cashctrl
stands alone: tenants, the tenant lock, `assert_write_tools` and the recorder's host
placeholder, encoded matching, JSON verify and `rewrite` leave core for it. What had no
consumer is deleted and the export lists keep what consumers import (ADR-0023); what
sdk-usda-psd, sdk-usda-esr and sdk-usda-gats carried as copies, the api.data.gov gateway
and the packaged lists with their refusals, is core's now. Conventions 1.16 to 1.21 come
with it (0.2.1 shipped 1.15). While core is 0.x a minor keeps no compatibility with the
one before it (conventions §12): a source moves to `xippios-core~=0.3.0` and adopts this
release in one adoption PR before its next release, through conventions §15 with
`/adopt-release` (ADR-0018), and the rules of ADR-0019 and ADR-0022 bind it from that
adoption (conventions, header of 1.21). "Hand-apply for sources" below lists, per
source, what that PR changes by hand; the section "Adopting core 0.3.0" of
[`docs/handover.md`](https://github.com/xippios/sdk-core/blob/main/docs/handover.md), in
the repository and not in the sdist, walks the same items through §15.

The test suite counts 6,830 lines, from 8,072 at 0.2.1 and 7,546 at 0.2.0, by
`git ls-files 'tests/**/*.py' 'tests/*.py' | xargs cat | wc -l`, against the family
review's target of about 4,500 to 5,000. It stays above the target: the deletions with
no consumer took 834 lines and the move to sdk-cashctrl 1,271, while the tests of the
new code added 863 net, 29 for the gateway module after the slimmed quota policy's tests
went, 494 for the downloads, the recorder's truncation and the redaction rule, 310 for
the packaged answers, and 30 for the renderer, the argument check, the payload-free
parse failures, the cache clearing and the live run's quota summary, after 214 lines of
renderer tests went.

### Removed

- **`xippios.core.config` and the `pydantic-settings` dependency** (the family review's
  C1, a settings module with no consumer; ADR-0002, amendment 2026-10-27; ADR-0023,
  decision 5): `SourceSettings` goes; `resolve_api_key`, whose one caller was
  `EnvKeyAuth`, is folded into `xippios.core.client.auth` as a private helper with the
  same behaviour for that caller and the same `ConfigError` message. `pydantic` stays,
  `SecretStr` with it. Conventions 1.16 §7: the environment is read through the
  `EnvKeyAuth` helpers.
- **The sync `Client`** (the family review's C2, a sync client with no consumer;
  ADR-0002 and ADR-0015, amendments 2026-10-27): every source derives its sync task
  functions with `xippios.core.sync`, which stays. `xippios.core.client` no longer
  re-exports `UseClientDefault`, and core no longer imports it from httpx's private
  `httpx._client`: `auth=` keeps its three states on `AsyncClient.request`, `get` and
  `get_json` and on `record` and `record_sync` (the client's credentials by default,
  `None` for none, an `httpx.Auth` to replace them), its default now a sentinel of
  core's own.
- **`AsyncClient.derive`, the `limiter=` argument and the `limiter` property, and
  `retry=` and `timeouts=` on `record` and `record_sync`** (the family review's C3,
  overrides no source calls; ADR-0015, amendment 2026-10-27; asked for by sdk-comtrade):
  the rate limiter is built from `config.rate_limit` alone, and the testing plugin,
  which patches `TokenBucket.acquire`, needs neither. A recording goes through the
  client it is given; one that must not retry a 5xx records through a client whose
  config says `RetryPolicy(max_attempts=1)`. `auth=` per call stays: sdk-comtrade
  records its keyless reference files with it.
- **`paginate_pages` and `paginate_cursor`** (the family review's C4, page paging folded
  into offset paging and cursor paging deleted; no consumer): `paginate_offset` keeps
  its signature, and its docstring shows how a page-numbered endpoint maps the offset to
  its page, `page = first_page + offset // page_size`. sdk-cashctrl, its one consumer,
  is unaffected.
- **26 names leave the export lists** (the family review's C5, the public surface cut to
  what consumers import; ADR-0023, decision 5: an `__init__.py` exports only what
  consumers import), each still importable from the module that defines it:
  `CacheBackend`, `EnvKeyAuth`, `QuotaSnapshot` and `load_csv` from `xippios.core`;
  `CacheBackend`, `EnvKeyAuth`, `QuotaSnapshot`, `WIRE_HEADERS`, `Params`,
  `TokenBucket`, `send_with_retries` and `strip_wire_headers` from
  `xippios.core.client`; `LIVE_ENV`, `PLACEHOLDER_KEY`, `FixtureRequest`,
  `live_enabled`, `mount_fixture`, `replay`, `write_fixture`, `scrub_headers`,
  `scrub_params` and `scrub_url` from `xippios.core.testing`; `is_write_server`,
  `quiet_request_logging` and `register_tasks` from `xippios.core.mcp`;
  `PROBLEM_MEDIA_TYPE`, `STATUS_BY_ERROR`, `install_error_handlers` and
  `problem_response` from `xippios.core.http`. With the six deleted names above, the
  five lists go from 113 entries (98 names) to 81 (69 names); with the names added below
  and the three that move out, 88 (74) at 0.3.0. No source imports a removed name from a
  package.
- **`QuotaPolicy`'s `reset_header`, with the reset header's three formats** (the family
  review's C6, a slimmer `QuotaPolicy`; ADR-0015, amendment 2026-10-27; no source sets
  it, and api.data.gov sends no reset header): delay-seconds, epoch seconds and an
  HTTP-date are no longer read. A spent quota is back after a 429's `Retry-After`, the
  seconds `spent` names, or `window`, each cut to `window`.
- **`QuotaPolicy.mark_spent`** (the family review's C6; no caller): `spent=` stays, for
  an upstream that answers a spent limit with something other than a 429.
- **The per-config cap and the hook check of `QuotaPolicy.install`** (the family
  review's C6): `install` no longer binds the pause to each config's `retry.backoff_max`
  through a hook of its own, nor refuses with `ValueError` a config that has a
  `before_request` or `observe` hook of its own; `pause_cap=None` and the 30 s of a
  `before_request` called directly go with them (Changed, breaking, below).
- **The recorder's substring credential pattern** (the family review's C10, one
  redaction rule; ADR-0005 and ADR-0019, amendments 2026-10-27; found in the Eurostat
  design round, ADR-0019's context: its SDMX series `key` would have been redacted):
  `scrub_params`, `scrub_url` and every recording no longer redact a query parameter
  whose name merely contains `key`, `pass`, `auth`, `sig`, `cred`, `token` or `secret`
  (`keyword`, `passport`, `author`, `design`); they read the whole-word rule of
  `xippios.core.redaction` (Changed, breaking, below).
- **`is_credential_key` and `redact_credentials` leave `xippios.core.models`** (the
  family review's C10; ADR-0023, decision 5; no consumer): the rule's functions live in
  `xippios.core.redaction`, as `is_credential_name` and `redact_credentials`.
  `xippios.core.models.REDACTED` stays.
- **`render_str_enums` and `render_int_enums`, with the renderers' ruff layout** (the
  family review's C7, a renderer that leaves the layout to ruff; ADR-0008, amendment
  2026-10-27; ADR-0023, decision 5; found by sdk-comtrade and by sdk-template):
  `render_enums` (Added, below) replaces both. The quote choice, the parenthesised and
  split long values, `__all__` sorted as RUF022 sorts it, the wrapped docstrings and the
  refusal of a member name too long for a line go: the refresh script's `ruff format`
  and `ruff check --fix` do that work. Every source re-renders `enums.py` at its
  adoption through the template's script.
- **The testing plugin's patches of httpx's transports** (the family review's C11, the
  network guard on the connection pools only; ADR-0013, amendment 2026-10-27):
  `httpx.HTTPTransport.handle_request` and
  `httpx.AsyncHTTPTransport.handle_async_request` are no longer patched (Changed,
  below).
- **`Tenants` and `list_task` move to sdk-cashctrl** (the family review's C8, the
  multi-tenant pieces with one consumer out of core; ADR-0024, superseding ADR-0014's
  decisions 1 to 4, 6 and 11; Johannes's decision of 2026-10-25 that sdk-cashctrl stands
  alone; found by sdk-cashctrl): `xippios.core.tenants` is deleted and `Tenants` leaves
  `xippios.core`'s export list. The last commit that holds the code is
  `cb8ecdf379c04522e5f1dcd91ea5e8bdfa1fb3ff` on `main`, named in `docs/handover.md`'s
  "Adopting core 0.3.0" section:
  `git show cb8ecdf379c04522e5f1dcd91ea5e8bdfa1fb3ff:src/xippios/core/tenants.py`,
  tested in `tests/test_tenants.py`. `ResultMeta.tenant` stays.
- **`TenantLock` moves to sdk-cashctrl** (the family review's C8; ADR-0024, superseding
  ADR-0014's decision 7; found by sdk-cashctrl): `build_server` and `register_tasks`
  lose `tenant_lock=`, and the lock's middleware, the refusal of a tenant parameter with
  a default on a locked server, the instructions sentence and the narrowing of a
  `list_task` tool go with it. At that commit: `src/xippios/core/mcp/server.py`
  (`TenantLock`, `_lock_middleware`, `_check_lock`, `_defaulted`, `_declares`,
  `_refusal`, `_lock_sentence`, `_only_the_locked_tenant`, the `narrow` argument of
  `_as_tool`), tested in `tests/mcp/test_lock.py`. `TenantLock` leaves
  `xippios.core.mcp`'s export list. The `confirm` check, `is_write_server`, `main`'s
  loopback rule and option hooks, and `mcp_call` and `mcp_call_text` stay.
- **`assert_write_tools` moves to sdk-cashctrl** (the family review's C8; ADR-0024; the
  write checks found by sdk-cashctrl): with `_tool_names` and `_serves`, at that commit
  in `src/xippios/core/testing/adapters.py`, tested in `tests/testing/test_adapters.py`;
  it leaves `xippios.core.testing`'s export list, and the family check's write-server
  test, which called it, goes (Changed, below).
- **`Scrub(host=...)`, `Scrub(rewrite=...)`, the percent-encoded matching of secrets and
  the JSON-decoded verify move to sdk-cashctrl** (the family review's C9, the recorder's
  extras with one consumer out of core; ADR-0024; ADR-0023, decision 3 (b): a recorder's
  pre-write hooks are the source's; found by sdk-cashctrl): `host` with its checks and
  the placeholder it wrote into the URL, the headers and the bodies, `rewrite`,
  `_plain_or_encoded`, the host forms, `_json_strings` and `_strings`. At that commit:
  `src/xippios/core/testing/scrub.py`, tested in `tests/testing/test_scrub.py`,
  `tests/testing/test_fixtures.py` and `tests/testing/test_record_replay.py`. With the
  three names above, the five export lists hold 41 names in `xippios.core`, 18 in
  `xippios.core.client`, 7 in `xippios.core.mcp`, 3 in `xippios.core.http` and 19 in
  `xippios.core.testing`: 88 entries, 74 names.

### Changed (breaking)

- **`pause_cap` is the one bound of a quota pause** (the family review's C6; ADR-0010,
  decision 4, and ADR-0015, amended 2026-10-27): 30.0 by default, the default
  `backoff_max`, whether `before_request` runs as the hook or is called directly; a
  config's `retry.backoff_max` bounds the retries alone.
- **`QuotaPolicy.install(config)` sets the policy's own hooks** (the family review's
  C6): `dataclasses.replace(config, before_request=policy.before_request,
  observe=policy.observe)`, reading nothing else from the config. Hooks the config had
  are replaced; a source that needs hooks of its own as well composes them itself.
  Installing again changes nothing. Since the hook is `before_request` itself, a
  subclass's override is called through it; the testing plugin still turns off the pause
  step alone.
- **`key` is a credential only where a `QueryKeyAuth` sends it** (the family review's
  C10; ADR-0019, decision 6, amended 2026-10-27; found in the Eurostat design round,
  ADR-0019's context). The one rule of `xippios.core.redaction` names credentials by
  whole words between `_`, `-` or the ends: `api_key` (`apikey`, `api-key`), `token`,
  `secret`, `password`, `passwd`, `pwd`, `auth`, `authorization`, `sig`, `signature`,
  `credential`, `credentials`, and no bare `key`; `sig` and `pwd` are new, for
  pre-signed file links (an Azure SAS carries `sig=`). `QueryKeyAuth(param, ...)`
  registers `param` when it is built, a credential from then on in the whole process, in
  any letter case. USDA NASS's `QueryKeyAuth("key", ...)` keeps its `key` redacted;
  Eurostat, keyless, keeps its SDMX `key` as data; a `sort_key` is data everywhere. A
  process that imports both redacts `key` for both.
- **One rule for the envelope, the recorder and replay** (the family review's C10;
  ADR-0005, amended 2026-10-27): `ResultMeta.request`, the recorder's scrub,
  `sent_urls`, `sent_query`, `recorded_query` and `mount_fixture` read
  `xippios.core.redaction`; `scrub_params`, `scrub_url` and `scrub_headers` move there
  (the header list unchanged) and stay importable from `xippios.core.testing.scrub`;
  `models.REDACTED`, `testing.REDACTED` and `redaction.REDACTED` are one object.
  `recorded_query` reads the recorded URL through `scrub_url` again, and `match_params`
  naming a credential is refused by name ("names a credential, which a fixture holds as
  REDACTED") before its value is looked at.
- **`ResultMeta` refuses a field it does not define** (ADR-0012, amendment 2026-10-27;
  found by sdk-cashctrl): `extra="forbid"`, so a misspelt `totl=3` raises pydantic's
  `ValidationError` ("Extra inputs are not permitted") instead of losing the count
  without a word. The model is otherwise as it was, not frozen.
- **`meta.request` omits a parameter left `None`** (ADR-0022, rule 3; found by
  sdk-usda-psd): `ResultMeta` drops a top-level `None` at construction, before the
  credential rule, so a task passes its parameters as they are and a credential left
  `None` is not recorded as sent; a `None` inside a nested mapping is kept as given.
- **Parse failures print no payload** (conventions §5: errors never leak tracebacks;
  found by sdk-cashctrl in a live test's traceback): `parse`, `UpstreamModel.project`,
  `load_table`, `PackagedList.load`, `decode_json`, `decode_text` and `decode_csv` build
  their `ValidationError` and raise it `from None` through a private helper whose frame
  holds the error alone. The text folds in the cause's location, error type and message
  (`example get_thing: 1 validation error(s); first at 1.value (float_parsing): Input
  should be a valid number, ...`), json's message and position, the decoder's reason or
  the csv module's message, never an input value; the payload stays on `raw`, and the
  error's `repr` is its message. So neither pydantic's chained error, whose text quoted
  every failing value, nor the raising frame's arguments reach a printed traceback:
  under pytest's default `--tb=auto` the function that holds the payload is a middle
  entry, printed short. `project`, `load_table` and `PackagedList.load` raised
  pydantic's own `ValidationError` before and raise the taxonomy's now. The template's
  `--tb=short` on the live run stays as a second guard.
- **Core's recording verify is plain** (the family review's C9; Johannes's decision of
  2026-10-27; ADR-0024, decision 3; ADR-0005, amended 2026-10-27): `Scrub(secrets=...)`
  replaces each value as given, the longest first, in the letter case given, and before
  anything is kept or written the verify searches the URL, every header value and both
  text bodies for each value as given. A hit refuses the exchange with "the scrubbed
  fixture still holds a secret value in the <location>; it is refused before anything is
  written", the location `request URL` (it read `url`), `request header '<name>'`,
  `response header '<name>'`, `request body` or `response body`, never the value. A
  value percent-encoded or behind a JSON escape is no longer found by core, and header
  names are scrubbed but no longer searched.
- **The binary-body refusal is neutral** (ADR-0024, decision 5; found by sdk-cashctrl):
  "a binary body cannot be scrubbed; the recording is refused unless
  Scrub(allow_binary=True) stores it base64, flagged", which no longer tells every
  caller to pass the flag.
- **Arguments a tool's schema refuses are answered in conventions §8's form** (ADR-0014,
  amendment 2026-10-27; found by sdk-usda-esr): `register_tasks`, and `build_server`
  through it, installs one middleware per server that validates a call's arguments with
  the argument model the `mcp` SDK builds for the tool and answers a refusal before the
  tool runs as `error: InvalidRequestError: <argument>: <message>`, the first error with
  the count when there are several. The SDK answered an MCP error, `Error executing tool
  ...` with pydantic's text, its URL and the input value. The SDK runs
  `server.middleware` outermost-first, so a source's own middleware appended later runs
  inside the check, and one placed ahead of it in the list runs first; task errors keep
  their path. A family invariant (ADR-0023, decision 3 (a)).
- **A capped list says where to resume** (ADR-0016, amendment 2026-10-27; found by
  sdk-cashctrl): `cap_result` ends the note of a cut list whose `meta.request` records
  an integer `start`, an offset-paged task's, with `; resume with start=<start +
  shown>`; every other note is unchanged.

### Added

- **`BODY_LIMIT`, `error_from_response` and `parse_retry_after` exported from
  `xippios.core`** (the family review's C5; ADR-0023, decision 5: a name keeps or gains
  its export when a consumer imports it): sdk-cashctrl imports the first two from
  `xippios.core.errors`, and sdk-usda-psd, then sdk-usda-esr and sdk-usda-gats, the
  third. The module path keeps working.
- **`xippios.core.data_gov`, the api.data.gov gateway module** (the family review's C14,
  one module for the gateway three sources copied; ADR-0009, amendment 2026-10-27;
  ADR-0023; found by sdk-usda-psd and by sdk-usda-gats). `Gateway(source)` gives `auth`,
  a `HeaderKeyAuth` on `X-Api-Key` from `DATA_GOV_API_KEY` with the source's slug for
  its `ConfigError`; `classify(response)`, the gateway's `API_KEY_*` answer to a 401 or
  403 as `AuthError`, its 429 as `RateLimitError` and its `NOT_FOUND` 404 as
  `NotFoundError`, in the source's name with the gateway's URL written `<host>`, and
  `None` for every other answer; and `install(config)`, the hooks of `Gateway.policy`,
  one `QuotaPolicy` per process on `x-ratelimit-limit` and `x-ratelimit-remaining` with
  a one-hour window, which every source in the process shares. The policy's refusal
  before sending speaks for `api.data.gov` and names the variable. `API_KEY_ENV`,
  `KEY_HEADER`, `WINDOW`, `LIMIT_HEADER` and `REMAINING_HEADER` come with it. Consumers:
  sdk-usda-psd, sdk-usda-esr and sdk-usda-gats, which carry the same code as copies
  today, and the template's api.data.gov gateway answer of v0.3.0. Imported from its
  module; `xippios.core` does not re-export it.
- **`AsyncClient.download(url, dest, *, auth=)` and `Downloaded`** (the family review's
  C15, bulk downloads and non-JSON payloads; ADR-0019, decision 1; found by
  sdk-usda-nass): a GET through the client's pool, streamed to a temporary file beside
  `dest` and renamed when complete, removed on any failure, never cached and never held
  in memory. `before_request`, the limiter, `observe` and `classify` (both see a
  success's status and headers only; its body goes to the file unread) and the retry
  rule of ADR-0011 apply as for `get()`, a retry restarting the file; an error answer is
  read up to `BODY_LIMIT` bytes and raised through the taxonomy; a 1xx or 3xx raises
  `UpstreamError`, since redirects are not followed; a `dest` that is a directory, or
  whose directory does not exist, is refused with `ValueError` before anything is sent.
  `Downloaded` carries `path`, `bytes`, `content_type`, `filename` (from
  `Content-Disposition`), `etag`, `last_modified` (the header's text) and
  `retrieved_at`; exported from `xippios.core` and `xippios.core.client`. Consumers,
  named by ADR-0019: sdk-usda-esmis, sdk-usda-wasde, sdk-usda-nass's bulk datasets,
  sdk-eurostat and sdk-faostat.
- **`decode_text` and `decode_csv`** (the family review's C15; ADR-0019, decision 2,
  amended 2026-10-27; found by sdk-usda-nass), exported from `xippios.core.client`
  beside `decode_json`: the text in the `Content-Type` charset, UTF-8 by default, a byte
  order mark stripped; and `decode_csv(data, *, delimiter=",", source=None)`,
  `csv.DictReader` rows from a downloaded file (a `Path` or `str`) or a response,
  headers as upstream prints them, a generator that reads a file row by row and closes
  it when it ends.
- **`ClientConfig.cache_max_bytes`** (the family review's C15; ADR-0019, decision 3;
  found by sdk-usda-nass): 8 MiB by default; a larger body is returned and not stored; a
  value below 1 is refused.
- **`BULK_TASKS`** (the family review's C15; ADR-0019, decision 4; found by
  sdk-usda-nass): `register_tasks` and `router_from_tasks` skip a task whose defining
  module names it in `BULK_TASKS`, so the rendered adapters may pass `tasks.__all__`
  whole, and the family check's "`tasks.__all__` minus `BULK_TASKS`" holds for them; a
  cap in `caps` for a bulk task is refused as naming no task, and the refusal now says
  that a task in `BULK_TASKS` is no tool.
- **The recorder's `max_bytes=`** on `record`, `record_sync` and `fixture_from_response`
  (the family review's C15; ADR-0019, decision 5, amended 2026-10-27; found by
  sdk-usda-gats, and the family's finding that a cut-off JSON object, a JSON-stat cube,
  does not decode on replay): a JSON array is cut at an element boundary of its original
  text, its numbers and spacing as upstream wrote them; a text is cut at a UTF-8
  character boundary, never inside a secret value; a JSON object, a body declared JSON
  that does not parse, an array whose first element alone does not fit, a cut that keeps
  nothing, XML, ZIP, XLSX, gzip, XLS and a body that is not UTF-8 text are refused with
  the reason. `max_bytes` bounds the body, not the fixture file, which escapes the body
  as a JSON string. A cut response is marked `truncated` with `original_bytes`, `sha256`
  (of the whole body, before the scrub) and, for an array, `original_count`, new
  optional fields of `FixtureResponse`; a fixture without a cut is written without them,
  so every existing fixture loads and re-records unchanged. Replay serves the body as
  recorded.
- **`xippios.core.redaction`** (the family review's C10; ADR-0019, decision 6; ADR-0023,
  decision 3 (b), credential redaction; found in the Eurostat design round): the one
  `REDACTED`, `is_credential_name`, `register_credential_name`, `redact_credentials` and
  the three `scrub_*` functions, at the bottom of the package. Imported from its module;
  not re-exported.
- **`ResultMeta.published_at_naive`** (ADR-0022, rule 2; found by sdk-usda-gats): a
  naive `published_at`, a release time upstream printed without a zone (FAS:
  `2026-10-06T08:00:00`), is kept as given with the flag set; without the flag it is
  refused as before, and the flag with an aware `published_at` or with none is refused
  too. The HTTP envelope and the MCP text carry it. A family invariant (ADR-0023,
  decision 3 (a)); sdk-usda-esr and sdk-usda-gats fill it at adoption.
- **`PackagedList`** (the family review's C13, one packaged-list class for the sources'
  copies; ADR-0022, rule 1 and amendment 2026-10-27; found by sdk-usda-psd, by
  sdk-usda-esr in the template's scaffold, and by sdk-usda-gats), in
  `xippios.core.reference` and exported from `xippios.core`: one frozen model,
  `PackagedList(param, endpoint, fetched, records)` with an optional free-text `note`,
  for a list fetched from one upstream operation, upstream's records under upstream's
  field names, a list of values being records of one field named by the upstream
  parameter; any other key of a file is refused. `PackagedList.load(package, name)`
  reads `reference/<name>.json` through `load_json` (`name` with or without `.json`);
  `.meta(source, *, request, vintage, published_at, published_at_naive)` builds rule 1's
  `ResultMeta` (`endpoint` the list's operation, `retrieved_at` its `fetched`, `vintage`
  only what the caller passes, `total` `None`); `.parse(model, *, source)` validates the
  records through `parse`; `.write(path)` writes the file (`{"param", "endpoint",
  "fetched", "records"}` and `note` when it is set, indented, non-ASCII text kept,
  `fetched` to the second as `...Z`) for the refresh scripts. Consumers: sdk-usda-psd,
  sdk-usda-esr and sdk-usda-gats, which carry copies, sdk-usda-nass and sdk-comtrade,
  whose value files and tables it reads after their adoption, and the template's refresh
  script.
- **`matches` and `closest`** (the family review's C13; found by sdk-usda-psd and
  sdk-usda-gats), in `xippios.core.reference` and exported from `xippios.core`:
  `matches(search, *fields)`, the `search` filter of the `list_*` tasks (`None` matches
  everything; otherwise a case-folded substring test of each field that is not `None`,
  as text, never joined), and `closest(value, codes, *, n=3)`, sdk-usda-psd's two
  `difflib` passes, by code and then by name, at most `n` `(code, name)` pairs.
  Consumers: sdk-usda-psd, sdk-usda-esr, sdk-usda-gats and sdk-comtrade (`matches`);
  sdk-usda-psd and sdk-usda-gats, the latter behind its three-letter pass (`closest`;
  sdk-usda-esr's is integer-nearest and stays its own).
- **`UnknownCode`** (ADR-0022, amendment 2026-10-27; found by sdk-usda-gats), an
  `InvalidRequestError` in `xippios.core.errors`, exported from `xippios.core`:
  `UnknownCode(param, value, *, list_name, fetched, closest=(), hint=None, reason=None,
  source=None)` refuses a code a packaged list lacks with the copies' common message:
  the value, the parameter, the list and the day it was fetched, "Did you mean A (name),
  B (name)?" from `closest` unless `hint` is given, the `reason`, and that a code
  upstream added since needs a refresh (`/refresh-reference-data`). Attributes `param`,
  `value`, `list_name`, `fetched`, `closest`. No strategy protocol: a source passes the
  closest codes it found. Consumers: sdk-usda-psd, sdk-usda-esr and sdk-usda-gats.
- **`AsyncClient.get_answer(path, *, params, headers, auth)` and `Answer`** (ADR-0015,
  decision 5, amended 2026-10-27; found by sdk-usda-gats): the payload as `get_json`
  decodes it and `retrieved_at`, a cache hit's stored time from
  `xippios_cache_stored_at` as an aware UTC datetime, else the time the answer arrived.
  `Answer(payload, retrieved_at)` is a frozen dataclass, exported from `xippios.core`
  and `xippios.core.client`; `get_json` stays. Consumers: sdk-usda-gats's five cached
  wrappers and sdk-comtrade's cached `list_commodities`.
- **`UpstreamModel.dump_upstream()`** (ADR-0003; found by sdk-template): a record as
  `model_dump(mode="json")` under upstream's field names, the `serialization_alias`,
  else a string `validation_alias`, else the first choice of an `AliasChoices`, else the
  field name; a nested `UpstreamModel`, alone or in a list, likewise; a computed field,
  which is the package's, left out. Consumers: the refresh scripts of sdk-usda-psd,
  sdk-usda-esr, sdk-usda-gats and the template (`upstream_record`), and sdk-comtrade's
  tables (`_columns`).
- **`render_enums(lists, *, fetched, class_names=None, member_names=None,
  generator=...)`** (the family review's C7; ADR-0008, amendment 2026-10-27; found by
  sdk-template and, for the class docstrings, by sdk-usda-gats), in
  `xippios.core.reference`: one module of `StrEnum` and `IntEnum` classes, the kind
  inferred per list, a list of strings or of `(id, name)` pairs as `id_name_pairs`
  builds them; `fetched` one date for the module or one per list; each class docstring
  one line, "Values of ``<key>`` (fetched <date>).", which an MCP tool's input schema
  shows the agent. The output is plain ASCII: values as `ascii()` writes them, one
  member per line, `__all__` in the order of the lists, `# noqa: E501` on a line over
  100 columns, `# noqa: E741` on a member named `I`, `O` or `l`. Refused with
  `ValueError`: an empty list or one that mixes kinds (the message names what it found,
  by type); a key, class name, date or generator text that is not printable ASCII; a
  class name over 84 characters, named `IntEnum` or `StrEnum`, or shared by two lists; a
  repeated id; a member name with nothing to derive it from, or one that collides or an
  enum cannot take; and a key of `fetched`, `class_names` or `member_names` that `lists`
  does not hold. Consumers: every source, through the template's refresh script
  (ADR-0023, decision 1).
- **Every `MemoryCache` cleared around each offline test** (ADR-0013, amendment
  2026-10-27; found by sdk-usda-gats; sdk-comtrade carries the same fixture): a
  `MemoryCache` adds itself to a module-level weak set when it is built, and the
  plugin's autouse fixture clears every registered cache before and after each test not
  marked `live`, next to the quota reset. A `CacheBackend` of the source's own is not
  cleared; the `MemoryCache`s one holds are.
- **The quota a live run left** (ADR-0013, amendment 2026-10-27; found by sdk-usda-esr):
  after each `live` test that ran the plugin keeps every quota policy's source and
  `snapshot().describe()`, and the terminal summary prints one line per policy with a
  reading, `quota after the live run: <source>: <describe()>`: times, counts and the
  source, never a key, a host or a query.

### Changed

- **The api.data.gov 429's wait comes from the quota snapshot** (the family review's
  C14, the gateway module; found by sdk-usda-psd): the gateway's `classify` counts to
  `Gateway.policy.snapshot()`'s `resumes_at` on the policy's clock, since `observe` ran
  before it, instead of restating "`Retry-After`, else the window" as the three copies
  did; no `QuotaPolicy.wait_for` is added. Its message names the gateway's allowance,
  that every package using the key shares it, and the quota as the snapshot reports it,
  or the wait in seconds where no snapshot shows it spent, and no longer says what was
  retried: the retry loop's bound decides that.
- **`ResultCap` is defined in `xippios.core.models` and exported from `xippios.core`**
  (the family review's C5; the per-tool cap of ADR-0016; found by sdk-usda-psd): a
  source's `tasks.py` declares its `MCP_CAPS` without the `mcp` extra and without the
  `ImportError` guard around the import. `xippios.core.mcp` keeps re-exporting it, and
  `cap_result` stays there.
- **A packaged answer's `retrieved_at` is the list's fetch time, read from `fetched`**
  (ADR-0022, rule 1 and amendment 2026-10-27; found by sdk-usda-psd):
  `PackagedList.fetched` is a timezone-aware UTC time, and a file whose `fetched` is a
  bare date, every packaged file so far, reads as 00:00 UTC of that day, the start of
  the day the refresh scripts truncated the time to; a source's next refresh writes the
  full time. The sources answered with the time of the call and put the fetch date into
  `vintage`, which now holds an upstream release identifier only.
- **The network guard sits on httpcore's connection pools only** (the family review's
  C11; ADR-0013, amendment 2026-10-27): `httpcore.ConnectionPool.handle_request` and
  `httpcore.AsyncConnectionPool.handle_async_request`, which every default httpx
  transport sends through, proxies included. The refusal, its message and its edges are
  unchanged: respx answers a mocked request, a route that passes through meets the
  refusal, and a transport a test passes itself bypasses it. The plugin's docstrings
  name the decision of ADR-0013 they implement instead of restating it, and the
  `rate_limited` marker's text names the quota pause it keeps as well.
- **The family check has ten tests** (the family review's C8; Johannes's decision of
  2026-10-27; ADR-0024): `test_family_write_server_serves_the_write_tasks` is gone, and
  a source's write server is its own to test. The write tasks of `tasks_write` stay in
  `test_family_tasks_return_results`, `test_family_tasks_carry_agent_docstrings` and the
  README status table.
- **`.claude/settings.json`** (ADR-0018, amendment (e); found by sdk-template, which
  copies the file verbatim): `gh pr merge --auto` is allowed and `gh pr merge` is no
  longer denied, as in the workspace root's settings. A deny shadows every allow, so the
  session's one merge action, enabling auto-merge (ADR-0018, amendment (e)), was refused
  here.
- **`gates.yml` calls the gates repository under its new name `xippios/sdk-gates`**
  (ADR-0018, amendment (e): the merge classes it calls for; the repository was renamed
  from `.github` on 2026-10-27).

### Documentation

- **ADR-0002, amendment 2026-10-27**: `pydantic-settings` and `xippios.core.config` are
  gone, keys are read by the `EnvKeyAuth` helpers, and the sync facade is
  `xippios.core.sync`.
- **ADR-0015, amended 2026-10-27**: the sync `Client`, `UseClientDefault` and `derive`
  leave decisions 2 and 4 and the consequences; `QuotaSnapshot` is importable from
  `xippios.core.client.quota`. **ADR-0004** and **ADR-0009** get a line each for the
  deleted `config` module and `resolve_api_key`, and **ADR-0012** one for the
  paginators, of which `paginate_offset` remains.
- **Conventions 1.16**: §7 reads the environment through the `EnvKeyAuth` helpers.
- **ADR-0009, ADR-0010 and ADR-0015, amended 2026-10-27**: the gateway module as the
  code side of one key per issuer; the quota pause bounded by `pause_cap`; the removals
  of the family review's C6, `install`'s contract and the 429's wait read from the
  snapshot. **ADR-0016** gets a dated line: a subclass's override of `before_request` is
  called through the hook `install` sets.
- **Conventions 1.17**: §6 bounds the quota pause by the policy's `pause_cap` and says
  that `install` replaces the config's hooks; §7 names `xippios.core.data_gov` for the
  sources behind api.data.gov.
- **ADR-0019, amendment 2026-10-27**: decision 1's `auth=` default is the client's own
  credentials, and what differs from `get()` (the hooks see a success's headers only, a
  1xx or 3xx raises, `dest` refused before sending); decision 2's `decode_csv(data,
  ...)`; decision 5's one `max_bytes=` for texts and arrays, the cut at element
  boundaries, the JSON-object refusal and the XML reason ("a cut-off XML document is not
  well-formed"); decision 6's mechanism and the words `sig` and `pwd`. **ADR-0005** (the
  list without a bare `key`, no second pattern for fixtures), **ADR-0013** (the guard
  covers `download`; replay of a cut body) and **ADR-0004** (`redaction` and `_tasks` at
  the bottom, `client/download.py`) get a dated line each.
- **Conventions 1.18**: §4 states the one rule, every word of it, and when `key` is a
  credential; §6 that a download's hooks see a success's headers only, that a 1xx or 3xx
  raises, and `decode_csv`'s signature; §10 the scrub's rule, the JSON-object refusal,
  the XML reason, the cut at element boundaries, `original_count`, and that `max_bytes`
  bounds the body, not the file.
- **ADR-0022, amendment 2026-10-27**: the five decisions on the code (the `fetched` time
  and its bare-date reading; one `PackagedList` with value lists as one-field records
  and a URL path as `endpoint`; the helpers; `get_answer`; frozen series), the flag's
  refusals, the order of the `None` rule and the credential rule, and three more from
  the review of the code: the period series, found by sdk-usda-gats (the ceiling is the
  most periods one call fetches; an unreleased period is skipped where upstream's empty
  answer can be told from data, else the range is refused), its refusal as
  `NotFoundError` naming the latest released period, and the packaged file's optional
  `note` with every other key refused. **ADR-0015** (decision 5's `get_answer`),
  **ADR-0012** (`ResultMeta` refuses unknown fields) and **ADR-0004** (`reference` above
  `models`) get a dated line each.
- **Conventions 1.19**: §3 the packaged-list file, `reference/<name>.json` with its
  optional `note`; §4 the refusal of unknown fields, `get_answer` for a hit's
  `retrieved_at`, the flag's refusals, `PackagedList`'s methods and the bare-date
  reading, `matches`, the frozen series and the period series (both found by
  sdk-usda-gats); §5 `UnknownCode`, in the taxonomy tree under `InvalidRequestError`; §6
  `get_answer`. The preamble lists these among the rules that bind a source from its
  0.3.0 adoption.
- **ADR-0008, amended 2026-10-27**: `render_enums` replaces the two renderers, the plain
  output and the refresh script's ruff step replace the amendment of 2026-10-24's
  layout. **ADR-0013** (the guard on the pools, the cache clearing, the live summary),
  **ADR-0014** (the argument middleware), **ADR-0016** (the resume hint) and
  **ADR-0018** (amendment (f), the workflow hardening) get a dated line each.
- **Conventions 1.20**: §3 `render_enums` and the module committed as formatted; §8 what
  an enum's class docstring holds (found by sdk-usda-gats), the resume hint and refused
  arguments as `InvalidRequestError` text; §10 the guard on the pools, the cache
  clearing and the live summary; §13 the workflow hardening (the family's own finding):
  actions pinned by SHA, no persisted credentials but the `tag` job's, least
  permissions, no `secrets: inherit`, the gates called at `@main`; §15 item 6 re-renders
  through the template's script. The header binds the renderer rule from the 0.3.0
  adoption.
- `publish.yml`'s `tag` job says in a comment that its checkout keeps its credentials,
  since it pushes the tag with the token (conventions §13; ADR-0018, amendment (f)).
- The definition of done's adoption line and its copy in
  `.github/PULL_REQUEST_TEMPLATE.md`: generated enum files are committed as formatted,
  after the refresh script's `ruff format && ruff check --fix`, as conventions §15 item
  6 says (ADR-0008, amendment 2026-10-27).
- **ADR-0024**: sdk-cashctrl stands alone; tenants, the tenant lock,
  `assert_write_tools` and the recorder's host placeholder, encoded matching, JSON
  verify and `rewrite` leave core, while `ResultMeta.tenant` (a family invariant,
  ADR-0023, decision 3 (a)), the `confirm` check and the loopback rule (conventions §8,
  C8) and the plain verify (secret scrubbing, decision 3 (b)) stay. **ADR-0014** is
  superseded in part (decisions 1 to 4, 6, 7 and 11, and two consequences: the
  template's `multi_tenant` question and `tests/mcp/test_lock.py` as the middleware
  API's guard; 5, 8, 9 and 10 stand); **ADR-0005** (the verify's scope), **ADR-0013**
  (the placeholder host, the verify's forms and the family check's write-server test),
  **ADR-0017** (`rewrite`), **ADR-0019** (the text cut spares secrets only) and
  **ADR-0023** (which of "the write checks" left) get a dated line each. The template's
  `multi_tenant` question ADR-0014 announced (asked for by sdk-cashctrl) is not built.
- **Conventions 1.21**: §1 names a multi-tenant source's key variables as its own
  scheme; §3 makes the rewrite by key the source's recorder step; §7 has a multi-tenant
  source carry its tenant registry and keep `ResultMeta.tenant`; §8 loses the tenant
  list and the lock and keeps the write server's rules; §10 loses the placeholder host
  and the JSON-aware verify, keeps the plain verify and `allow_binary`, and the family
  check no longer names the write server.

### Hand-apply for sources

What a source's adoption of 0.3.0 changes by hand because of the changes above, per
source: every source first, then each by name. Of the names this release deletes, the
sources import the two renderers, in their refresh scripts; sdk-cashctrl imports the
names that move to it. The tests of the api.data.gov sources read a deleted attribute
and texts that change, and every source's tests meet the narrower credential rule.
`docs/handover.md`, "Adopting core 0.3.0", walks the same items through conventions §15.

#### Every source

- `tests/` — a test that expected a name without a credential word redacted (a
  whole-word `key` its own `QueryKeyAuth` does not send, `sort_key`, or a substring
  match such as `keyword` or `author`), in `meta.request`, `sent_urls`, `sent_query` or
  a newly recorded fixture, now sees the value → assert the value; a fixture recorded
  with the substring rule keeps `REDACTED` for such a name, so a `sent_query(route) ==
  recorded_query(fixture)` comparison differs on it until the fixture is re-recorded; a
  test that matched the text "was recorded as REDACTED" for a credential named in
  `match_params` → "names a credential"; a parameter whose name has the whole word `sig`
  or `pwd` now reads `REDACTED` — one redaction rule (C10).
- `tests/` — a `ResultMeta(...)` given a field it does not define now raises: name the
  field right — ADR-0012, amendment 2026-10-27.
- `tests/` — a test that asserted the SDK's answer to an argument the schema refuses
  (`Error executing tool ...`, `is_error`, `mcp_call_text` failing) → the text `error:
  InvalidRequestError: <argument>: <message>` through `mcp_call_text`; `mcp_call` still
  raises `AssertionError` on it — ADR-0014, amendment 2026-10-27.
- `tests/` — a test that matched `parse`'s text "first at <loc>: <msg>" → "first at
  <loc> (<type>): <msg>"; one that read pydantic's error from `__cause__` finds `None`;
  one that expected pydantic's `ValidationError` from `load_table`, `project` or
  `PackagedList.load` expects `xippios.core.errors.ValidationError` — parse failures
  print no payload.
- `scripts/refresh_reference.py` (every source with a generated `enums.py`; the template
  renders it in v0.3.0) — `render_str_enums(...)` and `render_int_enums(...)` → one
  `render_enums(lists, fetched=..., ...)` call, value lists and id lists in one mapping,
  `fetched` one date or one per list, then `ruff format` and `ruff check --fix` on
  `enums.py`, which is re-rendered and committed as formatted — the renderer (C7),
  ADR-0008, amendment 2026-10-27.
- `src/xippios/<pkg>/tasks.py` of a source with a bulk task — `BULK_TASKS =
  frozenset({...})` beside `MCP_CAPS`; `mcp.py` and `http.py` may pass `tasks.__all__`
  whole. Template v0.3.0 renders the `BULK_TASKS = frozenset()` scaffold — bulk
  downloads (C15), ADR-0019, decision 4.
- A source that caches an answer over 8 MiB (none known) — raise
  `ClientConfig(cache_max_bytes=...)` and say why in `CLAUDE.md` — ADR-0019, decision 3.
- The source's own workflows (a `siblings.yml`, a `live.yml` of its own) — checked
  against conventions §13's hardening — ADR-0018, amendment (f).

#### sdk-usda-nass

- `src/xippios/usda/nass/tasks.py` — the `ImportError`-guarded `from xippios.core.mcp
  import ResultCap` → an unguarded `from xippios.core import ResultCap`, and the comment
  that names the `mcp` extra goes — `ResultCap` lives in `xippios.core.models`.
- `src/xippios/usda/nass/tasks.py` and its `reference/*.json` value files — converted,
  without network, to packaged-list files (`{"param", "endpoint", "fetched", "records"}`
  and an optional `note`, a value list as records of one field named by the parameter,
  `fetched` kept as the date it is), `endpoint` the upstream operation,
  `get_param_values`, where nass wrote "reference"; any other key is refused, so nass
  writes its `derived_from` into `note` as text, and its two lists derived from
  `api_GET` records, `condition_categories` and `progress_stages`, keep `param:
  "unit_desc"` and `endpoint: "api_GET"` in files of their own names, which
  `PackagedList.load(package, name)` takes. The list tasks read the files with
  `PackagedList.load` and still return strings — ADR-0022, rule 1 and amendment (2) and
  (8).
- `src/xippios/usda/nass/` — nothing for the credential rule: its `QueryKeyAuth("key",
  ...)` registers `key`, so `meta.request`, `sent_urls`, `sent_query`, `recorded_query`
  and every recording keep `key=REDACTED` — C10.

#### sdk-comtrade

- `src/xippios/comtrade/tasks.py` — `_packaged_meta` and `_matches` →
  `packaged.meta(SOURCE, request=...)` and `matches`; `meta.vintage` becomes `None` and
  `meta.retrieved_at` the list's `fetched`, so the list tasks' docstrings that say
  "``meta.vintage`` is the day the package fetched the list, ``meta.retrieved_at`` when
  this task answered" and the tests that assert it change — ADR-0022, rule 1.
- `src/xippios/comtrade/tasks.py`, its `reference/*.json` value files and its CSV tables
  with `reference/tables.json` — converted, without network, to packaged-list files as
  for sdk-usda-nass, `endpoint` the upstream operation,
  `files/v1/app/reference/<file>.json`, where comtrade wrote a file path; comtrade
  writes its `note` and its `exceptions` into `note` as text, and its `origin` becomes
  `endpoint`. The list tasks read the files with `PackagedList.load` and still return
  strings — ADR-0022, rule 1 and amendment (2) and (8).
- `src/xippios/comtrade/tasks.py` — the cached `list_commodities` reads its answer with
  `client.get_answer(...)` for `retrieved_at` instead of `get()` and `decode_json()` —
  ADR-0015, decision 5, amended 2026-10-27.
- `scripts/refresh_reference.py` — `_columns` and `_write_table` →
  `PackagedList(param=..., endpoint=..., fetched=..., records=...).write(path)`, the
  records under upstream's names by `record.dump_upstream()`, `fetched` =
  `datetime.now(UTC)` to the second; `render_enums` takes the fetch day as text
  (`f"{fetched:%Y-%m-%d}"`) — `dump_upstream`, `PackagedList.write`.
- `scripts/refresh_reference.py` and `.claude/commands/refresh-reference-data.md` — the
  per-class rewrite of each docstring with its list's date → `fetched={name: date,
  ...}`; its notes leave the class docstrings, which reach the agent, for the packaged
  list's `note` (`PackagedList(note=...)`); the command's ruff step and its note on the
  renderer's layout go, since the script runs ruff — C7, conventions §8.
- `tests/` — the snapshot count of packaged lists (38) → structure checks (each record
  carries the list's fields; `endpoint` and `fetched` set) — a list's size changes with
  every refresh, and the next one rewrites every file with the full `fetched` time.
- `tests/conftest.py` (`empty_reference_cache`) — deleted: the plugin clears every
  `MemoryCache` around each offline test — ADR-0013, amendment 2026-10-27.
- Its planned `QuotaPolicy(limit_header=None, remaining_header=None, window=86400,
  spent=...)` — nothing: `spent=` stays — C6.

#### sdk-usda-psd

- `src/xippios/usda/psd/tasks.py` — the `ImportError`-guarded `ResultCap` import → `from
  xippios.core import ResultCap`, as for sdk-usda-nass.
- `src/xippios/usda/psd/_client.py` — the gateway block (`API_KEY_ENV`, `policy =
  QuotaPolicy(...)`, `_URL`, `_gateway_error`, `_over_rate_limit`, the `API_KEY_*`, 429
  and `NOT_FOUND` branches of `classify`, `auth = HeaderKeyAuth(...)`) → `gateway =
  Gateway(SOURCE)` from `xippios.core.data_gov`: `classify` returns
  `gateway.classify(response)` when that is not `None` and keeps its own branches after
  it (psd's empty 404), `config = gateway.install(ClientConfig(...))`, `client =
  AsyncClient(config, auth=gateway.auth)`; where the package keeps the names
  `API_KEY_ENV`, `policy` and `auth`, they become `xippios.core.data_gov.API_KEY_ENV`,
  `Gateway.policy` and `gateway.auth`; the `parse_retry_after` import goes when nothing
  else uses it, and may otherwise come from `xippios.core`; the module docstring's
  "waiting within `RetryPolicy.backoff_max`" reads "waiting within the policy's
  `pause_cap`" — the gateway module replaces the copies (C14, ADR-0023), and the pause
  has one cap (C6).
- `tests/test_client.py` — the wiring test drops `policy.reset_header`, which is gone,
  and may assert `config.before_request == Gateway.policy.before_request` next to
  `config.observe == Gateway.policy.observe`; the assertion on "Nothing was retried"
  goes, since the message no longer speaks of retries; a `retry_after` read through the
  client is the snapshot's wait from now, so `== 3151.0` or `== 3600` becomes a bracket
  with `CLOCK_SLACK`, while `classify` called on its own still gives the exact wait; the
  policy's refusal before sending carries `source == "api.data.gov"`, not the slug, and
  starts "api.data.gov quota of the key in DATA_GOV_API_KEY spent" — C6, C14.
- `CLAUDE.md`, the rate-limit row — "within `RetryPolicy.backoff_max` (30 s by default)"
  → "within the policy's `pause_cap` (30 s by default)", and the gateway's key, answers
  and quota named as `xippios.core.data_gov`'s — ADR-0010, decision 4, amended
  2026-10-27.
- `src/xippios/usda/psd/params.py` — the `PackagedList` class and `packaged_values` →
  `PackagedList.load(PACKAGE, name)` from `xippios.core`; `_codes` reads
  `packaged.records` as before and keeps `packaged.fetched` (a datetime now, not ISO
  text); `_closest` → `closest(value, codes)` — C13, ADR-0023, decision 4.
- `src/xippios/usda/psd/errors.py` — `UnknownCode` → `xippios.core.UnknownCode`, with
  `reason=` and `source=SOURCE` at each raise (or a subclass that fills them in); the
  message reads "... in the packaged commodities list (fetched 2026-10-23). ..." and
  ends "If upstream added it since, the packaged list needs a refresh
  (/refresh-reference-data).", so a test that matched "in PSD's commodities list
  (packaged, fetched ...)" or "If PSD added the code since" matches the new text —
  ADR-0022, amendment 2026-10-27.
- `src/xippios/usda/psd/tasks.py` — `_packaged`, `_packaged_meta` and `_matches` →
  `packaged.parse(Model, source=SOURCE)`, `packaged.meta(SOURCE, request=...)` and
  `matches`; `meta.vintage` becomes `None` and `meta.retrieved_at` the list's `fetched`,
  so the list tasks' docstrings that say "``meta.vintage`` is the day the package
  fetched the list, ``meta.retrieved_at`` when this task answered" and the tests that
  assert it change — ADR-0022, rule 1.
- `src/xippios/usda/psd/tasks.py` — nothing for its `None` filters: `meta.request`
  leaves them out by itself; a test that asserted `{"search": None}` sees `{}` —
  ADR-0022, rule 3.
- `src/xippios/usda/psd/tasks.py`, `get_time_series` — nothing; its docstring already
  states its ceiling and that a market year answering PSD's empty 404 is skipped —
  ADR-0022, amendment (6), conventions §4.
- `scripts/refresh_reference.py` — `upstream_record(record)` → `record.dump_upstream()`;
  `write(...)` → `PackagedList(param=..., endpoint=..., fetched=...,
  records=...).write(path)`, `fetched` = `datetime.now(UTC)` to the second;
  `render_enums` takes the fetch day as text (`f"{fetched:%Y-%m-%d}"`); the refusal of a
  value list and an id list together and `--render-only`'s refusal of lists fetched on
  different days go — `dump_upstream`, `PackagedList.write`, C7.
- `tests/` — the snapshot count of packaged lists (42) → structure checks, as for
  sdk-comtrade.

#### sdk-cashctrl

sdk-cashctrl receives what leaves core, copied from the last commit that holds it,
`cb8ecdf379c04522e5f1dcd91ea5e8bdfa1fb3ff` on `main`:
`git show cb8ecdf379c04522e5f1dcd91ea5e8bdfa1fb3ff:<path>` (ADR-0024). No other source
imports a moved name.

- `src/xippios/cashctrl/_client.py` (the `Tenants` import, `TENANTS = Tenants(...)`,
  `client_for`) — `Tenants` → a module of its own copied from
  `src/xippios/core/tenants.py`; `client_for` keeps its shape. The copy keeps the
  replaced client dropped without closing until cashctrl decides otherwise — C8.
- `src/xippios/cashctrl/tasks.py` (the module docstring's
  `xippios.core.tenants.list_task`, `from xippios.core.tenants import list_task`,
  `list_organisations = list_task(...)`) → the copy's `list_task` — C8.
- `src/xippios/cashctrl/_cli.py`, `src/xippios/cashctrl/mcp.py`,
  `src/xippios/cashctrl/mcp_write.py` — `from xippios.core.mcp import TenantLock` and
  `build_server(..., tenant_lock=...)` → a lock of its own that is a wrapper binding
  `org` on its tools, no middleware, as the family review's C8 has it; ADR-0014's
  decision 7 no longer binds it. From `src/xippios/core/mcp/server.py` the wrapper keeps
  `TenantLock`'s validation of the parameter and the tenant, `_only_the_locked_tenant`
  for the organisation list, and the instructions sentence (`_lock_sentence`) reworded
  for a bound `org`; the middleware's functions (`_lock_middleware`, `_declares`,
  `_refusal`, `_check_lock`, `_defaulted`) have no part in it — C8.
- `tests/test_adapters.py`, which the update from template v0.2.0 deletes
  (`test_the_write_server_serves_write_tasks_only`) — the write-server test moves to a
  test file of cashctrl's own, such as `tests/test_tasks_write.py`, and calls the copy
  of `assert_write_tools`, from `src/xippios/core/testing/adapters.py`, with a check
  that `confirm` is the last parameter, instead of `from xippios.core.testing import
  assert_write_tools`. The family check no longer tests the write server; this test does
  — C8.
- `tests/test_org_lock.py` — follows the wrapper: a call names no other organisation
  than the one the server binds, so the refusal texts it asserts ("this server is locked
  to org=...; the call named another tenant", "...; the call did not name the tenant")
  and the instructions sentence it asserts change with the wrapper;
  `tests/test_registry.py` — against the package's own registry — C8.
- `scripts/record_fixture.py` — `scrub(key)`'s `Scrub(host=REPLAY_HOST, secrets=[...],
  rewrite=scrub_text, allow_binary=False)` → `Scrub(secrets=[...])`, and a step of the
  recorder's own on the `Fixture` that `fixture_from_response` returns, before its one
  write: the host placeholder, the percent-encoded matching and the JSON-decoded verify,
  copied from `src/xippios/core/testing/scrub.py`, and `scrub_text` over the URL, the
  header values and the bodies, so `scrub_request_url` folds into it;
  `redacted_a_secret`, which scrubs again with `Scrub(host=..., rewrite=...)`, compares
  through the same step; `main`'s prefix before core's binary-body refusal meets the new
  text — C9, ADR-0024, decision 4.
- `tests/test_record_fixture.py` — `test_a_key_the_scrub_cannot_reach_is_never_written`
  asserts that core's JSON verify refuses a key behind a JSON escape ("secret value"):
  core no longer decodes, so the recorder's own verify answers it, in its own words;
  `test_a_binary_body_is_refused` matches "binary body cannot be scrubbed" right after
  the recorder's reason → "a binary body cannot be scrubbed; the recording is refused
  unless Scrub(allow_binary=True) stores it base64, flagged";
  `test_nothing_unscrubbed_touches_disk` holds once the recorder replaces the host
  itself — C9.
- `CLAUDE.md` ("Organisations", "How to record a fixture") — the registry,
  `list_organisations` and the `--org` lock as the package's own; the recorder's
  `Scrub(secrets=[key, its basic-auth token])` with its own host, JSON and
  percent-encoded checks; core's verify searches plain values only — ADR-0024.
- `src/xippios/cashctrl/_client.py`, `src/xippios/cashctrl/api/_form.py`,
  `tests/test_errors.py` — `from xippios.core.errors import BODY_LIMIT,
  error_from_response` may become `from xippios.core import ...` — the names are
  exported now; the module path keeps working (C5).
- `src/xippios/cashctrl/_cli.py` — its module docstring names
  `xippios.core.mcp.quiet_request_logging`, which is importable from
  `xippios.core.mcp.server` only → name that path — docstring only, nothing breaks (C5).
- Where it imports `xippios.core.models.REDACTED` and `xippios.core.testing.REDACTED` —
  nothing: both keep working, one object — C10.
- A test that asserted a capped note of an offset-paged list task in full — the note
  ends `; resume with start=<n>` — ADR-0016, amendment 2026-10-27.
- Every task's `ResultMeta(tenant=org)` — nothing: `ResultMeta.tenant` stays — ADR-0024,
  decision 2.

#### sdk-usda-esr

- `src/xippios/usda/esr/tasks.py` — the `ResultCap` import, as for sdk-usda-nass.
- `src/xippios/usda/esr/_client.py` — the gateway block → `gateway = Gateway(SOURCE)`,
  as for sdk-usda-psd, `classify` keeping esr's 400 after `gateway.classify`;
  `parse_retry_after` and the module docstring as there — C14, C6.
- `tests/test_client.py` and `CLAUDE.md`'s rate-limit row — as for sdk-usda-psd — C6,
  C14.
- `src/xippios/usda/esr/params.py` — the `PackagedList` class and `packaged_values` →
  `PackagedList.load(PACKAGE, name)`, `_codes` as for sdk-usda-psd; esr keeps its
  integer-nearest `_closest` — C13, ADR-0023, decision 4.
- `src/xippios/usda/esr/errors.py` — `UnknownCode` → `xippios.core.UnknownCode`, as for
  sdk-usda-psd — ADR-0022, amendment 2026-10-27.
- `src/xippios/usda/esr/tasks.py` — `_packaged`, `_packaged_meta` and `_matches`, as for
  sdk-usda-psd — ADR-0022, rule 1.
- `src/xippios/usda/esr/tasks.py` — `published_at` from its naive release times with
  `published_at_naive=published_at is not None`, since the flag without a time is
  refused; `vintage` keeps the release text as upstream prints it — ADR-0022, rule 2.
- `scripts/refresh_reference.py` — `upstream_record(record)` → `record.dump_upstream()`;
  `render_enums` takes the fetch day as text; the refusal of a value list and an id list
  together and `--render-only`'s refusal of lists fetched on different days go —
  `dump_upstream`, C7.

#### sdk-usda-gats

- `src/xippios/usda/gats/tasks.py` — the `ResultCap` import, as for sdk-usda-nass.
- `src/xippios/usda/gats/_client.py` — the gateway block → `gateway = Gateway(SOURCE)`,
  as for sdk-usda-psd; `parse_retry_after` and the module docstring as there — C14, C6.
- `tests/test_client.py` and `CLAUDE.md`'s rate-limit row — as for sdk-usda-psd — C6,
  C14; the autouse cache-clearing fixture of `tests/test_client.py` — deleted: the
  plugin clears every `MemoryCache` around each offline test — ADR-0013, amendment
  2026-10-27.
- `tests/test_tasks.py`, the 429 test of `get_census_export_series` —
  `info.value.retry_after == 3151.0` is read through the client, so it becomes the
  snapshot's wait, a fraction under 3151: bracket it with `CLOCK_SLACK` — C14.
- `src/xippios/usda/gats/params.py` — the `PackagedList` class and `packaged_values` →
  `PackagedList.load(PACKAGE, name)`, `_codes` as for sdk-usda-psd; gats keeps its
  three-letter pass in front of `closest` and its `_nearest` and `_sharing_digits` —
  C13, ADR-0023, decision 4.
- `src/xippios/usda/gats/errors.py` — `UnknownCode` → `xippios.core.UnknownCode`, as for
  sdk-usda-psd; gats passes its example codes as `hint=` only when `closest` is empty,
  since a `hint` wins over `closest` — ADR-0022, amendment 2026-10-27.
- `src/xippios/usda/gats/tasks.py` — `_packaged`, `_packaged_meta` and `_matches`, as
  for sdk-usda-psd — ADR-0022, rule 1.
- `src/xippios/usda/gats/api/` — the five wrappers that return `(records, stored_at)` →
  `client.get_answer(path)`, its `retrieved_at` the task's `meta.retrieved_at` on a hit
  and a miss alike; `_client.stored_at` goes — ADR-0015, decision 5, amended 2026-10-27.
- `src/xippios/usda/gats/tasks.py` — `published_at` with `published_at_naive`, as for
  sdk-usda-esr — ADR-0022, rule 2.
- `src/xippios/usda/gats/tasks.py`, `get_census_export_series`,
  `get_census_import_series` and `get_census_reexport_series` — nothing: they already
  refuse a range with an unreleased month with `NotFoundError` naming the released
  months, and their docstrings say so — ADR-0022, amendment (6) and (7).
- `scripts/refresh_reference.py` — as for sdk-usda-esr — `dump_upstream`, C7.

## [0.2.1] - 2026-10-27

This patch release carries the release train, the family conformance check every source
runs, and the shared test helpers brought forward from 0.3.0; `gates.yml` ships switched
off. ADR-0019 to ADR-0023 and conventions 1.14 and 1.15 come as documentation; the code
of ADR-0019 and ADR-0022 ships in 0.3.0. As a patch, it keeps 0.2.0's compatibility
(conventions §12). A source adopts it in one adoption PR with `/adopt-release`, moving
its bound to `xippios-core~=0.2.1` (ADR-0018, amendment (c)); "Hand-apply for sources"
below lists what that PR changes by hand.

### Added

- **The release train** (conventions §12; ADR-0018, amendment (b); Johannes's decision
  of 2026-10-26): `publish.yml` keeps its name and runs on every push to `main` and on
  dispatch. Its `release-check` looks at a push that changed `pyproject.toml` or
  `CHANGELOG.md` (a new source's first release PR changes only the CHANGELOG, since the
  scaffold already says 0.1.0) and lets it through when the version in `pyproject.toml`
  has no tag and `CHANGELOG.md` has its `## [X.Y.Z] - ` heading; a changed
  `pyproject.toml` without that heading leaves a notice, anything else ends quietly.
  Then CI, the annotated tag `vX.Y.Z` on the merge commit with the CHANGELOG section as
  its message, the build checked against that tag, and the `pypi` environment that
  Johannes approves. A session never pushes a tag; sdk-usda-psd's v0.2.0 tag on the
  wrong commit, caught by the old workflow, was the case. `publish.yml` has no
  `concurrency` group, whose one pending run would lose a release run queued behind a
  run waiting at `pypi`. The workflow's header and `docs/handover.md` give the recovery
  path ("Re-run failed jobs" once the tag exists; a build that fails for good after the
  tag needs a patch release) and the race of two pushes to `main` close together (the
  second run's tag push fails red, or tags a later commit when the first run's `ci`
  failed; re-run the failed jobs of the run whose commit is the release, and if the
  other run already tagged a later commit, Johannes rejects its `pypi` deployment and
  the release is re-done as a patch; a release is not merged while another release run
  is waiting).
- **The family conformance check** (conventions §10; ADR-0013, amendment 2026-10-26;
  Johannes's decision of 2026-10-26), `xippios.core.testing.family`: what every source
  shares, tested once, collected with one line,
  `from xippios.core.testing.family import *  # noqa: F403`, in a template-rendered
  `tests/test_family.py`. Empty namespace levels, `py.typed`, `__version__`; `mcp.py`
  and `http.py` serve exactly `tasks.__all__` minus `BULK_TASKS`, the write server
  exactly `tasks_write.__all__`; every task synchronous (no `async_fn` required,
  conventions §6), returning `Result[T]`, with an agent docstring; the README status
  table, in the format of sdk-template's `README.md.jinja`, lists exactly the read and
  the write tasks; `.copier-answers.yml` names a template tag; `pyproject.toml` bounds
  `xippios-core` and its extras with `~=X.Y.Z`. The package under test is the ini option
  `xippios_package`, which the plugin registers, or the one `tasks.py` under
  `src/xippios/`. It replaces the three copies a review across the family counted in
  every source on 2026-10-25, `tests/test_layout.py`, `tests/test_adapters.py` and the
  structural part of `tests/test_tasks.py` (sdk-usda-psd, sdk-usda-nass, sdk-usda-esr,
  sdk-usda-gats, sdk-comtrade, sdk-cashctrl). Two family checks are CI steps instead,
  documented for the template in `docs/handover.md`: a CHANGELOG entry on every PR but a
  release, an adoption or Dependabot's, and the 256 KiB cap on the fixture files a PR
  adds or changes, a moved one included (ADR-0019), a warning in template v0.2.1 and an
  error from v0.3.0.
- **Shared test helpers** (ADR-0023 decision 2, each carried by two sources or more;
  brought forward from 0.3.0 by Johannes's decision of 2026-10-26):
  - the plugin's `anyio_backend`, asyncio, which the conftest of all six sources and of
    the template defined;
  - `sent_query(route)`, the scrubbed query of the last request a route received (asked
    for by sdk-usda-nass; sdk-usda-nass's `sent_query`, sdk-comtrade's `_sent`,
    sdk-cashctrl inline);
  - `recorded_query(fixture)`, the scrubbed query a fixture was recorded with
    (sdk-comtrade's `recorded_params` and `_recorded`, sdk-cashctrl's `recorded_query`);
  - `response_from_fixture(fixture)`, a recorded answer as an `httpx.Response` with its
    request, for calling `classify` (`recorded()` in sdk-usda-psd, sdk-usda-esr,
    sdk-usda-gats and sdk-cashctrl);
  - `url=` on `mount_fixture`, `replay` and the plugin's `replay_fixture`, serving a
    recorded answer at another URL (`_mount_recorded_404` in sdk-usda-psd and
    sdk-usda-esr, found by sdk-usda-esr);
  - `CLOCK_SLACK` and `assert_time_between(value, before, after)`, bracketing a time read
    around a call with five seconds of slack for the WSL2 host's clock, which steps back
    about two seconds (sdk-usda-gats's `CLOCK_SLACK`; the same bracket without slack in
    sdk-usda-psd and sdk-usda-esr).
  A query parameter sent or recorded more than once fails the two query helpers rather
  than losing a value.
- **`.github/workflows/gates.yml`** (Johannes's decision of 2026-10-26, as a fallback;
  ADR-0018, amendment (e): the merge classes its check posts): calls the `merge-class`
  and `family-review` workflows of `xippios/.github` as jobs, each only when the
  repository variable `GATES_CALLER` is `1`, which Johannes sets per repository if the
  ruleset editor offers no "Require workflows" rule. It ships off.

### Changed

- **`ci.yml` has no push trigger** (the release train, above): CI runs once per push to
  `main`, through `publish.yml`, for a release; the strict up-to-date policy tests every
  tree before it merges.
- **Every action in the three workflows is pinned by commit SHA**, its version in a
  comment, as in the `xippios/.github` repository.
- **The sdist's include and exclude patterns are anchored at the root** (found by
  sdk-template): unanchored, `README.md` and `LICENSE` match a file of that name at any
  depth. The sdist's file list is unchanged.
- **The `testing` extra declares `packaging>=22`**, which the family check reads the
  core bound with and which pytest already required; 22.0 is the first release whose
  versions and specifiers are PEP 440 only.

### Documentation

- **ADR-0019, bulk downloads and non-JSON payloads**: a streaming `download` that never
  touches the cache, `decode_text` and `decode_csv`, a byte bound on the cache, bulk
  tasks named in `BULK_TASKS` and skipped by the adapters, the fixture files a PR adds
  or changes under 256 KiB (a fixture over the cap recorded before the rule stays until
  re-recorded; small real samples for XML, ZIP, gzip, XLS and XLSX, never
  byte-truncated, byte truncation for text bodies only; JSON arrays truncated by
  elements and marked), and a `key` parameter that is data when the key is not sent in
  the query. The code ships in 0.3.0.
- **ADR-0020, file-distributed sources**: layer 1 is fetch plus `parse/`, one parser per
  file kind; fidelity applies to files; CSV/TSV, XML, gzip and zip are read with the
  standard library, XLS/XLSX or a hardened XML library through the source's own
  dependency; a PDF yields narrative text only, never numbers; the download's recorded
  exchange is replayed for the download call and the sample file is what the parser
  tests read, its provenance one row in `tests/fixtures/files/README.md`.
- **ADR-0021, dependencies between source packages**: a source may consume another
  source's task layer, bound to one minor, sharing one core minor, the dependency
  tagged first.
- **ADR-0022, packaged answers and release times**: `meta` of a packaged list carries
  the upstream's fetch time, operation and release identifier; `published_at_naive`
  admits a release time printed without a zone; `None` filters are left out of
  `meta.request`. The code ships in 0.3.0.
- **ADR-0023, core scope**: code enters `xippios-core` with two consumers, or one
  consumer for a stated reason from a closed list; a helper is copied to a second
  source at most; a public name with no consumer for two minors is removed.
- **ADR-0003, amendment 2026-10-26**: a source whose API is one part of a shared
  upstream document snapshots its part and records the full document's byte size and
  sha256; a `project` override that drops a personal identifier inside a kept list field
  (`bankAccounts[].iban`) is still parsing only; an adoption PR, which fetches nothing,
  leaves `FETCHED.md` to the next `/refresh-upstream` and ports only the capture
  script's changes.
- **ADR-0018, amendment 2026-10-26**: (a) decision 3 covers sdk-template's release PRs,
  which auto-merge after the reviewer's `ready` like core's and a source's; (b) the
  release train replaces the human tag: the release PR's merge runs `publish.yml`, which
  tags `vX.Y.Z` on the merge commit, and the approval of the `pypi` environment run is
  the human gate; sdk-template tags from its CHANGELOG's top heading with its own
  `release.yml`; until a repository's workflow tags itself, Johannes pushes its tag;
  (c) the core bound may read `~=X.Y.Z` when patch Z shipped what the source adopts,
  still one minor; (d) an adoption PR may delete the fixtures, mounts and tests the
  adoption itself makes dead, and nothing else rides along.
- **`docs/roadmap.md`**: core 0.2.1 and template v0.2.1 as the first step, core 0.3.0
  opening with a PR that deletes what has no consumer, and the order of the next
  sources; faostat's API is keyed by a login bearer token (probed 2026-10-26), and
  wasde's tables come from the release's XLS or XML, decided with Johannes when its work
  starts.
- **Conventions 1.14**: the rules of ADR-0019 and ADR-0022 bind a source from its 0.3.0
  adoption, or, when it starts on a git pin of core 0.3.0, each rule from its first PR
  on a pin that carries the rule's code; `usda-wasde` among the source names (§1;
  ADR-0020, ADR-0021); files and bulk tasks (§2, §3, §6, §8, §9, §10; ADR-0019,
  ADR-0020); a snapshot of one part of a shared upstream document and personal
  identifiers inside a kept list field (§3; ADR-0003 amendment); packaged answers, naive
  release times and the spared `key` (§4; ADR-0019, ADR-0022); source dependencies (§11,
  §12, §15; ADR-0021); the release train and the patch case of the core bound (§12;
  ADR-0018 amendment); copies of a helper (§15; ADR-0023); dead fixtures an adoption PR
  may delete (§15; ADR-0018 amendment); an adoption PR leaves `FETCHED.md` to the next
  `/refresh-upstream` (§15; ADR-0003 amendment).
- **Definition of done**: the fixture cap on the files a PR adds or changes and the
  `truncated` marker, file samples, a core PR's consumer statement in its ADR or
  description, the adoption line per ADR-0023 and the patch case of the bound, the
  live-call count, the `Decisions taken` block with what backs each line (as in the
  review checklist) and the release subset.
- **`docs/review-checklist.md`**: the checklist a reviewer applies to any `sdk-*` PR:
  `main`'s documents for every PR and the branch's own for a PR that changes them, a
  release PR's own tag allowed, a decision backed by a convention, an ADR, a
  coordination rule, a dated decision of Johannes's or a row, and a conventions change
  carrying an ADR or an amendment.
- **`.github/PULL_REQUEST_TEMPLATE.md`** mirrors the definition of done, its Adoption PR
  block included, with the Assumptions, Open questions and Decisions taken headings.
- **Conventions 1.15**: §10 states the one live workflow, `.github/workflows/live.yml`,
  in the shape the template renders, which a source whose secrets differ keeps: one job,
  `contents: read`, nightly and on `workflow_dispatch`, the key reaching only its pytest
  step, sources that share a key staggering their start (ADR-0009 amendment; found by
  sdk-template); §10 names the family conformance check, `xippios.core.testing.family`,
  which the rendered `tests/test_family.py` collects and every source's CI runs
  (ADR-0013 amendment); §15 and the definition of done's Adoption PR intro: the session
  enables auto-merge on an adoption PR only when its merge class is `auto`, and a
  `human` adoption waits for Johannes (ADR-0018, amendment (e); the merge classes of the
  `.github` repository's README), and the definition of done's Process line allows the
  session's one merge action, auto-merge on an adoption or `chore/release-*` PR, only
  when its merge class is `auto` (ADR-0018, amendment (e)).
  `.github/PULL_REQUEST_TEMPLATE.md` mirrors both.
- **ADR-0009, amendment 2026-10-26**: the live workflow's shape is the rule for every
  source, since the nightly live tests spend a shared key too.
- **ADR-0013, amendment 2026-10-26**: the plugin's guarantees extend to the family
  invariants the template-rendered `tests/test_family.py` collects.
- **ADR-0018, amendment (e)**: decision 3's auto-merge of adoption and release PRs after
  the reviewer's `ready` applies only to a PR whose merge class is `auto`; a `human`
  adoption or release (a source-owned workflow, a changed template answer, a protected
  path, a build or install route) waits for Johannes (his merge-class decision of
  2026-10-26).
- **`docs/roadmap.md`**: a pinned new source swaps to `~=0.3.0` in its single v0.3.0
  adoption PR, since a release PR changes only the §12 subset; eurostat's design round
  is the first decision put to Johannes when its work starts; faostat's paging and
  limits are verified with the credential first, once Johannes provides the FAO account
  on approving its package; the release check fires on a change of the version or of
  `CHANGELOG.md`, so a first release tags itself; the snapshot and design-round PRs of
  esmis and eurostat start on template v0.2.1 and core 0.2.1 without a pin, the scaffold
  carries `core_git_ref` only when core's `main` has merged the api.data.gov gateway
  module and the bulk downloads of ADR-0019, else a re-pin PR precedes the first tasks
  PR, and a re-pin to a SHA with ADR-0022's code precedes the reference-data PR;
  eurostat proves a keyless render of template v0.2.1 with `new-source.sh --local-only`,
  and the login-keyed case (faostat) is not a template variant (ADR-0023, ADR-0008).
- **`CLAUDE.md` and `docs/handover.md`** describe the release train: a session never
  tags, the release PR's merge tags, Johannes approves `pypi`. `docs/handover.md` gains
  "Core 0.2.1", with the release's recovery path, and "Adopting core 0.2.1", per source,
  with the template's two CI steps.

### Hand-apply for sources

What a source's adoption of 0.2.1 changes by hand: files the template does not update,
and the values `copier update` takes from the answers; `docs/handover.md`, "Adopting core
0.2.1", names them per source.

- `pyproject.toml` — `xippios-core~=0.2.1` and its extras likewise, from
  `core_version=0.2.1` — `tests/test_family.py` imports what 0.2.0 lacks (ADR-0018,
  amendment (c)).
- `tests/test_tasks.py` — delete `test_package_has_a_version` and
  `test_task_is_a_sync_facade_with_an_agent_docstring` — the family check makes them.
- `tests/test_client.py` (sdk-usda-psd, sdk-usda-esr, sdk-usda-gats),
  `tests/test_errors.py` (sdk-cashctrl) — `recorded()` → `response_from_fixture` — a
  shared test helper (ADR-0023).
- `tests/test_slices.py` (sdk-usda-psd, sdk-usda-esr) — `_mount_recorded_404` →
  `replay_fixture(..., url=...)` — a shared test helper, found by sdk-usda-esr.
- `tests/test_tasks.py` (sdk-usda-nass `sent_query`, sdk-comtrade `_sent`, sdk-cashctrl
  inline) — the query of the last request → `sent_query` — a shared test helper, asked
  for by sdk-usda-nass.
- `tests/conftest.py` and `tests/test_tasks.py` (sdk-comtrade `recorded_params` and
  `_recorded`), `tests/test_tasks.py` (sdk-cashctrl `recorded_query`) — the recorded
  query → `recorded_query` — a shared test helper (ADR-0023).
- `tests/test_lists.py` (sdk-usda-psd, sdk-usda-esr, sdk-usda-gats),
  `tests/test_tasks.py` (sdk-usda-gats) — the `retrieved_at` bracket →
  `assert_time_between`, `CLOCK_SLACK` from core — a shared test helper (ADR-0023).
- `tests/test_adapters.py` (sdk-comtrade, sdk-cashctrl) — the tests of their own move to
  `tests/test_tasks.py` or `tests/test_tasks_write.py` before the update deletes the
  file — the family check makes the rest.

## [0.2.0] - 2026-10-25

What the first four sources, sdk-usda-nass, sdk-comtrade, sdk-usda-psd and sdk-cashctrl,
had to build around core 0.1.0, moved into core: ADR-0009 to ADR-0018, amendments to
ADR-0003, ADR-0005, ADR-0007, ADR-0008, ADR-0010, ADR-0013 and ADR-0015, a follow-up
pointer in ADR-0011, and conventions 1.5 to 1.13 (0.1.0 shipped 1.4). While core is 0.x
a minor keeps no compatibility with the one before it: a source depends on
`xippios-core~=0.2.0` and adopts this release in one adoption PR before its next release
(conventions §12 and §15, ADR-0018). The section "Adopting core 0.2.0" of
[`docs/handover.md`](https://github.com/xippios/sdk-core/blob/main/docs/handover.md), in
the repository and not in the sdist, lists per source what that PR deletes and what
replaces it.

### Breaking changes

- **Writes are not retried after a 5xx** (ADR-0011): a 5xx and a transport failure are
  retried for GET, HEAD and OPTIONS only; a POST, PUT, PATCH or DELETE answered with a
  5xx is raised as `UpstreamError` after one attempt, so a write upstream applied before
  answering 502 is not sent twice (sdk-cashctrl). A 429 is still retried for every
  method. `RetryPolicy(retry_non_idempotent=True)` retries writes again, for an upstream
  that makes a repeated write safe or a source that only reads through POST.
- **Error messages name no host** (ADR-0005 amendment): `error_from_response` writes
  `404 from GET /v1/series: ...`, and `error_from_exception` writes `<host>` where a
  transport failure's text quotes the host. A multi-tenant source's host names the
  tenant; sdk-cashctrl had to mask it in its own `classify`.
- **Binary bodies are refused when recording** (ADR-0013): a body that is not UTF-8 text
  raises `ValueError` ("binary body cannot be scrubbed") and nothing is written, unless
  `Scrub(allow_binary=True)` stores it base64, flagged `body_base64: true` and
  unscrubbed, as 0.1.0 stored every such body (sdk-cashctrl).
- **`EnvKeyAuth.apply(self, request)`**: `apply` reads the key through `self.key()`
  instead of taking it as an argument, which pytest's long tracebacks printed
  (sdk-usda-nass); core's auth classes keep the key in no argument and no local
  variable. A subclass outside core that implements `apply(request, key)` drops the
  parameter; none is known.
- **The pytest plugin keeps the default run offline on its own** (ADR-0013, decision 4
  added by ADR-0015). In every test not marked `live`: a request through httpx's default
  transports or httpcore's pools raises `RuntimeError` naming method and path, from
  `pytest_configure` on, fixtures and collection included (`respx` answers and a
  transport a test passes itself are unaffected; a `respx` pass-through is refused); a
  rate limiter neither waits nor takes a token; every `QuotaPolicy` snapshot is
  forgotten before and after the test, and no policy waits or refuses; every
  `EnvKeyAuth` sends `PLACEHOLDER_KEY`, pinned on the class, and the variables named in
  the ini option `xippios_placeholder_key_envs` hold it. The `httpx` and `httpcore`
  logger levels come back after every test. A test that must reach the network is
  marked `network`; one that asserts a limiter wait, a quota pause or a quota refusal
  is marked `rate_limited`; a module that tests key resolution overrides
  `placeholder_api_key` with a fixture that pins nothing. A source deletes its own
  placeholder fixture, which could not reach one auth object per tenant (sdk-comtrade,
  sdk-cashctrl), and its replays stop waiting behind its limiter (sdk-comtrade,
  sdk-usda-psd).
- **`confirm: bool = False` is enforced at registration** (ADR-0014):
  `register_tasks(..., read_only=False)`, and so `build_server`, refuses with
  `ValueError`, before registering anything, a task without a parameter `confirm`
  annotated `bool` (`Annotated[bool, ...]` counts, `bool | None` does not) defaulting
  to `False`; before, only `assert_write_tools` caught it, in a test (sdk-cashctrl).
- **Write servers listen on loopback only** (ADR-0014): `main` serves a write server
  over `--http` on `127.0.0.1`, `localhost` or `::1` and otherwise exits with status 2,
  unless `--allow-remote` is passed: a write server carries no authentication, so
  beyond loopback a gateway in front of it has to. Read-only servers and stdio are
  unaffected.
- **`mcp_call` runs the server's middleware** (ADR-0014): it calls the tool through an
  in-process `mcp.Client` instead of `MCPServer.call_tool`, so a tenant lock applies
  (sdk-cashctrl). An MCP error, arguments the tool's schema refuses or an unknown tool
  now fail the test with `AssertionError` instead of raising the SDK's `ToolError`, and
  the server must be one `mcp.Client` connects to (an `MCPServer` or a low-level
  `Server`).
- **`classify` shapes retries** (ADR-0015): before a 429 or 5xx is retried, the client
  asks `classify`, also with `raise_on_error=False`. A `RateLimitError` sets the wait
  from its `retry_after`, so a wait beyond `RetryPolicy.backoff_max` is raised after
  one attempt; an `UpstreamError` for a 5xx, or `None`, keeps the status rule; any other
  error, an `AuthError` say, ends the retries. api.data.gov's 429 without `Retry-After`
  was sent three more times into the spent quota (sdk-usda-psd). `send_with_retries`
  takes `classify=`.
- **Result caps count UTF-8 bytes and promise no filter** (ADR-0016): `cap_result`
  measures `max_bytes` in UTF-8 bytes of the compact JSON text, as the convention said,
  not in characters, so non-ASCII text keeps fewer rows; the preview cuts no character.
  The default note ends "narrow the query to see the rest" ("showing {shown} of {total}
  rows (cap: {max_rows} rows or {max_bytes} bytes); ...", for a non-list result "result
  is {n} bytes, over the cap of {max_bytes}; ..."), where it suggested "more filters or
  a shorter date range" that a reference list does not have (sdk-comtrade). A test that
  asserts the old text changes; none is known.
- **Generated enum modules are ASCII-only and pass ruff as rendered** (ADR-0008
  amendment): `render_str_enums` writes each value as `ascii()` does
  (`"C\xf4te d\u2019Ivoire"`, unchanged at runtime), lays out a long member as ruff
  formats it, sorts `__all__` in ruff's order (RUF022), one name per line, and wraps its
  docstrings at 100 columns. It refuses with `ValueError` what made a file ruff rejects:
  caller text it cannot write as printable ASCII, a `generator`, `fetched` text, key or
  class name (a class name must also be an identifier, no keyword, at most 84
  characters), the error naming the argument and position, never the text; a member name
  over 92 columns, the error naming the key and quoting the value; and a key over 75
  characters, the error quoting the key. A value with nothing to derive a member name
  from (a Greek, Cyrillic or CJK label) is named once through the new `member_names=`. A
  source re-renders its enum file once and commits the one-time diff (sdk-usda-nass's
  first line only); the formatting step after a refresh goes (sdk-comtrade).
- **`Tenants` splits the caller's mistake from the operator's** (ADR-0014): new in this
  release, so it breaks only a source that moves its own tenant registry onto it. An
  undeclared tenant is `InvalidRequestError` (MCP text, HTTP 422), "unknown tenant ...";
  a missing or malformed variable of a declared one is `ConfigError` naming the
  variable, never the value (sdk-cashctrl, on its git pin already).
- **Personal identifiers stay out of task projections** (ADR-0017, conventions §3), a
  rule for sources: documented personal identifiers (CashCtrl's `ssn` and `iban`, and
  what a source judges equivalent) are left out of the projections tasks return unless
  a task fetches them deliberately and says so, and a write task does not echo one in
  `meta.request`; read models stay faithful; fixtures never carry the values, which a
  recording names in `Scrub(secrets=...)` or rewrites with `Scrub(rewrite=...)`.
  Nothing in core changes.

### Added

- **Request hooks and a quota policy** (ADR-0015, sdk-usda-psd).
  `ClientConfig.before_request` runs once per call, after the cache lookup and before
  the rate limiter, with no credentials on the request yet; sync or async, it may wait,
  or raise a taxonomy error and nothing is sent. `ClientConfig.observe` sees every
  response from the wire, retried attempts and raw responses included, a cache hit
  never, before `classify`. `QuotaPolicy` and `QuotaSnapshot` (in `xippios.core` and
  `xippios.core.client`) implement ADR-0010's quota rules on them:
  `QuotaPolicy(...).install(config)` sets both, and the policy keeps a thread-safe
  snapshot from the quota headers (`limit_header`, `remaining_header`, `reset_header`,
  each `None` to turn it off); a 429, or `remaining` at 0, marks the quota spent until
  `Retry-After`, the reset header or `window` from now, upstream's wait cut to `window`
  (`window=86400` for a daily quota); `spent=` reads any other answer to a spent limit,
  such as sdk-comtrade's 403 "replenished in HH:MM:SS", and `mark_spent()` marks it from
  code. A request into a spent quota waits within `pause_cap` (else
  `retry.backoff_max`), logged once, or raises `RateLimitError` with `retry_after`,
  saying nothing was sent and when the quota is back. `install` refuses a config with a
  hook of its own, and a subclass's `before_request` override is not called through the
  hook it sets; `snapshot()`, `reset()`, and `QuotaSnapshot.describe()`, numbers and
  times only. Replaces sdk-usda-psd's `QuotaAwareClient`, `Quota`, `observe_quota` and
  `quota_pause`, which sdk-usda-esr and sdk-usda-gats would otherwise copy.
- **Keyless calls on a keyed client** (ADR-0015, sdk-comtrade): `auth=` per call on
  `request`, `get` and `get_json` of `AsyncClient` and `Client`, and on `record` and
  `record_sync`, default `httpx.USE_CLIENT_DEFAULT` (its type, `UseClientDefault`, is
  re-exported from `xippios.core.client`). `None` sends the call, retries included,
  without the client's credentials and shares the cache; an `httpx.Auth` replaces them
  for that call and bypasses the cache. sdk-comtrade needed a second client to keep its
  key off public files on its data API's host.
- **Cache provenance and a cache filter** (ADR-0015, sdk-usda-psd): a cache hit carries
  `extensions["xippios_cache_stored_at"]`, the entry's time in epoch seconds, from which
  a task sets `retrieved_at` (conventions §4); `xippios.core.client.decode_json` is
  `get_json`'s decoding for a wrapper that calls `get` to read it.
  `ClientConfig.cache_filter` decides which GETs the cache takes, so one endpoint can be
  cached without a second client. `WIRE_HEADERS` and `strip_wire_headers` name the
  headers dropped from cache entries and fixtures (`content-length`,
  `content-encoding`, `transfer-encoding`, `connection`).
- **A shared pace** (sdk-usda-psd): `limiter=` for `AsyncClient` and `Client` takes a
  `TokenBucket` instead of building one from `config.rate_limit`, and
  `AsyncClient.limiter` returns the bucket in use, so two clients can share one pace.
- **Form bodies and retried writes** (ADR-0011, sdk-cashctrl): `data=` on
  `AsyncClient.request`, `Client.request`, `record` and `record_sync` sends a
  form-encoded body (passing `json=` too raises `ValueError`); `RetryPolicy`'s
  `retry_non_idempotent` (default `False`) retries a 5xx and a transport failure for
  POST, PUT, PATCH and DELETE too.
- **`AsyncClient.derive(retry=..., timeouts=...)`** (sdk-comtrade): a client with only
  those replaced, sharing auth, transport, sleep, rate limiter and cache. Closing it
  closes its own pools and leaves the borrowed transport open for its parent, as
  `record` needs after a recording with `retry=` or `timeouts=`; a transport a caller
  passed to a client is still closed with that client. `record` and `record_sync` take
  `headers=`, `scrub=`, `retry=` and `timeouts=`, overrides going through `derive`.
- **Upstream totals** (ADR-0012, sdk-cashctrl): `ResultMeta.total`, upstream's count of
  the records matching the request, `None` when it reports none. A paginated task sets
  it from upstream's count whether it returns one page or all, never from
  `len(data)`; a negative count is refused; `cap_result` and HTTP responses keep it.
- **Multi-tenant sources** (ADR-0014, sdk-cashctrl). `ResultMeta.tenant`, the tenant by
  name, never a value (`"tenant": null` for a single-tenant source).
  `xippios.core.Tenants(source, *, list_var, fields, reserved=(), validate=None,
  hints=None)` reads the tenants from the environment, names listed in `list_var` and
  values in `<SOURCE>_<NAME>_<FIELD>`, which `var(name, field)` names, a reserved tenant
  (`demo`) present when its variables are set; `names()`, `require(name)`,
  `field(name, field)` through `validate`, with `hints` text for a refused value,
  `client_for(name, build)`, one client per tenant rebuilt when a value changes,
  `reset()`. `xippios.core.tenants.list_task` is the task behind a
  `<source>_list_<tenants>` tool, names only. `TenantLock(param, value)`, as
  `tenant_lock=` for `build_server` and `register_tasks`, refuses without running the
  tool a call that names another tenant or leaves the tenant out, and names the tenant
  in the instructions; the list tool lists that tenant alone, and a locked server
  refuses a task whose tenant parameter has a default. `main(..., add_options=,
  apply_options=)` and `build_parser(prog, *, add_options=)` put a source's options on
  core's parser, parsed once, a `XippiosError` from `apply_options` exiting with status
  2; `is_write_server(server)` serves the loopback rule. Generalises sdk-cashctrl's
  organisation registry and `--org` lock.
- **Per-tool result caps** (ADR-0016, sdk-comtrade, sdk-usda-psd): `caps=` on
  `register_tasks` and `build_server` maps a task function's `__name__`
  (`list_partners`, not the tool name) to a `ResultCap` replacing `cap` for that tool;
  an unknown name is refused before anything is registered. A source keeps it as
  `MCP_CAPS` in `tasks.py`, passed by its `mcp.py` as
  `caps=getattr(tasks, "MCP_CAPS", None)`. `ResultCap(note=...)` replaces the text after
  the counts. The default, 200 rows or 65,536 bytes, cut `comtrade_list_reporters` (255
  rows, 69,011 bytes) and `comtrade_list_partners` (310 rows, 83,270 bytes) at 200
  rows, and `usda_psd_list_countries` (251 rows) before the United States.
- **Integer-id enums** (ADR-0008 amendment, sdk-usda-psd):
  `xippios.core.reference.render_int_enums` renders one `IntEnum` per list of
  `(id, name)` pairs, values the ids in upstream order, so a member equals the id in
  upstream's data; member names come from the names, `_<id>` appended to a name several
  ids share (`TOTAL_DISAPPEARANCE_126`); layout, `member_names=` and refusals as in
  `render_str_enums`, and an id listed twice is refused. `id_name_pairs(records, *,
  id_field, name_field)` builds the pairs, refusing a bad record by field and position,
  never by content. Replaces sdk-usda-psd's `render_id_enums`.
- **Scrubbed recording** (ADR-0013, sdk-cashctrl): `xippios.core.testing.Scrub(host=,
  secrets=, rewrite=, allow_binary=)`, as `scrub=` on `write_fixture`, `record` and
  `fixture_from_response` (now exported from `xippios.core.testing`), removes in memory,
  before the one write, what credential scrubbing does not: the request's host, replaced
  by a placeholder in every form (letter case, IDNA, percent-encoded), named values made
  `REDACTED`, and a text hook for bodies and response headers, for signed URLs. The
  scrubbed exchange is then verified, a JSON body also decoded; a host or value left
  raises `ValueError` saying where, never what, and nothing is written. A placeholder
  that would write what it hides is refused; one that contains the original host
  (`demo.example.test` for `example.test`) is allowed. `Scrub`'s `repr` leaves `secrets`
  out. `FixtureRequest.body`, `body_base64` and `content_type` keep the scrubbed request
  body for a write test to assert; fixtures from 0.1.0 still load. Ports the recorder
  sdk-cashctrl kept locally.
- **Replay by query parameter** (ADR-0013, sdk-comtrade): `match_params=` on
  `mount_fixture`, `replay` and the plugin's `replay_fixture` names recorded query
  parameters a request must carry too, so a count call (`countOnly=true`) and the data
  call on one path are told apart; a name not recorded, or recorded as `REDACTED`, is
  refused. Absence cannot be matched: the more specific fixture is mounted first.
  `ReplayFixture` types the fixture.
- **`xippios.core.testing.sent_urls(route)`** (sdk-usda-nass): the URLs a `respx` route
  received, through `scrub_url`, for a test to compare instead of keeping a request,
  key included, in its frame, which a failing assertion or `pytest -l` prints.
- **Offline-test names** (ADR-0013): `xippios.core.testing.PLACEHOLDER_KEY`
  (`"placeholder-for-fixture-replay"`), the ini option `xippios_placeholder_key_envs`
  and the markers `network` and `rate_limited`, described under Breaking changes.
- **Write-server checks** (sdk-cashctrl): `xippios.core.testing.assert_write_tools(
  write_server, write_tasks, *, source, read_server=None, router=None)` fails a test,
  naming the tool, unless the server is a write server whose tools are exactly the write
  tasks, each with `confirm: bool = False`, and no write tool is on the read server or
  the router. `mcp_call_text(server, name, arguments)` returns a tool's text through
  the same in-process client as `mcp_call`, for asserting an `error:` text.
- **ADR-0009 and ADR-0010** (sdk-usda-psd, sdk-comtrade): one key variable per issuer
  when one key serves several sources (`DATA_GOV_API_KEY`), and the rate-limit policy:
  a fast pace within a documented limit or a stated self-imposed one, longer-window
  quotas spent rather than rationed, the answer to a spent limit interpreted in
  `classify`, no request fired into a spent quota, pauses stated.
- **ADR-0018, core versioning and source adoption**: a source depends on one core minor
  (`xippios-core~=X.Y.0`) and adopts each new minor in one adoption PR against
  conventions §15, the definition of done's "Adoption PR" block. Adoption
  (`chore/template-update*`) and `chore/release-*` PRs are auto-merged after the
  reviewer's `ready`.

### Changed

- **Conventions 1.5 to 1.13**: 1.5 the key variable per issuer and the rate-limit
  policy (§1, §5, §6, §7; ADR-0009, ADR-0010); 1.6 error messages without the host and
  the retry rule (§5, §6; ADR-0011); 1.7 `ResultMeta.total` (§4; ADR-0012); 1.8 form
  bodies, the recorder's rules and the plugin's guarantees (§6, §10; ADR-0013); 1.9
  tenants, the `confirm` check, the loopback rule, the tenant lock and the option hooks
  (§1, §4, §7, §8, §10; ADR-0014); 1.10 the hooks, `QuotaPolicy`, `classify` in retries,
  `auth=` per call and a cache hit's `retrieved_at` (§4, §6, §10; ADR-0015); 1.11 the
  UTF-8 byte cap, per-tool caps in `MCP_CAPS` and a note that promises no filter (§8;
  ADR-0016); 1.12 `IntEnum` for integer ids and ASCII-only, ruff-clean enum modules
  (§3; ADR-0008 amendment); 1.13 `Fetched` as a UTC time with `Z`, HTML for tables a
  pipe table cannot hold, vendor snapshots (§3; ADR-0003 amendment), personal
  identifiers out of task projections (§3, §4; ADR-0017), `InvalidRequestError` also
  for upstream's own refusal mapped in `classify` (§5; ADR-0007 amendment, its
  docstring and the README with it), the one-minor core bound and the 0.x rule (§11,
  §12) and the adoption checklist (§15; ADR-0018). The definition of done gains the
  "Adoption PR" block, and its fixture grep covers the identifiers' values.
- **The edges of the plugin's quota guarantee are documented** (ADR-0013 and ADR-0015,
  amended by ADR-0016): consecutive live tests share every policy's snapshot; a quota
  spent while a fixture of wider scope is set up is forgotten before the body of the
  next test not marked `live`; a `QuotaPolicy` subclass's `before_request` override is
  neither called through `install`'s hook nor neutralised.
- **The `testing` extra declares `httpcore>=1.0`**, which the plugin patches and which
  only httpx's own dependency provided before.
- **CI runs `uv run pre-commit run --all-files`** after the tests, so the definition of
  done's "Enforced by CI" block holds.

### Fixed

- **A gzip answer replayed from the cache** raised `httpx.DecodingError`: the decoded
  body was stored with `content-encoding`. Entries are stored without wire headers, and
  those a persistent backend kept from 0.1.0 are stripped when replayed (sdk-usda-psd).
- **`parse_retry_after`** let `ValueError` or `OverflowError` out of the retry loop for
  non-ASCII digits (`"²"`) or an HTTP-date with a huge zone offset, and returned an
  infinite `retry_after` for a value too long for a finite float. It reads ASCII digits
  only and returns `None` for what it cannot read.
- **The live gate** skipped every test under a directory named `live`, marked or not;
  it follows the marker now.
- **Taxonomy errors survive `copy.copy`, `copy.deepcopy` and `pickle`**: errors with
  keyword-only arguments raised `TypeError`; `XippiosError.__reduce__` restores every
  attribute (sdk-cashctrl).
- **`RateLimit.per_minute`'s docstring**: the pace is the one a source sets within
  upstream's limit, or a self-imposed one (ADR-0010), not upstream's limit.

### Security

- **The MCP servers no longer log request URLs** (ADR-0005). Constructing an `MCPServer`
  configures root logging at `INFO`, and httpx logs every request URL at `INFO`, so
  every `xippios-<source>-mcp` wrote upstream URLs into its MCP client's logs:
  sdk-usda-nass's key, sent as `key=`, and sdk-cashctrl's tenant host.
  `xippios.core.mcp.quiet_request_logging()` sets the `httpx` and `httpcore` loggers to
  `WARNING`; `build_server` calls it after constructing the server, and `main` again
  right before running it, after `apply_options`. A consumer who wants the log raises
  the level and runs the server without `main`.
- **`.gitignore`** also ignores `.env.*` and `.envrc.*` (sdk-comtrade).
- **The secret scan no longer skips paths containing "swagger"**: detect-secrets'
  `is_swagger_file` filter, which exempted a verbatim upstream Swagger snapshot, is
  dropped (sdk-usda-psd); `.secrets.baseline` and the detect-secrets hook exclude
  `.copier-answers.yml` with sdk-template's pattern, so the template copies both files
  verbatim again (sdk-comtrade).

## [0.1.0] - 2026-10-22

First release, cut after the first source package (sdk-usda-nass) had exercised it.

### Added

- `xippios.core.errors`: the family error taxonomy (`XippiosError` and seven
  subclasses), `error_from_response`, `raise_for_status`, `parse_retry_after`.
- `xippios.core.models`: `UpstreamModel`, `ResultMeta`, `Result[T]`, `parse`.
- `xippios.core.config`: `SourceSettings` base and `resolve_api_key`.
- `xippios.core.sync`: derive a sync function from an async one on a shared
  background event loop.
- `xippios.core.client`: `AsyncClient` and `Client` with `ClientConfig`, `Timeouts`,
  `RetryPolicy`, `RateLimit`, `MemoryCache` and the `CacheBackend` protocol.
- `xippios.core.client.auth`: `QueryKeyAuth`, `HeaderKeyAuth`, `BearerAuth`,
  `BasicKeyAuth` and the `EnvKeyAuth` base, resolving the key from the environment on
  the first request. Re-exported from `xippios.core`.
- `ResultMeta` redacts credential-like keys in `request` at construction (ADR-0005).
- `resolve_api_key` is typed to return `SecretStr` when the key is required.
- `xippios.core.pagination`: `paginate_offset`, `paginate_pages`, `paginate_cursor`,
  `collect`.
- `xippios.core.reference`: `load_csv`, `load_json`, `load_table`.
- `xippios.core.mcp` (extra `mcp`): `build_server`, `register_tasks`, `cap_result`,
  `error_to_text`, `main`.
- `xippios.core.http` (extra `http`): `router_from_tasks`, `problem_response`,
  `install_error_handlers`.
- `xippios.core.testing` (extra `testing`): pytest plugin with the `live` gate,
  fixture format, `record`, `replay`, scrubbing helpers.
- CI on Python 3.12, 3.13 and 3.14; trusted publishing on `v*` tags.
- `UpstreamModel` serialises `Decimal` fields as JSON numbers in both adapters
  (ADR-0008); `UpstreamModel.project` builds projections; `parse_decimal` reads
  published figures with separators or suppression codes.
- `ClientConfig.classify`: a source's error mapping, called on every response before
  the default status mapping.
- `xippios.core.reference.render_str_enums` and `enum_member_name`: generated
  `StrEnum` source for packaged value lists.
- `xippios.core.testing.assert_projection` and `mcp_call`.
- `InvalidRequestError` in the taxonomy (ADR-0007): a request refused before it is
  sent; HTTP 422, MCP text. Re-exported from `xippios.core`.
- `xippios.core.http.is_scalar`.

### Changed

- `router_from_tasks`: a task with any non-scalar parameter becomes a `POST` route whose
  JSON body is an object keyed by parameter name; scalar-only tasks stay `GET`.
