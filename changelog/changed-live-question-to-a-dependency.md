- Conventions §2 name the one request in a run that a source's live workflow sends to the address
  of a source it depends on, before its tests and without a credential, to see whether the
  upstream's gateway refuses the runner, as the workflow's, sent by no task and no client. The rest
  of the sentence stands: a source that depends on another sends nothing to a host that its
  dependency sends to, and reaches that host through the dependency's tasks alone. Such a source
  takes the question with `live.yml` by its update to sdk-template 0.5.1 and changes no file of its
  own for this sentence. (ADR-0033, §2, https://github.com/xippios/sdk-core/issues/777,
  https://github.com/xippios/sdk-template/issues/370)
