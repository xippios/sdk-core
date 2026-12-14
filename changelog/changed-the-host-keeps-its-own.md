- The conventions, the review checklist and the definition of done bind the `sdk-*` repositories
  alone: the host `xippios-mcp` is no public package of the family from its 0.5.0 and keeps its own
  rules, records and release procedure, while it still builds on core and the sources as
  released. A source changes nothing, since the change refuses nothing that a source does, and
  the conventions read 1.33.
  (ADR-0072, ADR-0026, §15, https://github.com/xippios/sdk-core/issues/692)
