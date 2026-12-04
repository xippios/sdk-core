- `AsyncClient.put_json` and `AsyncClient.patch_json` send a `PUT` and a `PATCH` and decode the
  answer, `None` for one without a body, so that a write wrapper of either method no longer
  decodes through the client's own `decode_json`. Each takes `post_json`'s arguments and behaves
  as it does: `classify`, the hooks and the limiter, one attempt after a 429 or a 5xx too, and
  no cache. Conventions §6 name the writer of each method, `request` staying the form for a
  DELETE, and read 1.32.
  (ADR-0071, ADR-0037, §6, https://github.com/xippios/sdk-core/issues/661,
  https://github.com/xippios/sdk-core/issues/663)
