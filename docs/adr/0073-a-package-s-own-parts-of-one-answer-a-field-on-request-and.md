# ADR-0073: A package's own parts of one answer, a field on request and the text of an HTML part

Status: Accepted · Date: 2026-12-19 · Decided by https://github.com/xippios/sdk-core/issues/727 · Decision 1 changed in part by ADR-0074 (2026-12-28)

## Context

This record changes decision 4 of ADR-0061 in part, and the status of ADR-0061 names it. The rest of ADR-0061 stands as written.

This record changes decision 4 of ADR-0060 in part, and the status of ADR-0060 names it. The rest of ADR-0060 stands as written.

This record changes decision 5 of ADR-0025 in part, and the status of ADR-0025 names it. The rest of ADR-0025 stands as written.

Decision 5 of ADR-0025 is the fifth head of its decision, the decoded view of a MIME message.

ADR-0061, decision 4, gave a package five words for an argument that upstream does not take. A
package that reads one long answer cuts it into parts by its own `start` and `limit`, the
characters of a message's text or the messages of a thread, and leaves a message's HTML version
out unless `include_html` asks for it, and none of the three is one of the five words
(https://github.com/xippios/sdk-core/issues/726). The check of that package's range found them
outside the five words and left three sentences open: whether a package's own `start` pages a tool,
whether a task's own cut of a long value for every caller is the cut over MCP that ADR-0060,
decision 4, names as the one choice made for the caller, and whether the text of an HTML part, its
tags dropped, stands under `text` as the parsing of a value that the decoded view of ADR-0025
permits. The maintainer decided to amend the family's rule and to keep the parts
(https://github.com/xippios/sdk-google-mail/issues/151), and answered the four wordings, each as
its question recommends, on https://github.com/xippios/sdk-core/issues/727.

ADR-0060 and ADR-0025 hold two amendments each, so a change of either is a record of its own, and
ADR-0061 holds none. One record holds the four answers and the three changes together, so that a
rule can be quoted with the one decision that states it, and each of the three records points here.

## Decision

1. **Seven words for a package's own arguments.** An argument that upstream does not take is one
   of seven words: the five of ADR-0061, decision 4; `start` and `limit` for a part of one answer
   that the package cuts itself, a slice of the rows of one record or of the characters of one
   text, counted from 0 as conventions §4 counts offset paging; and `include_<field>`, a `bool`
   that is `False` by default, for a field of the answer that the package leaves out unless asked.
   A tenant still comes first and `confirm` last. This changes ADR-0061, decision 4, where it names
   five words, and the rest of that decision stands as written
   (https://github.com/xippios/sdk-core/issues/727, its recommendation and part 1).
2. **Each part is one run of the task.** A package's own `start` and `limit` are no paged cap of
   the adapter: each part that they pick is one run of the task, which sends upstream what the
   first part sent, and the tool's description, the text of its task's docstring before `Args:`,
   states what one part spends, as ADR-0061, decision 8, has it state the most requests of a call.
   The refusal of a paged cap for a task that takes `start` stands, for a task that pages upstream
   itself and for one that answers a part of one answer itself alike, since a continuation of
   either would send upstream a request (ADR-0061, decision 9). Core's tool set words its refusal,
   two docstrings and the README's sentence on it to cover both, and nothing else of its code
   changes (https://github.com/xippios/sdk-core/issues/727, part 2).
3. **A task's own cut of a long value.** A task may cut a long value of one answer for every
   caller, a Python caller among them, by its own `start` and `limit` alone: a part that ends
   before the value does gives in its note the value's length and the `start` to resume with, the
   cut changes no other value, and the parts read in turn give the whole value. This changes
   ADR-0060, decision 4, in part: where it names the cut of an answer over MCP as the one choice
   made for the caller, a task's own cut by its `start` and `limit` stands beside it. The rest of
   decision 4 stands as written, its rule that a package adds no task that fixes a cut for the
   caller among it, since the caller sets `start` and `limit` and reaches the whole value by them
   (https://github.com/xippios/sdk-core/issues/727, part 3).
4. **The text of an HTML part.** A MIME message's decoded view reads `text` as the first
   `text/plain` part, else the text of the first `text/html` part as a browser shows it, its tags
   and the content of `script`, `style` and `title` dropped, its character references decoded,
   its white space collapsed and each block's end a line break, and puts `text_from` beside it,
   the media type of the part that `text` was read from. Reading an HTML part so is the parsing of
   a value, as decoding the tree is, and tags dropped alone would keep the markup's indentation
   and give no line break where a block ends. This changes the decoded view of ADR-0025 where it
   reads `text` as the first `text/plain` part alone
   (https://github.com/xippios/sdk-core/issues/727, part 4, whose recommended option describes
   the reading as the first package to take it builds it).

## Consequences

- Conventions 1.34 state each decision once, in the section of its subject: §1 decision 1 in the
  sentence of ADR-0061, decision 4; §3 decision 4 in the sentence of the decoded view; and §8
  decision 3 beside the cut over MCP and decision 2 beside the rule of a paged cap, its refusal
  for a task that takes `start` citing it. §14 still holds ADR-0060's decisions 1 to 6 word for
  word, and its opening says that §8 holds the rule of the fourth with the exception of decision 3,
  as it says that §3 holds the rule of the third with its own.
- Core's tool set changes the text of one refusal, the paged cap's for a task that takes `start`,
  and of two docstrings, and its README the sentence on that refusal. No behavior changes: the
  refusal stands for the same tasks.
- ADR-0061, ADR-0060 and ADR-0025 name this record in their status fields and point to it in a
  paragraph at their end. ADR-0060 and ADR-0025 keep their two amendments each, and ADR-0061 takes
  none. Of the decoded view of ADR-0025, a long `text` or `html` that came back over the cap as a
  preview plus the note may come in the parts that decision 3 permits, and `html` on request is
  a switch of decision 1. ADR-0063, decision 3, whose refusal calls a task that takes `start` one
  that pages upstream itself, stands as written: decision 2 keeps that refusal.
- A source that takes none of the new words changes nothing, since the rule admits what it did not
  and refuses nothing that a source does. The release is a patch of core (conventions §12).

ADR-0074 (https://github.com/xippios/sdk-core/issues/745), decision 5, changes decision 1 in part:
`origin` on a list task is the eighth word beside the seven. The rest of decision 1 and the other
decisions stand as written.
