- `AsyncClient` keeps no cookie that an upstream sets, so each request of a long-running
  process, an MCP server above all, is answered by the credentials it carries, and rights taken
  from a key no longer keep working through a session that an earlier answer opened. The patch
  stays compatible, since no source's code keeps, sends or asks for a cookie, and
  `response.cookies` still shows what an answer set. A source that comes to need a cookie sends
  it itself: by an `httpx.Auth`, which goes to the base URL's origin alone, where it carries a
  session or another credential, and else as a `Cookie` header, in `ClientConfig.headers` or in
  one call's `headers=`.
  (§6, https://github.com/xippios/sdk-core/issues/705,
  https://github.com/xippios/sdk-core/issues/715,
  https://github.com/xippios/sdk-core/issues/716)
