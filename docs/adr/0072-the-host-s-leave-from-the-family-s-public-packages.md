# ADR-0072: The host's leave from the family's public packages

Status: Accepted · Date: 2026-12-14 · Decided by https://github.com/xippios/sdk-core/issues/692 · Amended 2026-12-14 by https://github.com/xippios/sdk-core/issues/696

## Context

This record changes decisions 1, 2, 5 and 10 of ADR-0026 in part, and the status of ADR-0026 names it. The rest of ADR-0026 stands as written, but for the parts of its amendments that decision 5 names.

ADR-0026 made the host `xippios-mcp` a public package of the family that is no source: a
distribution on PyPI and a repository of the organization (decision 1), served from an image
beside the package (decision 2), bound by the conventions that decision 1 lists, and with how a
request to it is authenticated (decision 5) and what stands in front of it (decision 10) decided
in the family's records. Its amendment of 2026-11-18, point (e), read the review checklist, the
definition of done and the adoption of conventions §15 for the host, and the conventions' version
line applied them to the host where ADR-0026 binds it.

The host serves the maintainers' own use, and a public package of it would promise users a
product that nobody keeps for them. The maintainer's answer on
https://github.com/xippios/sdk-core/issues/692 takes the host out of the family's public packages
from its 0.5.0. ADR-0026 holds two amendments, and its last says that a third would be a new
record, so the change stands here and ADR-0026 points to it.

## Decision

1. **No public package of the family.** From its 0.5.0 the host `xippios-mcp` is no public
   package of the family: its repository is private, it publishes nothing to a registry, and it
   offers no image as a product. This changes decision 1 where it makes the host a public package
   with a distribution on PyPI, and decision 2 where it serves the host from an image as well.
2. **Its own records and its own release procedure.** From its 0.5.0 the host keeps its own
   records and its own release procedure, and the family's conventions, review checklist and
   definition of done no longer bind it. Decision 1's list of the conventions that bind the host
   holds for the host up to its 0.4, and a change of the host's own design, its endpoints, groups
   and names, its sources' floors or its minors, stands in its own records and needs no record of
   the family.
3. **Its access is its own.** How a request to the host is authenticated and what stands in front
   of it are the host's own decisions, which its own records hold, and the family's records no
   longer hold them. This changes decision 5 where it decides the authentication of the host's
   endpoints and how the host applies the loopback rules to them, and decision 10 where it decides
   what stands in front of the host. That core adds no authentication to an MCP server, as
   ADR-0026's consequences say, and that no source package carries what stands in front of the
   host, as decision 10 says, stand.
4. **It builds on core and the sources as released.** The host still builds on sdk-core and the
   sources as released: it reads a source's tool set by the package contract (decision 8;
   ADR-0063, decision 4) and stays a consumer of core (ADR-0059, decision 1). Core keeps what a
   host reads in its public surface, and no source changes anything for the host's leave.
5. **The parts of the amendments it overtakes.** Of the amendment of 2026-10-30, part (b) has
   nothing left to hold, since the host has no public repository from its 0.5.0, and part (e)'s
   rule for the host's minors gives way to its own release procedure (decision 2), while part
   (e)'s last sentence, by which the sources keep the patch slot of conventions §12, stands; parts
   (a), (c) and (d), what the host's 0.1.0 read, its entry point and its endpoint names, stand as
   the record of the host up to its 0.4. Of the amendment of 2026-11-18, point (e) gives way to
   decision 2 where it reads the review checklist, the definition of done and conventions §15 for
   the host, and its last sentence, on the names of the host's own variables, follows decision 3.

## Consequences

- Conventions 1.33: the version line applies them to every `sdk-*` repository and says that the
  host keeps its own, §8 holds no rule for the host's groups, and §15 no route for the host's
  adoption but the sentence that the host adopts by its own procedure. The review checklist and
  the definition of done name the host only to say that it keeps its own. What core's README and
  conventions §8 say of a host in general, which reads a source's tool set (ADR-0063, decision 4),
  is core's surface for any caller that serves one, and stays.
- ADR-0026 names this record in four status fields, one per decision it changes, points to it in
  one paragraph after its amendment of 2026-11-24, and keeps its two amendments.
- Other records name the host's access. ADR-0025's consequences, ADR-0036's decision 9 and
  ADR-0063's decision 5 restate decisions 5 and 10 for the host, each citing ADR-0026, and
  ADR-0030's decision 6 names the host's own variables under its rule on the names of a
  credential's variable, citing no record of the host. Each such clause reads with decision 3,
  and the rest of each record, ADR-0030's rule for any variable among it, stands as written.
  ADR-0026's decision 9 and ADR-0021's decision 4 except the host from the one-minor bound of
  conventions §12, which no longer binds it, and stand as written.
- Three other records state a rule for the host's adoption or its versions, which decision 2
  leaves to the host's own release procedure from its 0.5.0, so each such clause holds for the
  host up to its 0.4, as ADR-0026's list of the conventions that bind the host does.
  ADR-0043's decision 1 has the host's adoption entry name the two versions it has, the core
  bound and the conventions' version, as §15 read it for the host up to conventions 1.32.
  ADR-0068's decision 4 has §15 hold its reading for the host, in whose place §15 holds from
  1.33 the one sentence that the host adopts a core release by its own procedure, which its list
  does not judge. ADR-0039's decision 1 says that the host keeps its minors, citing part (e) of
  ADR-0026's amendment of 2026-10-30, whose rule for the host's minors gives way to the host's
  own release procedure (decision 5). The rest of each record, a source's adoption entry with
  all three versions, §15 as the one list of an adoption's items and a source's one core minor,
  stands as written.
- No code, test or workflow of a source changes, and no source acts. The change refuses nothing
  that a source does, so the release that carries it is a patch before 1.0 (conventions §12).

## Amendment 2026-12-14

Amended 2026-12-14 by https://github.com/xippios/sdk-core/issues/696: the maintainer's answer
there decides what https://github.com/xippios/sdk-core/issues/692 left unsaid, that this record
changes ADR-0026's decision 10 as well as its decisions 1, 2 and 5 and names no way of
authentication, since how a request to the host is authenticated and what stands in front of it
are the host's own decisions, held in its own records; decision 3 rests on that answer, and it
and the rest of the record stand as written.
