- `ParsedKeep(lifetime=..., maxsize=...)` keeps a value parsed from upstream's answer or file
  between calls, under a key that the source names, so that a second call sends no request and
  parses nothing. It stands beside the response cache, which holds bodies alone and stays as it was:
  the source states both bounds, a hit hands out the kept value itself, and the testing plugin
  clears every keep around each test not marked `live`. §6 has a source keep a parsed value there in
  place of a holder of its own, which a source takes in a release of its own.
  (ADR-0075, ADR-0035, §6, §10, https://github.com/xippios/sdk-core/issues/685,
  https://github.com/xippios/sdk-core/issues/744)
