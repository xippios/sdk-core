# Handover: adopting core 0.5.0

This file holds one part, for the coming release, and it names no source: the changes that a
source's callers see, the conventions' rules that changed, by section, and what every source does
(ADR-0068, decision 5; ADR-0065, decisions 4 and 5). The part of an earlier release stands in that
release's tag, `git show v0.4.1:docs/handover.md` for the parts of core 0.2.0 to 0.4.1, and the
records and `CHANGELOG.md` tell its history. Each source's own list, every Hand-apply item of the
release's section of `CHANGELOG.md` that names it, one item per file with the tests that break
without it, stands on the source's adoption issue in its own repository
(https://github.com/xippios/sdk-core/issues/485, part 4).

## Adopting core 0.5.0

Core 0.5.0 is a consolidating minor: each mechanism stands as the one way, what it supersedes left
in the same release, and a name with one consumer went back to its source (ADR-0059, ADR-0061). A
source adopts it and sdk-template 0.5.0 together, in one adoption PR before its next release,
judged against conventions §15 and nothing else. A core minor is a breaking change of the source,
so the adoption's fragment is `breaking` and the source's release a minor (§12; §15 item 9), and
the conventions that the source then applies read 1.30, 1.31 once v0.5.1 stands, 1.32 once
v0.5.2 stands, 1.33 once v0.5.3 stands, 1.34 once v0.5.5 stands, or 1.35 once v0.5.6 stands.

The tag follows a proof: three sources adopt core's and the template's `main` on branches that pin
both by commit, and what they meet comes back to core as follow-ups of its steps and to this part
before the tag (https://github.com/xippios/sdk-core/issues/485). The other sources adopt from the
tags.

The two lists below and the items on each adoption issue are written from the release's changelog
entries, read as fragments on `main` with every step of the package merged and assembled into the
release's section of `CHANGELOG.md`: each Hand-apply note gives a file, what changes in it and the
tests that break without it, at the line numbers of the source's `main` on 2026-11-24, and the
adoption PR confirms every item against the source as it is then. §15 items 8 and 9 hold an adoption
against the two lists (https://github.com/xippios/sdk-core/issues/334,
https://github.com/xippios/sdk-core/issues/349).

What binds in core names no source, and core's test `tests/test_what_core_names.py` refuses every
name outside the shapes that core may name in the package, its tests and scripts and the documents
that bind. A step of the organization's conventions check that finds each source's names from its
template answers is planned with the organization's package after the sources' first wave: 0.5.0
promises nothing of it, and no adoption waits for it (ADR-0065, decision 6;
https://github.com/xippios/.github/issues/169, https://github.com/xippios/.github/issues/170).

### The changes that a source's callers see

Each change below reaches a source's callers, through its Python API, its MCP tools or its routes,
once its adoption takes it up; the tasks and tools that it reaches in a source stand on that
source's adoption issue. Its entry is a fragment of the adoption PR, worded for the source's own
tasks and citing the issue, in the group given here by what the change does to the callers
(`changelog/README.md`), and the release takes it as the fragment reads (conventions §12;
ADR-0043, decision 2).

1. **A refusal before a request says that nothing was sent**
   (https://github.com/xippios/sdk-core/issues/481; ADR-0045, ADR-0053; §5). Every refusal of a
   call as given, core's and the source's own, says `Nothing was sent.` after its first sentence,
   and so does the MCP adapter's refusal of an argument, while a refusal after a request says what
   was sent. A list of codes is checked by one call, which names the first code that it refuses
   and refuses an empty list. Entry: under `changed`, the refusals' words, their classes
   unchanged.
2. **A write is sent once** (https://github.com/xippios/sdk-core/issues/480; ADR-0011;
   ADR-0061, decision 10; §6). A write is never repeated, after a 429 or a renewing bearer's 401
   too, and its error after a 5xx or a failure in transit says that the request was sent once and
   that its outcome is unknown, or that nothing was sent where the connection failed, while a 4xx
   keeps upstream's words. Each write task's docstring names the read that shows whether a failed
   write was applied, and a source whose reads upstream bills sends each read once. Entry: under
   `changed`, the write tasks' errors and docstrings, and a billed read that a 5xx no longer
   repeats.
3. **A tool's description and its arguments' text** (https://github.com/xippios/sdk-core/issues/485;
   ADR-0063, decision 9; §8). A tool's description is its task's docstring before `Args:`, under
   1,000 characters, and each argument's text under `Args:` stands in the tool's input schema.
   Entry: under `changed`, the tools whose description the adoption trims, and the arguments'
   text in the schema.
4. **A tool of a task that pages itself takes no `offset`**
   (https://github.com/xippios/sdk-core/issues/476; ADR-0063, decision 3; ADR-0061, decision 9;
   §8). A paged cap is refused for a task that takes `start`, so its tool loses the adapter's
   `offset`, and a caller pages it by the task's own `start`. Entry: under `breaking`, each tool
   that loses `offset`.
5. **Notes, the names of a record's codes, and integers**
   (https://github.com/xippios/sdk-core/issues/478; ADR-0067; §3, §4). `meta.notes` holds one
   sentence per fact that a task says about its answer. A record's model names the codes of its
   rows in `meta.names` where its code field declares their packaged list, or the field in which
   upstream sends the name, and a row's code that the list lacks is left out of the names and said
   in a note, so no answer is withheld for it. A `Decimal` without fractional digits is a JSON
   integer, `16217` where it read `16217.0`. Entry: under `added`, the names of the rows' codes
   and each task's notes, and under `changed`, the integers.
6. **When an answer was retrieved** (https://github.com/xippios/sdk-core/issues/479; ADR-0037;
   §4). `meta.retrieved_at` is the client's time of the answer for every task, the oldest where a
   task assembles several answers. Entry: under `changed`, the tasks whose `retrieved_at` read
   another time.
7. **A walk of pages refuses at its bound** (https://github.com/xippios/sdk-core/issues/480;
   ADR-0034; ADR-0061, decision 8; §4). A task that collects offset pages sends no request at or
   past upstream's count, and where it needs more pages than its stated bound it refuses with
   `InvalidRequestError` and returns nothing, naming the count, the bound, the paging argument,
   the requests sent, the page reached and the total of pages. Entry: under `changed`, the tasks
   whose walk refuses, with their bound.
8. **The boundary of a source package and the twelve ways**
   (https://github.com/xippios/sdk-core/issues/474; ADR-0060; ADR-0061; §1 to §14). A read task's
   name starts with `list_`, `get_`, `search_`, `count_` or `download_`, a reading `<stem>_number`
   or `<stem>_label` stands beside its text, a task that fixes filters, sorts, ranks or cuts for
   the caller leaves, and each way of ADR-0061 holds. The arguments that identify a record are
   positional in the order of upstream's path and every other is keyword-only, and a time that
   upstream prints is read into the type that keeps all it sends, naive where it states no zone,
   with no text beside it (https://github.com/xippios/sdk-usda-esr/issues/60, parts 1 and 3).
   Entry: under `breaking`, each task, argument or field renamed or removed.
9. **Answers kept by path prefix** (https://github.com/xippios/sdk-core/issues/479; ADR-0040;
   ADR-0061, decision 11; §6). A read-only source of public data keeps upstream's answers in core's
   cache, each for the lifetime of the longest path prefix that its path starts with, none where no
   prefix matches, an expired one dropped and the bodies held under a bound of bytes. Entry: under
   `changed`, the lifetimes, or under `added` where the source kept no cache.
10. **The refusal of a spent quota** (https://github.com/xippios/sdk-core/issues/485; ADR-0065,
    decision 2; §7). The refusal before sending into a spent quota says "quota" with the policy's
    source and no longer names the key's variable. Entry: under `changed`, its words, where the
    source's quota is shared with other sources under one key.
11. **One client per tenant until reset** (https://github.com/xippios/sdk-core/issues/475;
    ADR-0036; §7). A tenant source keeps one client per tenant until `Tenants.reset()`, so a
    tenant's changed variable takes effect at the next start, and a value that the source checks is
    refused by the source's own `ConfigError`, which names the variable and no value. Entry: under
    `changed`, where a running server built a new client when a variable changed.
12. **One entry, one name, one wording** (https://github.com/xippios/sdk-core/issues/476; ADR-0063,
    decision 7; §8). Both servers of a source are named `xippios-<source>`, the help of
    `--allow-remote` takes core's one wording, and the server's instructions come from the tasks
    module. Entry: under `changed`, a server whose name changes.
13. **One read timeout** (https://github.com/xippios/sdk-core/issues/475; ADR-0059; §6). The client
    reads each answer within one read timeout, 60 s by default, and connects, writes and waits for
    a connection within 10 s each. Entry: under `changed`, where the source's timeouts change.
14. **Credential names kept for each source** (https://github.com/xippios/sdk-core/issues/485;
    ADR-0040; §4). In a host that loads several sources, one source's key name no longer turns
    another source's data into `REDACTED`. Entry: none, since a source's answers change by it only
    beside another source, which the host's release states.

### The conventions' rules changed since 1.29

Conventions 1.30 differ from 1.29 by the rules below, read from the diff of `docs/conventions.md`
since `v0.4.1`. Each points to the sentence that states it in its section, with its record, and
§15 item 8 holds the source to it at the adoption. Every section's cases now use the invented
source, and the history of its rules left (ADR-0068, decisions 2 and 3), which changes no rule of
its own. §9 and §11 are unchanged.

- **The header**: what binds names no source but `example` outside the citation of a public
  record of the organization, which is an issue, a pull request, a record or a report, and the
  organization's check is planned (ADR-0065, decisions 5 and 6;
  ADR-0068, decision 1).
- **§1, naming**: the slug `example` is the invented source's (ADR-0065, decision 4), the list of
  the family's sources leaves (ADR-0068, decision 2), and the verbs of a task's name and the words
  of a package's own arguments (ADR-0061, decisions 3 and 4).
- **§2, layering**: several values of one filter as a list, a filter of the package's own only
  where upstream has none and one order of arguments (ADR-0061, decisions 1, 2, 4 and 5), the
  arguments that identify a record in the order of upstream's path
  (https://github.com/xippios/sdk-usda-esr/issues/60, part 1), what an answer holds (ADR-0060,
  decisions 4 and 8; ADR-0001, amendment 2026-11-24), and a documented parameter that a caller
  cannot set yet, which stands while the README's `## Scope` names it with its public issue
  (ADR-0060, decision 8; https://github.com/xippios/sdk-core/issues/611).
- **§3, upstream fidelity**: values, labels and a record that a package shapes itself (ADR-0060,
  decisions 1, 3, 7 and 8; ADR-0020, amendment 2026-11-24), a printed time
  (https://github.com/xippios/sdk-usda-esr/issues/60, part 3), a number's form in JSON (ADR-0067,
  decision 10), and the two refresh frames: one declaration each under one `run`, the snapshot
  fetched through core's client, the mark of `FETCHED.md`'s form, no check without a request and
  the reference list's one table header (ADR-0062), whose rules §3 cites in place of ADR-0046 and
  ADR-0051.
- **§4, the envelope**: notes and the names of a record's codes (ADR-0067), `retrieved_at` from
  `get_answer` (ADR-0037), the walk of pages that refuses at its bound and the stated bound of
  requests per call (ADR-0034, amendment 2026-11-24; ADR-0061, decision 8), credential and data
  names kept for each source (ADR-0040), the entry's names (ADR-0063, decision 7), a release as
  upstream states it (ADR-0060, decisions 2 and 8), and a catalogue on another origin of the
  publisher, which goes as its files go, through the one client without its credentials and under
  its one limiter (ADR-0060, decision 8; https://github.com/xippios/sdk-core/issues/610).
- **§5, errors**: the refusal that says nothing was sent and the check of a list (ADR-0045 and
  ADR-0053, amendments 2026-11-24), one answer for "no data" per kind of task, with a period not
  yet released answered by §4's case of one period (ADR-0041, decision 6) and, from 1.35 on, a
  list under a record that upstream lacks and a period outside what upstream holds (ADR-0061,
  decision 6, amendment 2026-12-28; `Adopting core 0.5.6`, item 5), one refusal that names
  the first problem (ADR-0061, decisions 6 and 7), a refusal after another operation's read that
  names that read (ADR-0054, amendment 2026-11-22), and `request_description` in a shared
  package's messages about an answer (ADR-0043, decision 6; ADR-0065, decision 3).
- **§6, the HTTP client**: a write and a billed read sent once (ADR-0011, amendment 2026-11-24;
  ADR-0061, decision 10), `get_answer` the one reader of JSON and `request("DELETE", ...)` in place
  of `delete_json` (ADR-0037), the cache by path prefix (ADR-0040; ADR-0061, decision 11), a
  download's `params=` and `headers=` (ADR-0040), the quota policy's own headers and window and no
  `pause_cap` (ADR-0037), and one read timeout (ADR-0059).
- **§7, configuration**: one key class (ADR-0059), the tenants' registry without `validate=`,
  `hints=` and `NO_TENANT_TASKS` (ADR-0036), the tool set's names (ADR-0063, decision 2), and the
  code that several sources share for one key in their publisher's shared package and never in
  core (ADR-0065, decisions 1 and 3; ADR-0032, decision 1).
- **§8, MCP**: a tool set alone builds a server and is checked when it is built, a paged cap only
  for a task that takes no `start`, one entry, the adapter's refusal and the host's reading
  (ADR-0063, decisions 1 to 7; ADR-0061, decision 9), a tool's description and its bound (ADR-0063,
  decision 9), a write tool's preview in every call (ADR-0050), a stated bound of requests in
  the tool's description, about two dozen before the client's retries (ADR-0061, decision 8), and
  the answer that the response cache holds for a paged continuation, one under its bound within
  its path's lifetime (ADR-0061, decision 9; https://github.com/xippios/sdk-core/issues/608).
- **§10, testing**: the family check's contract tests and what a source no longer tests (ADR-0063,
  decision 8), a reading's form and a value set held offline (ADR-0060, decision 9; ADR-0061,
  decisions 3 and 12), the key class's slug (ADR-0040;
  https://github.com/xippios/sdk-core/issues/526), the built-answer check (ADR-0064), with a
  recorded body that no route serves and no `classify` reads an input of the test (ADR-0064,
  decision 3; https://github.com/xippios/sdk-core/issues/609), the plugin's `ENV_VARS` and the
  checks that keep what a source uses (ADR-0035), and the recorder (ADR-0066).
- **§12, versioning and releases**: a dependency on a publisher's shared package and the sections
  that bind one (ADR-0021, amendment 2026-11-24; ADR-0065, decision 3), sdk-template's own
  `CHANGELOG.md`, which names the tag whose file holds its older sections (ADR-0068, decision 5;
  https://github.com/xippios/sdk-template/issues/300, part 4), and how a release run that fails
  is finished, the remedy of the race where a release has a `pypi` stage (ADR-0069).
- **§13, repository hygiene**: a workflow carries no comment but the version after a pinned action
  (ADR-0039, decision 7, amendment 2026-11-24; https://github.com/xippios/.github/issues/111).
- **§14, the boundary of a source package**: the six sentences, word for word (ADR-0060).
- **§15, adoption**: the adoption's items stand here once, and route (3) leaves (ADR-0068,
  decision 4; ADR-0039, amendment 2026-11-24), and the copies of code with one consumer follow the
  record of core's scope (ADR-0059, decisions 2, 5 and 8).

Core 0.5.1, a patch, changes the conventions' text alone and raises them to 1.31. Both of its
clauses permit and ask nothing new of a source: §2 lets a package default to a smaller page than
upstream in three cases (ADR-0060, decision 8, amendment 2026-12-02), and §3 names a fixed table of
a report's layout as the third reading in the one exception of a record that a package shapes
itself (ADR-0060, decision 7, amendment 2026-11-29). So 0.5.1 has no part of its own here: a source
that applied 1.30 adopts nothing, its bound `~=0.5.0` admits the patch, and a source that adopts
0.5.0 once v0.5.1 stands applies 1.31 and names it in its fragment.

Core 0.5.2, a patch, adds `put_json` and `patch_json` beside `post_json` and raises the conventions
to 1.32, whose §6 has a write wrapper send through the writer of its method (ADR-0071). It refuses
nothing, so it has no part of its own here either: a source that sends no `PUT` and no `PATCH`
adopts nothing, its bound `~=0.5.0` admits the patch, and a source that adopts 0.5.0 once v0.5.2
stands applies 1.32 and names it in its fragment. A source whose wrapper sends a `PUT` or a `PATCH`
moves it onto `put_json` or `patch_json`, which needs 0.5.2 at least, and decodes its answer
through neither `request` nor `decode_json` (§6). It then takes `core_version=0.5.2`, so
`xippios-core~=0.5.2` and each of its extras likewise, the form `~=X.Y.Z` that §12 gives where
patch Z shipped what the source adopts, still one minor (ADR-0039, decision 1): a source already
on 0.5.0 raises its bound by §15's route (1) with its `uv.lock`, and one that moves a wrapper in
its adoption of 0.5.0 names `~=0.5.2` in item 1 and in item 17's fragment.

Core 0.5.3, a patch, changes the records and the documents alone and raises the conventions to
1.33: they, the review checklist and the definition of done bind the `sdk-*` repositories, and the
host `xippios-mcp`, no public package of the family, keeps its own (ADR-0072). It refuses
nothing and asks nothing of a source, so it has no part of its own here either: a source adopts
nothing, its bound `~=0.5.0` admits the patch, and a source that adopts 0.5.0 once v0.5.3 stands
applies 1.33 and names it in its fragment.

Core 0.5.5, a patch, changes the records, the documents and the words of one refusal of a tool
set, and raises the conventions to 1.34: §1 names `start` and `limit` for a part of one answer
that the package cuts itself and `include_<field>` for a field that it leaves out unless asked,
§8 makes each such part one run of the task and lets a task cut a long value by them for every
caller, and §3 reads a MIME message's `text` from its first `text/html` part where it has no
`text/plain` one, with `text_from` beside it (ADR-0073). It refuses nothing that a source does,
so it has no part of its own here either: a source adopts nothing, its bound `~=0.5.0` admits the
patch, and a source that adopts 0.5.0 once v0.5.5 stands applies 1.34 and names it in its
fragment.

Core 0.5.6, a patch, adds the look-up of a code that upstream added later and a keep of parsed
values, and raises the conventions to 1.35. It refuses nothing that a source does, a source's
bound `~=0.5.0` admits the patch, and a source that adopts 0.5.0 once v0.5.6 stands applies 1.35
and names it in its fragment. Its changes ask something of a source's own package, so they stand
in a section of their own at the end of this part, `Adopting core 0.5.6`.

### Every source

- **Item 1, the core floor**: `core_version=0.5.0`, so `xippios-core~=0.5.0` and each of its
  extras likewise, or `core_version=0.5.2` and `~=0.5.2` for a source that moves a wrapper onto
  `put_json` or `patch_json` (above), or `core_version=0.5.6` and `~=0.5.6` for one that calls a
  name that 0.5.6 adds (below), from PyPI, with `uv.lock` updated. A dependency on another
  source package or on a publisher's shared package takes its minor on core 0.5.0, released
  first (§12; ADR-0021; ADR-0065, decision 3). The environment then takes every extra,
  `uv sync --all-extras`: a `uv sync` or a `uv run --exact` without `--all-extras` removes the
  extras, and `uv run --isolated` builds an environment without them, so an isolated `pytest`
  run of a test that imports an extra takes `--all-extras` too, while a plain `uv run` keeps what
  is installed.
- **Item 2, `copier update` to sdk-template 0.5.0**, which renders what the template's changelog
  lists for 0.5.0: among it, a rendered `mcp.py` holds no line that a source edits (ADR-0063,
  decision 7), `reference/README.md` takes the one header of its provenance table (ADR-0062), and
  `pyproject.toml` loses the ini options that core no longer reads (ADR-0035).
- **What the lock's move fails at once.** The family check's eight new tests fail a source that does
  not meet them: `test_family_mcp_build_holds_the_package_contract`,
  `test_family_project_scripts_name_the_entry_points` and
  `test_family_package_re_exports_its_tasks` (ADR-0063, decision 8),
  `test_family_tool_descriptions_stay_under_the_bound` (ADR-0063, decision 9),
  `test_family_read_tasks_start_with_a_read_verb` (ADR-0061, decision 3),
  `test_family_readings_stand_beside_their_text` (ADR-0060, decision 9),
  `test_family_key_class_names_the_package_s_own_slug` (ADR-0040) and
  `test_family_code_names_are_declared_on_the_model` (ADR-0067, decision 8), which takes the place
  of `test_family_country_codes_are_named_in_the_answer`, while
  `test_family_fetched_md_agrees_with_the_snapshot` leaves (ADR-0062, decision 9). A paged cap for
  a task that takes `start` fails the tool set when `mcp.py` builds it, and so every test that
  imports the server (ADR-0063, decision 3).
- **The names that left**, each failing a source at its import or its call until the port stands,
  with what takes its place in the changelog entry that names it:
  - the client's: `get_json`, `delete_json`, `request(raise_on_error=)`, `Timeouts`, `decode_text`,
    `decode_csv`'s response branch and `delimiter=`, `decode_json` from the lists, `QueryKeyAuth`,
    `HeaderKeyAuth`, `BearerAuth`, `BasicKeyAuth`, `RenewingBearerAuth(margin=)`, the client's
    `async with`, `RetryPolicy(retry_non_idempotent=, retry_transport_errors=)`,
    `QuotaPolicy(pause_cap=)`, the policy's default headers and window, `MemoryCache(ttl=)`,
    `ClientConfig.cache_filter`, and `register_data_name` and `register_credential_name` without
    `source=`;
  - the walk's and the lists': `paginate_offset` and `collect`, `QueryTooLarge(bound=)`,
    `closest(cutoff=)`, the unread members of `PackagedCodes`, `names_codes(separator=)`,
    `UNNAMED_CODES`, `naive_time`, `load_table` and `load_csv`;
  - the server's: the slug forms of `build_server` and `register_tasks`, `serve_tenants`,
    `is_write_server`, `is_loopback_only`, `build_parser(server=)`, `ResultCap` from
    `xippios.core.mcp`, `NO_TENANT_TASKS`, `list_task(source=)`, `Tenants(validate=, hints=)` and
    the noun of `TenantLock`, which `Tenants(noun=)` takes;
  - the testing support's: `record_sync`, `send_once_sync`, `record_task`, `record_task_sync`,
    `array_key=`, `mount_fixture`, `assert_write_tools(source=, preview_reads=)` with its write
    server, `assert_time_between(slack=)`, `assert_list_current` from the list of
    `xippios.core.testing`, and the ini options `xippios_placeholder_key_envs` and
    `xippios_package`;
  - the refresh frames': the overloads and the six keywords of `run`, `Enumeration.values` and
    `.key`, `render_enums` from `xippios.core.reference`, `Credentials`, `quota_wait`,
    `Page.keep_recorded`, `Page.origin`, `--out`, `indent`, `load_json`, now `read_json`, and
    `compare_fetched`;
  - `xippios.core.data_gov`, which a publisher's shared package holds (ADR-0065, decision 1).
- **What a source does by hand**, each by the changelog entry that names it, the files on its
  issue:
  1. Each wrapper reads JSON by `get_answer`, takes `answer.payload` and hands `answer.retrieved_at`
     to its task's `ResultMeta` (ADR-0037). A live test that holds `meta.retrieved_at` to the
     test's own window with `assert_time_between` fails where the run's cache serves an answer
     that an earlier test stored, since a kept answer's time is when it was stored and a task
     dates its answer by the oldest of its reads, so the test checks the time as the task dates
     it: equal to the oldest of the call's reads, or no later than the call's end and no earlier
     than the cache's lifetime before its start (§4; ADR-0037, decision 5;
     https://github.com/xippios/sdk-core/issues/479).
  2. Each refusal before a request says `Nothing was sent.`, a loop over codes becomes one call of
     `check` with the list, and a check of a download's `dest` gives way to `check_dest`
     (ADR-0045, ADR-0053).
  3. Each tool's description stays under 1,000 characters, what an argument needs moved to its
     line under `Args:` (ADR-0063, decision 9).
  4. `tasks.py` declares what `mcp.py` held, `MCP_INSTRUCTIONS`, `MCP_BOUND_INSTRUCTIONS`, the two
     option hooks and `MCP_LOOPBACK_ONLY`, and `MCP_CAPS` holds no paged cap for a task that takes
     `start` (ADR-0063, decisions 3 and 7).
  5. The source's own tests of the package contract, of its entry points, of the re-export of its
     tasks and of what core's adapters and entry answer leave, and so does its live probe of
     upstream's base URL beside each task's smoke test (ADR-0063, decision 8).
  6. `_client.py` declares its secret variables in `ENV_VARS`, which the plugin reads (ADR-0035),
     sends its key by `KeyAuth` with its location and its name (ADR-0059), a query key with
     `source=` (ADR-0040), and sets one read timeout where it set `Timeouts`.
  7. A record's code field declares its packaged list or its label field by `NamedBy`, and a
     task's facts about its answer go to `meta.notes` (ADR-0067).
  8. A write task's docstring names the read that shows whether a failed write was applied, and a
     client whose reads upstream bills takes `RetryPolicy(max_attempts=1)` (ADR-0011).
  9. A walk of offset pages is one `fetch_pages` with its bound, and the tool's description, the
     task's docstring before `Args:`, states the most requests of a call, retries counted
     (ADR-0034; ADR-0061, decision 8).
  10. A read-only source of public data gives its client core's cache with a lifetime per path
      prefix (ADR-0040; ADR-0061, decision 11).
  11. The reference script declares a `Lists`, the snapshot script fetches through core's client,
      and the first refresh on this core writes `FETCHED.md` whole, in its form 2 (ADR-0062).
      A count of a snapshot run's most requests takes at most 22 a page and one a keyed sample:
      the frame sends each request once through the client, whose retries never apply, asks a
      page once more at most, after a network error, a 5xx or a 429 that the client gives a
      wait, and follows at most ten redirects on the page's host in each attempt, while a
      renewing auth's token requests and its one resend come beside them (ADR-0062,
      decision 4). A page that answers 401 or 403 has its row under `Not fetched` with its
      status and host and no size or hash, so its body may differ from run to run while
      `--check` holds (ADR-0062, decision 7). After a reference refresh the records, not the
      files, tell what changed: the frame writes each list it fetched, the provenance table and
      `enums.py` again with the new fetch time and prints each list's count of records alone,
      so a refresh that changed no record still leaves a diff in each, and §12 asks a pull
      request of its own only for a changed record
      (https://github.com/xippios/sdk-core/issues/592). A script that wraps a frame tells a
      run that fetches nothing by what the frame reports, the line of the requests sent that a
      run prints once it began to fetch, never by the literal `--render-only`: the frame's
      parser takes `--render` as the same option, and `--help` and a refused `--only` fetch
      nothing either (https://github.com/xippios/sdk-core/issues/591).
  12. A script that records and the one-off recordings call `record` and `send_once`, sync under
      their plain names or awaited by `async_fn`, and a recording names a secret once, `Scrub`
      covering its encoded forms (ADR-0066).
  13. `tests/test_built_answers.py` keeps its collecting line alone, its empty `READERS` and
      `ALLOWED` with the comment above them deleted where a render wrote them, and each place the
      check fails takes a kind of §10 or the input's sentence (ADR-0064). A publisher's shared
      package collects the same check, so a test of its own that builds an answer takes the
      mark there too (§10; ADR-0065, decision 3).
  14. Each way of ADR-0061 and each sentence of ADR-0060 that the source does not meet yet: a
      renamed read task, a reading beside its text, the arguments in upstream's order, a printed
      time read naive, and the tasks that fix filters, sorts, ranks or cuts left (§14).
  15. Code that core removed for its one consumer is copied in from `v0.4.1` by that consumer,
      `git show v0.4.1:<path>`: `naive_time` from `src/xippios/core/models.py`, `load_table` and
      `load_csv` from `src/xippios/core/reference.py`, `validate=` and `hints=` of `Tenants` from
      `src/xippios/core/tenants.py`, and `record_task` with `record_task_sync` from
      `src/xippios/core/testing/record.py`, each listed in the PR with the record that moved it
      (§15 item 3; ADR-0059, decision 2).
  16. A source behind a publisher's shared package imports the gateway's names from it, declares
      it with one minor through the template's answer, and deletes its tests of the gateway's
      own answers, the 429 cases and the quota policy's headers among them, which the shared
      package holds (ADR-0065, decisions 1 and 3; §12). The shared package's gateway names the
      request of each of its three messages about an answer, the refusal of a key, the answer
      to a spent rate limit and the answer for an unknown route, with `request_description`,
      as §5 asks of a source's `classify`, though they came from core word for word (ADR-0030,
      decision 4; ADR-0043, decision 6; ADR-0065, decision 3). A package that builds on the
      script frames, a shared package's kit of the snapshot frame say, keeps them out of its
      root's imports, so that a source's run time loads no frame, as `xippios.core` keeps
      `xippios.core.refresh` out of its own (ADR-0062, decision 1).
  17. The adoption's `breaking` fragment names the core bound `~=0.5.0`, or `~=0.5.2` where the
      source moves a wrapper onto `put_json` or `patch_json`, or `~=0.5.6` where it calls a name
      that 0.5.6 adds, the template's tag `v0.5.0` and conventions 1.30, 1.31 once v0.5.1
      stands, 1.32 once v0.5.2 stands, 1.33 once v0.5.3 stands, 1.34 once v0.5.5 stands, or 1.35
      once v0.5.6 stands, and each change of the first list that the adoption brings to its
      callers has its entry among the adoption's fragments (§15 item 9).

### Adopting core 0.5.6

Core 0.5.6 only adds. A source whose lock moves to it and that changes nothing keeps its answers,
its messages and its tests, and its `check` refuses a newer code as before. It takes up the items
below in a release of its own, in which it applies conventions 1.35 and names the version in the
adoption's fragment, which is `changed`, since it brings no core minor (§15 items 8 and 9). A
source that calls `look_up`, `UnknownCode.from_live_list` or `ParsedKeep` takes
`core_version=0.5.6`, so `xippios-core~=0.5.6` and each of its extras likewise, the form that §12
gives where patch Z shipped what the source adopts, still one minor (ADR-0039, decision 1): a
source already on 0.5.0 raises its bound by §15's route (1) with its `uv.lock`, and one that calls
one of them in its adoption of 0.5.0 names `~=0.5.6` in item 1 and in item 17's fragment.

The conventions' rules changed since 1.34 stand in §1, §2, §4, §5, §6, §10 and §12, and each item
below names its sections and the record that its sentences cite. An item says what a source does in
its own package, who leaves it, and the entry for the change that a source's callers see.

1. **A code that upstream added later is looked up**
   (https://github.com/xippios/sdk-core/issues/686; ADR-0074, decisions 1 to 4; §4, §5). Where
   upstream serves a packaged list, a task awaits `look_up(param, value, fetch)` of the list's
   declaration in place of `check`: `fetch` is the list's own wrapper, and `hints=`, `otherwise=`,
   `closest=` and `reason=` stay as `check` takes them. A code that the packaged list holds sends
   nothing, and one that it lacks, a mistyped one among them, sends one request for upstream's list
   and none again for the day that core keeps it, counted from the time it was read (decision 1).
   Where that list holds the code, the task goes on with it as the caller gave it, and a data task
   takes no argument for the look-up (decision 1). A value of `hints=`, one of the other type and an
   empty list are refused as `check` refuses them (decision 1), but once the call's task awaited
   another task that `names_codes` decorates, whose requests core does not see, such a refusal says
   `This call read no list.` in place of `Nothing was sent.` where the call read none (decision 2).
   A code that upstream's list lacks
   too is refused with `UnknownCode`, which names the list as upstream serves it with the day it was
   read, says what the call sent, names the closest codes of that list and holds no sentence on a
   list out of date (decision 2). The task carries `names_codes`, by which `meta.names` names an
   admitted code of the request and of the records, so that no answer is withheld for it and no note
   says that it has no name, while a list kept from an earlier call names no code by itself
   (decision 4). The task makes its synchronous checks first, awaits its look-ups one after the
   other, and only then sends its own requests, and no refusal of the call says `Nothing was sent.`
   once a look-up sent its request (decision 2). Its description counts one more request for each
   list (§8). A task that awaits other decorated tasks looks its codes up itself first, so that its
   refusal still says truly that nothing else was sent. The kept list is one for the whole process,
   so a source with several tenants looks no code up in a list that differs between them (§7). A
   source that has no list of upstream's to read keeps `check` and leaves this item (decision 3).
   The source's tests follow: one that pins the refusal of a newer code changes its words to those
   above, and one that passes a code outside the packaged list mounts the list's recording, since
   such a code costs a request. Entry: under `changed`, the tasks that admit a newer code, their
   refusal's words and the one request more.
2. **The refusal of a code that a live list lacks** (https://github.com/xippios/sdk-core/issues/684;
   ADR-0074, decision 2; §5). A source that checks a code against a list that it does not package
   and reads from upstream itself raises `UnknownCode.from_live_list`, which names the list as
   upstream serves it with the day it was read, says in the source's words, `sent=`, what the call
   sent, names the closest codes that the source hands it, `closest=`, and holds no sentence on a
   list out of date (decision 2). `look_up` raises it by itself, so a source that checks its codes
   against packaged lists alone leaves this item. Entry: under `changed`, the refusal's words.
3. **`origin` on a list task** (https://github.com/xippios/sdk-core/issues/745; ADR-0074,
   decision 5; §1, §4). A list task over a packaged list may take `origin`, the eighth word for an
   argument that upstream does not take and the one way in which such a task reads upstream's list
   on request (decision 5). It is keyword-only and has two named values: `packaged`, the default,
   answers from the packaged list as before, with no request and no key, and `upstream` reads the
   list through its wrapper, keeps it a day and sets `meta.retrieved_at` to the time it was read
   (decision 5). Core hands out no list that a look-up kept, so the source keeps this one itself, in
   the response cache with a day as the lifetime of the list's path or in a `ParsedKeep` (item 4). A
   list task that filters by a code of another packaged list checks it with the synchronous `check`
   under `origin="packaged"`, which sends no request and needs no key, and with `look_up` under
   `origin="upstream"` (ADR-0074, decisions 3 and 5). No task has to offer `origin`, so a source
   leaves this item as long as no caller needs it (decision 5). Entry: under `added`, the argument
   and the tasks that take it.
4. **A parsed value stays in a `ParsedKeep`** (https://github.com/xippios/sdk-core/issues/685;
   ADR-0075; §6, §10). A source that keeps a value parsed from upstream's answer or file between
   calls keeps it in a `ParsedKeep(lifetime=..., maxsize=...)`, as the `Answer` that its wrapper
   returns, and in no holder of its own (decision 1). It names the key by all that the value depends
   on and asks the keep before its request, so that a hit sends nothing and parses nothing
   (decision 2). It states both bounds, which have no default: the lifetime in seconds, counted from
   the answer's `retrieved_at`, and the count of values, beyond which the one kept first leaves
   first (decision 3). The lifetime is no shorter than the one that the response cache gives the
   same path, and a path that the cache keeps for the life of the process, `None`, gets a number of
   seconds there first (decision 3). A hit hands out the kept value itself, with the `retrieved_at`
   that it was kept with, so a task that changes the value copies it first (decision 4). The testing
   plugin clears every keep before and after each test not marked `live` (decision 5), so a fixture
   that cleared the source's own holder leaves with the holder. A source that keeps no parsed value
   leaves this item. Entry: under `changed`, the tasks whose second call answers from a kept value,
   with its lifetime, and none where the source's own holder kept it as long.
5. **A list under a record that upstream lacks** (https://github.com/xippios/sdk-core/issues/637,
   https://github.com/xippios/sdk-core/issues/628; ADR-0061, decision 6, amendment 2026-12-28; §5).
   A list task whose argument names the one record that its list is under, one that no packaged list
   holds, raises `NotFoundError` where upstream says that it holds no such record, by a 404 or a
   refusal that names it, whatever the refusal's HTTP status, and answers the empty list with a note
   where upstream answers for it with an empty list alone, while a filter or a lookup of several
   names is no such argument (point a). It also raises `NotFoundError` where the call reads
   upstream's own list of such records and that list lacks the record, though no task has to read it
   for this answer, and a code that a look-up refuses stays `UnknownCode` (point b). For a record
   that a packaged list holds, it raises `NotFoundError` where upstream says that it holds none, and
   answers the empty list, which owes no note, where upstream answers with an empty list alone
   (point c). A packaged table that no `check` declares is a packaged list for that answer and for
   §5's rule on a code that the packaged list holds and upstream's live answer lacks (point c). For
   a period outside what upstream holds, a list task answers the empty list with a note that names
   upstream's answer, while a period that upstream has not released stays §4's case (point d). No
   source's answer changes by these rules, as the record says, so a source leaves its list tasks as
   they are and holds each new one to them. Entry: none, since its callers see no change.
6. **Two marks of a built answer** (https://github.com/xippios/sdk-core/issues/740,
   https://github.com/xippios/sdk-core/issues/750; ADR-0043, decision 5, amendment 2026-12-29; §10).
   A recorded answer that a test hands to `classify` in memory under another address, for a state
   upstream was not seen in there, is marked `kind 4`, and its mark says that upstream was not seen
   to answer so there (point a). A body composed in a shape upstream sends, in a form that it
   neither documents nor was seen to send, is marked `kind 5` where the test shows that the code
   under test leaves it (point b). A source changes the mark of a test of either case that names
   another kind, `kind 3` to `kind 4` for a recorded answer under another address, as the change's
   Hand-apply note has it, and leaves every other mark. The check that reads the marks keeps its
   code and takes any kind, so the review alone finds such a mark. Entry: none, since its callers
   see no change.
7. **The jobs of the live workflow** (https://github.com/xippios/sdk-core/issues/763; ADR-0032,
   decision 6, amendment 2026-12-29; §10). The `live.yml` that sdk-template 0.5.1 renders holds the
   live tests in the job `live`, with `contents: read`, and a second job, `restart`, which alone
   holds `actions: write` and reads no secret. `live` asks the upstream once before its tests and
   skips them where the upstream's gateway refused the runner, and `restart` then starts the
   workflow anew, or ends red after the third refusal in a row. A source takes the file by its
   update to sdk-template 0.5.1 and changes nothing in it by hand, while what its `README.md` says
   of the workflow follows the Hand-apply note of that release of the template. A source whose
   secrets differ keeps both jobs and hands its secrets to the pytest step of `live` alone. A source
   on an earlier tag of the template leaves this item until that update, since §10 count no jobs and
   its one job `live` meets them. Entry: none, since its callers see no change.
8. **The live run that a release cites** (https://github.com/xippios/sdk-core/issues/769; ADR-0076;
   §12). A release's pull request cites no run of `live.yml` whose pytest step was skipped, as on a
   runner that the upstream's gateway refused, even where the run ended green: its log holds no line
   `requests sent by the live run: <n>`, which core's testing plugin prints in that step after the
   live tests (decision 1). The release waits for the next nightly or one more dispatch, and the run
   that the job `restart` starts is such a dispatch (decision 1). A source takes `/release-prep`,
   whose step 3 tells the live run by that line, by its update to sdk-template 0.5.1 and changes
   nothing in it by hand, while what its other files say of the live run follows the Hand-apply
   notes of that release of the template. A source on an earlier tag of the template leaves this item
   until that update, since its workflow skips no pytest step. Entry: none, since its callers see no
   change.
9. **The live workflow's question to a dependency's host**
   (https://github.com/xippios/sdk-core/issues/777; ADR-0033, decision 1, amendment 2026-12-29; §2).
   The job `live` of item 7 asks the address of each source that the package depends on, as it asks
   the package's own, with one request in a run, before its tests and without a credential. §2 names
   that request as the workflow's, sent by no task and no client, and the rest of its sentence
   stands: the source sends nothing to a host that its dependency sends to, and reaches that host
   through the dependency's tasks alone. A source that depends on another takes the question by its
   update to sdk-template 0.5.1 and changes nothing in `live.yml` by hand, while what its other
   files say of the question follows the Hand-apply notes of that release of the template. A source
   that depends on no other source leaves this item, and so does one on an earlier tag of the
   template until that update, since its workflow asks no address. Entry: none, since its callers
   see no change.

The lock's move to 0.5.6 fails no test of a source, since the release makes no check of
`xippios.core.testing` stricter (§12; ADR-0058, decision 2). The family check, the recorder, the
replay and the check of the marks are those of 0.5.5. The testing plugin gains two fixtures that
run around every test not marked `live`: one empties every `ParsedKeep`, the other forgets every
list that `look_up` kept. Both reach only what 0.5.6 brings, so they change nothing for a source
that calls neither. In a source that does, no such test finds what an earlier one kept, so a test
of a second call makes the first one itself.
