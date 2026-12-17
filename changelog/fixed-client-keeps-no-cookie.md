- `AsyncClient` keeps no cookie that an upstream sets: no later request carries it, a retry
  and a request of an auth's flow included, on any event loop's pool, so a long-running
  process, an MCP server above all, has each request answered by the credentials it carries,
  and rights taken from a key no longer keep working through a session that an earlier answer
  opened. `response.cookies` still shows what an answer set. A source whose upstream needs a
  cookie names it as a `Cookie` header, in `ClientConfig.headers` or in one call's
  `headers=`, and the request carries it as it stands.
  (https://github.com/xippios/sdk-core/issues/705)
