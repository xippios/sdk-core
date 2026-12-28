# ADR-0075: A keep of parsed values beside the response cache

Status: Accepted · Date: 2026-12-28 · Decided by https://github.com/xippios/sdk-core/issues/744

## Context

This record changes decision 6 of ADR-0035 in part, and the status of ADR-0035 names it. The rest of ADR-0035 stands as written.

The response cache holds the body of an answer, so a hit is decoded and parsed again (ADR-0037,
decision 5), and a download never touches it (ADR-0040, decision 1). A source that reads a large
file or a large list therefore parses it on every call, or keeps the parsed value in a holder of its
own (https://github.com/xippios/sdk-core/issues/685). Two sources hold a row for it:
https://github.com/xippios/sdk-usda-gats/issues/44, whose package carries such a holder, and
https://github.com/xippios/sdk-usda-wasde/issues/33, whose files are downloads with no entry in any
cache. https://github.com/xippios/sdk-core/issues/133 proposed a value kept with its cache entry for
the first alone and was closed at one consumer.

The maintainer decided on https://github.com/xippios/sdk-core/issues/744 for a keep of its own beside
the cache. The other two ways were a `get_answer` that keeps what `parse=` read with its cache entry,
which gives a downloaded file nothing, and no change of core, which leaves two sources with a holder
each. ADR-0035 holds two amendments, so the change of its decision 6 is a record of its own. ADR-0035
points here in a paragraph at its end.

## Decision

1. **A class of its own beside the response cache.** `ParsedKeep` holds a parsed value as the
   `Answer` that a wrapper returns, the value and its `retrieved_at`. `get(key)` gives the answer
   kept under a key or `None`, `set(key, answer)` keeps one and `clear()` drops them all. A source
   that keeps a value parsed from upstream's answer or file between calls keeps it there, in place
   of a holder of its own. The source calls the keep itself, and core's client neither reads nor
   fills it: `get_answer`, `download` and the cache behave as before, and an answer read without the
   keep is parsed again on each hit (ADR-0037, decision 5). `xippios.core` and `xippios.core.client`
   export the class as they export `MemoryCache`.
2. **The source names the key.** It is any hashable value and names all that the value depends on,
   such as a release and a file's name. Where the key is known before the request, a second call
   sends nothing and parses nothing.
3. **The source states both bounds.** `lifetime`, in seconds, and `maxsize`, a count of values, are
   required keyword arguments with no default. A lifetime that is no finite number above 0 and a
   count below 1 are refused with `ValueError`. A value's lifetime counts from the `retrieved_at` of
   its answer, and once it has passed, the value is dropped at the next `get` or `set` of any key.
   Where the response cache keeps the path too, the source states a `lifetime` no shorter than the
   one that `MemoryCache` gives the path: a hit of the cache carries the time of the first read, so
   past a shorter lifetime nothing is kept and every call parses again until the cache's entry
   expires. Beside a path that `MemoryCache` keeps for the life of the process, `None`, no
   `lifetime` is long enough and every call parses again once the keep's has passed, so the source
   gives such a path a number of seconds in the cache before it keeps a parsed value beside it.
   Beyond the count the value kept first leaves first, and a hit does not change that order. The
   bound is a count, since a parsed value has no cheap measure in bytes.
4. **A hit hands out the kept value itself.** No copy is made, so a caller that changes the value
   copies it first. The family's models are frozen, so that leaves a list or a mapping around them.
   The answer keeps its `retrieved_at`, so a hit and the miss that kept it carry one time, as a hit
   of the response cache does (ADR-0037, decision 5).
5. **The testing plugin clears every keep.** Each `ParsedKeep` registers itself when it is built, and
   the plugin clears it before and after each test not marked `live`, as it clears every
   `MemoryCache`. This changes ADR-0035, decision 6, which names `MemoryCache` alone. A holder of a
   source's own is not cleared, as a `CacheBackend` of its own is not.

## Consequences

- Conventions §6 state decisions 1 to 4, after the rule on the response cache, and §10 decision 5,
  among the sentences on the testing plugin.
- The two consumers are the two sources above, one that carries a holder of this shape and one that
  needs the same (ADR-0059, decision 5). Each takes the keep in a package of its own, and until then
  its answers stay as they are.
- A value that fails its parse is never kept, since the wrapper hands the keep what it parsed.
- Two calls that miss at one time each read and parse, and the keep holds the value set last, as the
  response cache does with two such requests.
- A kept value stays in memory beside the cached body, so a source chooses the count by the size of
  one value.
- Nothing is shared between tenants (ADR-0036, decision 13), so a multi-tenant source shares no keep
  between them.
- This record adds no ground for a paged cap: conventions §8 and ADR-0061, decision 9, stand as
  written.
- The change only adds, so the release is a patch of core (conventions §12).
