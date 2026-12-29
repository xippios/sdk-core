- A source's release cites no run of `live.yml` whose pytest step was skipped, as on a runner that
  the upstream's gateway refused, even where the run ended green. Such a run's log holds no line
  `requests sent by the live run: <n>`, which core's testing plugin prints in that step after the
  live tests, and the review checklist's item 13 judges a release's pull request by it. A source
  takes `/release-prep`, which tells the live run by that line from sdk-template 0.5.1 on, by its
  update of the template, and what its other files say of the live run follows the Hand-apply notes
  of that release of the template.
  (ADR-0076, ADR-0043, §12, https://github.com/xippios/sdk-core/issues/769,
  https://github.com/xippios/sdk-template/issues/378)
