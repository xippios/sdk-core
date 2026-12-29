# ADR-0076: A release's live run told by the line of its live tests' requests

Status: Accepted · Date: 2026-12-29 · Decided by https://github.com/xippios/sdk-template/issues/378

## Context

This record changes decision 4 of ADR-0043 in part, and the status of ADR-0043 names it. The rest of ADR-0043 stands as written.

Decision 4 of ADR-0043 has a source's release cite a green run of `live.yml` on the commit of
`main` that it starts from. When it was decided, the workflow had one job (ADR-0032, decision 6),
which ran its `uv run pytest -m live` step, the pytest step here, in every run, so a green run had
run that step.

From sdk-template 0.5.1 on, the job `live` asks before its tests whether the upstream admits the
runner, and where the upstream's gateway refused the runner, the job skips its pytest step
(https://github.com/xippios/sdk-template/issues/369). Such a run ends without a failure in both of
its jobs at the first and the second try, and red in its job `restart` alone at the third refusal
in a row. So a green run may have run no live test, and conventions §12 and the review checklist
admitted it as a release's live run (https://github.com/xippios/sdk-core/issues/769).

The maintainer decided on https://github.com/xippios/sdk-template/issues/378 that the job of the
tests itself asks, before its pytest step, and that a live evidence is told by the pytest step's
line of the requests sent. Two other ways were weighed there. A job `live` that ends red on the
gateway's page would let no refused run end green, so a green run would have kept its meaning, and
each refusal would leave one red run before its new one. Three jobs, of which a first one asks,
would show the job `live` of a refused run as skipped, but only where the first job's runner was
the refused one, since each job gets a runner of its own.

ADR-0043 holds two amendments, so the change of its decision 4 is a record of its own, to which
ADR-0043 points in a paragraph at its end.

## Decision

1. **A run whose pytest step was skipped is no live run of a release.** The green run of `live.yml`
   that a source's release cites is told by the line `requests sent by the live run: <n>`, which
   core's testing plugin prints in the log of the run's pytest step, after the live tests. A run
   whose pytest step was skipped, as on a runner that the upstream's gateway refused, holds no such
   line and is no such run, even where it ended green, so the release waits for the next nightly or
   one more dispatch. The run that the job `restart` starts is such a dispatch and is read the same
   way. This changes ADR-0043, decision 4, which asked for a green run and nothing more of the run
   itself. The commit that the run stands on and the choice of the nightly or one dispatch stay
   (https://github.com/xippios/sdk-template/issues/378).

## Consequences

- Conventions §12 state the decision in one sentence beside the one on a run on an earlier commit,
  and the review checklist's item 13 judges a release's pull request by it.
- The decision itself asks no edit of a source's files. A source takes `/release-prep`, whose step 3
  tells the live run by the line from sdk-template 0.5.1 on, by its update of the template, and what
  its other files say of the live run follows the Hand-apply notes of that release of the template.
- The workflow of an earlier tag of the template skips no pytest step, so a green run of it holds the
  line, which core prints from 0.4.1 on (https://github.com/xippios/sdk-core/issues/335).
- The answer names no least count, and this record sets none. Where the pytest step ran and every
  live test skipped at its setup, its key unset say, the plugin prints the line with the count 0,
  and this record gives no rule for such a run.
- No code of core changes, and the release that brings the record is a patch (conventions §12).
