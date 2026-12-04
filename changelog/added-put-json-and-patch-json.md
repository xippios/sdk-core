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
