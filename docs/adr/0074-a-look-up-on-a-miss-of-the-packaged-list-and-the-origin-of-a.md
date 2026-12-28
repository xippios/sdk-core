# ADR-0074: A look-up on a miss of the packaged list, and the origin of a list task

Status: Accepted · Date: 2026-12-28 · Decided by https://github.com/xippios/sdk-core/issues/743, https://github.com/xippios/sdk-core/issues/745

## Context

This record changes decision 8 of ADR-0041 in part, and the status of ADR-0041 names it. The rest of ADR-0041 stands as written.

This record changes decision 2 of ADR-0045 in part, and the status of ADR-0045 names it. The rest of ADR-0045 stands as written.

This record changes decision 4 of ADR-0061 in part, and the status of ADR-0061 names it. The rest of ADR-0061 stands as written.

This record changes decisions 2, 4 and 7 of ADR-0067 in part, and the status of ADR-0067 names it. The rest of ADR-0067 stands as written.

This record changes decision 1 of ADR-0073 in part, and the status of ADR-0073 names it. The rest of ADR-0073 stands as written.

ADR-0041, decision 8, refuses a code that the packaged list lacks, since the upstreams that it
speaks of answer an unknown code with an empty result, and ADR-0045 gives core one check for it,
which reads the packaged list alone. A code that upstream added after the list was fetched is
refused by the same check until the package's next release, although upstream serves its data
(https://github.com/xippios/sdk-core/issues/686), and the list tasks answer from the same packaged
list, so a caller cannot find the newer code there either. Two sources hold a row for it,
https://github.com/xippios/sdk-usda-esr/issues/24 and
https://github.com/xippios/sdk-usda-psd/issues/22.

The maintainer decided the way of a data task on https://github.com/xippios/sdk-core/issues/743, a
look-up on a miss with no new argument, over an argument that asks for the look-up and over list
tasks that read upstream's list while the data tasks go on refusing, and the way of a list task on
https://github.com/xippios/sdk-core/issues/745, one keyword with two named values. One record holds
both answers, since both read the list that upstream serves in place of the packaged one. Each of
the fourteen lists that the first question counted in three sources is one request without paging.

ADR-0041 and ADR-0045 hold two amendments each, so a change of either is a record of its own, and
this record holds the changes of ADR-0061, ADR-0067 and ADR-0073 with theirs. Each of the five
points here in a paragraph at its end.

## Decision

1. **A look-up on a miss.** Where a code is not in the packaged list, compared as `check` compares
   it, the task reads the list that upstream serves, once, through the source's own wrapper, keeps
   it a day and goes on with the value as the caller gave it where that list holds the code. A data
   task takes no new argument for it. A code that the packaged list holds costs no request, and a
   code outside it costs one request for its list, a mistyped code among them, however many codes of
   the list the call names, and none again while the list is kept. The day counts from the time the
   list was read, its answer's `retrieved_at` (ADR-0041, decision 9). The request counts in the most
   requests that a call can spend, which the tool's description states (ADR-0061, decision 8), and
   an error of it is the call's error, since neither list then answers for the code. A value that is
   no code starts no look-up: one of the hint table, one of the other type and an empty list are
   refused as before (ADR-0045, decisions 3 and 4). This changes ADR-0041, decision 8, where it
   refuses a code that the packaged list lacks (https://github.com/xippios/sdk-core/issues/743).
2. **The refusal of a code that upstream's list lacks too.** It is `UnknownCode`, which names the
   list as upstream serves it and the day it was read, says what was sent, names the closest codes
   of that list, and leaves out the sentence that the packaged list may be out of date, since
   upstream's own list was read (https://github.com/xippios/sdk-core/issues/684). A task makes the
   look-up where it calls `check`, before any other request of the call, and no refusal of the call
   says `Nothing was sent.` once the look-up sent its request
   (https://github.com/xippios/sdk-core/issues/743).
3. **The synchronous `check` stays.** The look-up stands in core as an awaitable beside `check`, and
   `check` answers as before, from the packaged list alone and with the refusal of ADR-0041,
   decision 8, and its sentence on a list out of date, for a source that has no list of upstream's
   to read. This changes ADR-0045, decision 2, where a value that the packaged list lacks is refused
   with that list's name and fetch date: a source whose upstream serves the list takes the look-up
   (https://github.com/xippios/sdk-core/issues/743, its recommendation).
4. **The answer names a code that the look-up admitted.** Its name is the one that the kept list
   holds for it, read as a packaged list's is, for a code of the request and for the same code in
   the answer's records. So `names_codes` withholds no answer for a code that the look-up admitted,
   and no note says that `meta.names` leaves it out. A record's code starts no look-up, and one that
   the packaged list lacks and no look-up of the call admitted is left out and noted as before,
   whatever a list kept from an earlier call holds, so that the answer of one call does not depend
   on what another looked up. This changes ADR-0067, decisions 2, 4 and 7, where the packaged list
   alone names a code. Its decision 9 stands: the kept list is the same source's list for that
   parameter, as upstream serves it (https://github.com/xippios/sdk-core/issues/686).
5. **`origin` on a list task.** `origin` is the one way in which a list task over a packaged list
   reads upstream's list on request, and no such task has to offer it. It is a keyword-only argument
   with two named values. `packaged`, the default, answers from the packaged list as before, with no
   request and no key. `upstream` reads the list that upstream serves, keeps it a day as decision 1
   has it, and says when it was read, in `meta.retrieved_at`. `origin` is the eighth word for an
   argument that upstream does not take, beside the seven that ADR-0073, decision 1, names. This
   changes that decision, which says seven words, and ADR-0061, decision 4, which says five
   (https://github.com/xippios/sdk-core/issues/745).

## Consequences

- The conventions state each decision once, in the section of its subject: §1 the eighth word, in
  the sentence of ADR-0061, decision 4; §4 `origin` beside the packaged answer and the name of an
  admitted code beside `names_codes`; and §5 the look-up and its refusal beside the refusal of a
  code that the packaged list lacks.
- A source takes the look-up and `origin` in a package of its own, by awaiting its checks and
  handing each its list's wrapper. Until then its `check` refuses a newer code as before, so a
  source that changes nothing keeps its answers.
- A task that sent one request can send one more for each list that it looks a code up in, so its
  description states a bound where it stated none.
- The packaged list is refreshed as before, and the nightly comparison of ADR-0055 still says when
  it differs from upstream's: the look-up reaches a newer code in between and replaces neither.
- What a source pages stays as conventions §8 and ADR-0061, decision 9, have it. A list read by
  `origin="upstream"` comes through the source's wrapper and the client's cache, so its tool may
  page where the response cache holds that answer and stays unpaged where it does not.
- The change only adds, so the release is a patch of core (conventions §12).
