- `PackagedCodes.look_up(param, value, fetch)`, awaited in place of `check`, admits a code that
  upstream added after the source packaged its list: it reads the list through the source's
  wrapper once, keeps it a day with the declaration, and refuses a code that this list lacks too,
  saying what the call sent. A task that `names_codes` decorates then names the code in
  `meta.names`, in its request and in its records, and no note says that it has no name. `check`
  answers as before where no look-up of the call read a list, and the testing plugin forgets each
  kept list around every offline test. (ADR-0074, §4, §5,
  https://github.com/xippios/sdk-core/issues/686)
  - Hand-apply: `src/xippios/<source>/tasks.py` — each data task that checks a code against a
    packaged list that upstream serves awaits `look_up(param, value, fetch)` of the list's
    declaration in place of `check`, `fetch` the list's own wrapper, after its synchronous checks,
    one look-up after the other and before its own requests, carries `names_codes`, and counts one
    more request for each list in its description — a code that upstream added later is looked up
    (§5), while a list task that answers from its packaged list and a source that has no list of
    upstream's to read keep `check`.
    `src/xippios/<source>/params.py` — a validator that calls `check` for such a task awaits
    `look_up` in its place and takes the wrapper from the task where the module cannot import its
    `api` — the same.
    `tests/test_tasks.py` — a test that pins the refusal of a newer code takes the words for a list
    as upstream serves it, and one that passes a code outside the packaged list mounts the list's
    recording — such a code costs a request.
    `tests/test_params.py` — the same in the tests of such a validator, which await it — the same.
    `pyproject.toml` — where a task awaits `look_up`, `xippios-core~=0.5.6` and each of its extras
    likewise, rendered by `copier update --vcs-ref=:current: -d core_version=0.5.6` with `uv.lock`
    updated (§15, route (1)) — `look_up` stands from 0.5.6 on, which `~=0.5.0` admits but does not
    require.
