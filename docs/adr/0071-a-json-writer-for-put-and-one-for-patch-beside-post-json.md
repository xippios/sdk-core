# ADR-0071: A JSON writer for PUT and one for PATCH beside post_json

Status: Accepted · Date: 2026-12-04 · Decided by https://github.com/xippios/sdk-core/issues/663

## Context

This record changes decision 7 of ADR-0037 in part, and the status of ADR-0037 names it. The rest of ADR-0037 stands as written.

ADR-0037, decision 7, gave the client the write counterparts of `get_json`, and its amendment of
2026-11-24 (https://github.com/xippios/sdk-core/issues/479) left one of them: "in decision 7
`post_json` alone decodes a write's answer and a DELETE goes through `request`". Conventions §6
holds a write wrapper to `post_json`, or to `request` for a DELETE, and has a wrapper decode a
JSON answer through `get_answer` alone, since `decode_json` is the client's own (ADR-0059,
decision 3). A wrapper that writes by `PUT` or `PATCH` therefore had no public way to decode its
answer (https://github.com/xippios/sdk-core/issues/661).

sdk-google-mail writes by both: its `drafts.update` sends a `PUT`
(https://github.com/xippios/sdk-google-mail/pull/102) and its `labels.patch` a `PATCH`
(https://github.com/xippios/sdk-google-mail/pull/107), each decoding through `decode_json`, which
the review of the latter blocks
(https://github.com/xippios/sdk-google-mail/pull/107#pullrequestreview-6194007194). No other
source sends a `PUT` or a `PATCH`, so each writer has one consumer, and ADR-0059's amendment of
2026-11-24 admits a piece with fewer than two consumers when a maintainer's answer decides it,
the record of its mechanism naming the answer and the consumer. The maintainer's answer on
https://github.com/xippios/sdk-core/issues/663 decides both writers. ADR-0037 holds two
amendments already, so the change of its decision 7 is a record of its own, to which ADR-0037
points.

## Decision

1. **`put_json` and `patch_json` beside `post_json`.** `AsyncClient.put_json(path, *,
   json=None, data=None, params=None, headers=None, auth=...)` and `AsyncClient.patch_json`,
   with the same arguments, take `post_json`'s and behave as it does: they send through
   `request` with their method, so `classify`, the hooks, the limiter and ADR-0011's rule for a
   write apply, one attempt after a 429 or a 5xx too, its error saying what became of the
   request; `auth=` takes ADR-0037's three states (decision 4); the cache is neither read nor
   written; and `json` with `data` is refused with `ValueError` before anything is sent. They
   decode the answer as `get_answer` decodes it, its `ValidationError` naming the path, and
   return `None` for an answer with no body at all. One writer per method, so that a wrapper's
   call names its method as `post_json`'s does; one writer taking the method as an argument was
   the other option, and was not taken (https://github.com/xippios/sdk-core/issues/663).
2. **Each writer's one consumer.** `put_json` has one consumer, sdk-google-mail, whose
   `drafts.update` sends a `PUT`, and `patch_json` has one, sdk-google-mail, whose
   `labels.patch` sends a `PATCH`. Both enter by the maintainer's answer on
   https://github.com/xippios/sdk-core/issues/663 (ADR-0059, amendment 2026-11-24), and the
   release's statement of core's surface names them so (ADR-0068, decision 6).
3. **What ADR-0037's decision 7 says now.** Where its amendment of 2026-11-24 says that
   `post_json` alone decodes a write's answer, `post_json`, `put_json` and `patch_json` each
   decode the answer of their method, and a DELETE still goes through `request`. The rest of
   decision 7 stands as written.

## Consequences

- Conventions §6 names the three writers, `request` staying the form for a DELETE, and cites
  decision 1; the conventions read 1.32. Core's README names them where it names `post_json`.
- sdk-google-mail's `drafts.update` and `labels.patch` can send through `put_json` and
  `patch_json` and no longer import `decode_json`. A source that sends neither method changes
  nothing.
- ADR-0037 names this record in its status field and points to it in a paragraph after its
  amendment of 2026-11-24, and keeps its two amendments.
- The release that brings the writers adds surface and refuses nothing, a patch before 1.0
  (conventions §12).
