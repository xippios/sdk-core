# ADR-0061: The one way of each feature

Status: Accepted · Date: 2026-11-24 · Decided by https://github.com/xippios/sdk-core/issues/474 · Decision 4 changed in part by ADR-0073 (2026-12-19) · Decision 4 changed in part by ADR-0074 (2026-12-28) · Amended 2026-12-28 by https://github.com/xippios/sdk-core/issues/746

## Context

The twelve sources of the family serve the same features in different ways. Several values of a
filter are a list in one source and a comma-separated text in another; a read task's verb is one
of eight, and `list_` names a packaged list, a live list or one page; a row count is `n` in three
sources and a range is `start_year` and `end_year` in three and `since` and `until` in four;
"no data" is an empty list in one task and `NotFoundError` in its neighbour; two sources gather
every problem of a call into one refusal with code of their own; a tool call over MCP spends 24
requests in one source and 100 in another; a tool is paged in one source where its second run
sends a request and unpaged in another where it would send none. An agent that has learnt one
source cannot carry what it learnt to the next, and each adoption judges the same question again.

https://github.com/xippios/sdk-core/issues/474 decided that a second record, beside the boundary
of ADR-0060, holds the twelve ways, one decision each, and that the conventions state each in the
section of its subject, so that a rule can be quoted alone with its decision. Of the twelve, the
conventions held only the two meanings of `since` (ADR-0052). The family check takes the one way
that a test can hold whole, the verbs of decision 3; the others are the review's. The
maintainer's answer on https://github.com/xippios/sdk-usda-esr/issues/60, part 1, the interview of
sdk-usda-esr's adoption, read decision 5 for the family on the same day.

## Decision

1. **Several values of one filter are a list.** An argument that takes several values of one
   upstream filter takes a list, which the package joins as upstream wants them. A
   comma-separated text is no argument form.
2. **A filter of the package's own only where upstream has none.** A package filters after the
   fetch only where upstream offers no filter of its own. The filter is named after upstream's
   field that it reads, compares by equality or by prefix, and its docstring says that the
   package filters after the fetch. `search` on a `list_` task stays core's `matches` (ADR-0041).
3. **Six verbs, each with one meaning.** `list_` names a list of upstream's records of one kind;
   `get_` one record, or the answer of one data operation; `search_` and `count_` upstream's own
   search and count operations; `download_` a file written to a path; and a write takes `create_`,
   `update_`, `delete_` or upstream's own verb. A read task's name therefore starts with one of
   the five read verbs, `list_`, `get_`, `search_`, `count_` or `download_`, and the family
   check's `test_family_read_tasks_start_with_a_read_verb` fails every task of `tasks.__all__`,
   bulk or not, whose name starts with none. Six tasks of three sources fail it today:
   sdk-cashctrl's four `export_` tasks, which write a file to `dest`, sdk-usda-wasde's
   `read_report_text` and sdk-x's `lookup_users`.
4. **Five words for a package's own arguments.** An argument that upstream does not take is one
   of five words: `search` on a list task; `since` alone for a vintage taken back; `since` and
   `until` for the inclusive bounds of dates or periods (ADR-0052); `start_<period>` and
   `end_<period>` for a series that the package assembles; and `dest` for a download's path. A
   tenant comes first and `confirm` last. An argument that upstream takes keeps upstream's name
   (ADR-0028, decision 2).
5. **One order of arguments within a source.** Within a source one concept stands at one
   position in every task. The arguments that identify a record are positional, in the order of
   upstream's path, and every optional filter and every other argument of the package's own is
   keyword-only, as the invented source `example` takes `get_series(region_code, year, *,
   unit=None)` and sdk-usda-esr will take `get_exports(commodity_code, market_year, *,
   country_code=None)` (https://github.com/xippios/sdk-usda-esr/issues/60, part 1). A tenant keeps the place
   that decision 4 gives it, first and positional, since it names the upstream account that the
   path is under, and the arguments after it follow that order, as `example` takes
   `get_balance(tenant, account_id, *, as_of=None)` for its tenant `acme`. Over MCP and HTTP
   nothing changes, since a tool and a route take their arguments by name, and a Python caller by
   position rewrites its call. No test holds it, since it would fail positional signatures in the
   sources before each has its order.
6. **One answer for "no data" per kind of task.** A task that returns a list answers no data
   with the empty list, and a task that returns one record raises `NotFoundError`. A period that
   upstream has not released is `NotFoundError` where the package knows the latest release
   (ADR-0041, decision 6).
7. **One refusal names the first problem.** A refusal of the call as given names the first
   problem that it finds, in core's words, and a package gathers no list of every problem into
   one refusal. The collectors of sdk-cashctrl and sdk-comtrade leave at their adoptions.
8. **A stated bound of requests per call.** A task that spends more than one request states in
   its tool's description, the text of its docstring before `Args:` (ADR-0063, decision 9), the
   most requests that one call can spend, retries counted, and one tool call over MCP sends at
   most about two dozen requests before the client's retries, as a walk of 24 pages spends 96
   at the client's default of four attempts.
9. **A paged cap only where a continuation costs upstream nothing.** A tool takes
   `ResultCap(paged=True)` only where a second run of its task sends upstream no request, an
   answer of a packaged table or one that the response cache holds. This tightens ADR-0047,
   decision 2, whose second run that "costs little" becomes one that costs upstream nothing. An
   answer that the response cache holds is one under `cache_max_bytes` within its path's
   lifetime, so a continuation within that lifetime sends no request, and a tool whose answer
   can pass the bound stays unpaged unless the source raises the bound and says why in its
   `CLAUDE.md` (ADR-0040, decision 3; https://github.com/xippios/sdk-core/issues/608).
10. **A billed read and a write are sent once.** A request that upstream bills and a request that
    writes are sent once, and the error of a write that failed says that its outcome is unknown.
    This changes ADR-0011 for a write and a billed read. Core's client takes the write's half by
    the change that https://github.com/xippios/sdk-core/issues/480 decided, and a source with
    billed reads sets `RetryPolicy(max_attempts=1)` on its client.
11. **Core's response cache in a read-only source of public data.** A read-only source of public
    data gives its client core's response cache, and a client that takes none says why in one
    sentence of the source's `CLAUDE.md`: private data, or a billed page whose age matters.
12. **A value set written by hand is held by an offline test.** A value set that a package writes
    by hand from upstream's document, an enumeration or a table of allowed values, is held by an
    offline test that reads it against the document under `docs/upstream/`.

## Consequences

- Conventions §1 state decisions 3 and 4, §2 decisions 1, 2 and 5, §5 decisions 6 and 7, §6
  decisions 10 and 11, §8 decisions 8 and 9 and §10 decision 12 and the family check of
  decision 3, each in one sentence that cites its decision here.
- ADR-0047 and ADR-0011 each take one sentence that points here; their other decisions stand.
- The ways bind a source from its adoption of core 0.5.0, which takes what the source does not
  meet yet, named by source and file in the release's changelog. By the alignment of the twelve
  sources that this record answers: decision 1 changes sdk-comtrade's comma-separated texts;
  decision 2 sdk-usda-gats and sdk-eurostat; decision 3 the six tasks above; decision 5 a call
  by position of an optional filter or an argument of the package's own in every source, and a
  concept at two positions in sdk-usda-psd, sdk-usda-esr, sdk-comtrade, sdk-x, sdk-eurostat and
  sdk-usda-gats; decision 6 sdk-usda-nass, sdk-usda-esmis and sdk-usda-esr; decision 7
  sdk-cashctrl and sdk-comtrade; decision 8 sdk-usda-psd, sdk-usda-esmis, sdk-usda-nass and
  sdk-cashctrl; decision 9 each source whose paged tools send a request on a second run;
  decision 10 sdk-x, sdk-cashctrl and sdk-google-mail; decision 11 sdk-usda-esmis, sdk-usda-esr,
  sdk-usda-psd, sdk-comtrade and sdk-usda-nass; decision 12 sdk-cashctrl, sdk-x, sdk-google-mail
  and sdk-usda-esmis.
- A way that a test cannot hold, the order of decision 5 or the bound of decision 8, is judged
  in review against its decision.

## Amendment 2026-12-28

Amended by https://github.com/xippios/sdk-core/issues/746: beside decision 6's one answer for "no
data", a list under one record that upstream lacks answers as upstream does, in the four points
below.

(a) **A list under one record.** A list task whose argument names the one record that its list is
under raises `NotFoundError` where upstream says that it holds no such record, by a 404 or a
refusal that names it, whatever the refusal's HTTP status, a 400 or a 200 with a problem in its
body among them. It answers the empty list with a note where upstream answers for a record that
it lacks with an empty list alone, since the caller cannot tell such a record from one with
nothing under it. A filter of a list and a lookup of several names are no such argument, so that
such a lookup keeps upstream's page also where upstream found none of the names, as the
maintainer decided for sdk-x
(https://github.com/xippios/sdk-core/issues/637#issuecomment-7341890982).

(b) **Upstream's own list.** Upstream says so too where the call reads upstream's own list of such
records and the list lacks the record, as the four list tasks of sdk-faostat read the list of
domains after an empty answer
(https://github.com/xippios/sdk-core/issues/637#issuecomment-8063442589) and as decision 8 of
ADR-0041 has a code that upstream dropped. No task has to read such a list for this answer. A
code that a look-up refuses before any other request stays `UnknownCode` (ADR-0074, decision 2).

(c) **A packaged list.** A record that a packaged list holds is `NotFoundError` where upstream
says that it holds none (ADR-0041, decision 8), and an empty list alone is no data under a known
record, the empty list of decision 6, which owes no note. A packaged table that no `check`
declares, a table of columns say, is a packaged list here and in that decision's rule on a code
that the packaged list holds and upstream's live answer lacks, as
https://github.com/xippios/sdk-core/issues/637 asked.

(d) **A period.** A period is no such record. A list task answers a period outside what upstream
holds, as an empty 404 or the data's own release list says, with the empty list and a note that
names upstream's answer (https://github.com/xippios/sdk-core/issues/628, which the maintainer
decided on https://github.com/xippios/sdk-usda-esr/issues/88#issuecomment-7193147010). A period
that upstream has not released stays ADR-0041's, decision 6, reading 2.

No source's answer changes by the four points. Conventions §5 state them after the sentences of
decision 6, and each sentence cites its point here. The rest of decision 6 and the other decisions
stand as written.

ADR-0073 (https://github.com/xippios/sdk-core/issues/727), decision 1, changes decision 4 in
part: an argument that upstream does not take is one of seven words, the five above, `start` and
`limit` for a part of one answer that the package cuts itself, a slice of the rows of one record
or of the characters of one text, counted from 0, and `include_<field>`, a `bool` that is `False`
by default, for a field of the answer that the package leaves out unless asked. Its decision 2
keeps the refusal of decision 9 for a task that takes `start`. The rest of decision 4 and the
other decisions stand as written.

ADR-0074 (https://github.com/xippios/sdk-core/issues/745), decision 5, changes decision 4 in part
once more: an argument that upstream does not take is one of eight words, the seven that ADR-0073,
decision 1, leaves and `origin` on a list task, with the values `packaged`, the default, and
`upstream`. The rest of decision 4 and the other decisions stand as written.
