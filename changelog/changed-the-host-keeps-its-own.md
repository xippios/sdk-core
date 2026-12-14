- The conventions, the review checklist and the definition of done bind the `sdk-*` repositories
  alone: the host `xippios-mcp` is no public package of the family from its 0.5.0 and keeps its own
  rules, records and release procedure, while it still builds on core and the sources as
  released. A source changes nothing, since the change refuses nothing that a source does, and
  the conventions read 1.33. Where core's README and the docstring of `LOOPBACK_HOSTS` say that a
  host serving a tool set itself holds its server to loopback, they cite the tool set's record in
  place of the host's.
  (ADR-0072, ADR-0026, ADR-0063, §15, https://github.com/xippios/sdk-core/issues/692)
