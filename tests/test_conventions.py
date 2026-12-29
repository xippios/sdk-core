"""The sentences of `docs/conventions.md` that the cases of ADR-0043 stand on, with ADR-0076's on
the live run of a release whose pytest step was skipped, and ADR-0055's,
the preview rule of ADR-0050, the recorder's names, a task's fixtures and a secret's encoded
forms of ADR-0066, the names of a
request's and a record's codes, the notes and the integers of ADR-0067, the snapshot script's
form, the mark of FETCHED.md's form
and the one comparison of a snapshot of ADR-0062, the attribution check of ADR-0062, decision 10,
the refusal of a hinted value of ADR-0041's amendment of 2026-11-22, the two sentences of a
period series that ADR-0054's amendment of 2026-11-22 words, a recorder's field of a request of
ADR-0066, decision 7, §15's items that hold an adoption against the two lists of the
handover's section for the release, to which the review checklist and the definition of done
point, ADR-0058's decision 2, what a core patch keeps compatible, ADR-0061's amendment
on a list under a record that upstream lacks, ADR-0059's rule for code with
one consumer, as the definition of done, the review checklist and §15 name it, the publisher's
shared package of ADR-0065 in §7 and §12, ADR-0068's documents: one case per rule, no
history and the adoption's items once, ADR-0069's failed release run in §12, ADR-0070's
release PR, told by its title once core's version leads its tag, ADR-0072's host, which keeps
its own, ADR-0073's parts of one answer that a package cuts itself, a field on request and the
text of an HTML part, ADR-0074's look-up on a miss of the packaged list and the `origin` of a
list task, ADR-0075's keep of parsed values beside the response cache, the jobs of the live
workflow that ADR-0032's amendment of 2026-12-29 words, that workflow's one request to a
dependency's address, which ADR-0033's of the same day bounds, and the handover's section on core
0.5.6, which says what each of its changes asks of a source.

The organization's release check quotes the conventions from sdk-core's `main`, and a finding
blocks only where it quotes the sentence that a change breaks
(https://github.com/xippios/.github/issues/119). Each rule below is therefore one sentence that
can be quoted alone, citing its record, and the review checklist's item that judges it cites
the record too. A later edit that splits a rule or drops its citation fails here.
"""

import ast
import importlib.util
import itertools
import json
import re
from collections.abc import Callable
from pathlib import Path

import pytest

from xippios.core import reference
from xippios.core.testing import family, plugin

ROOT = Path(__file__).resolve().parents[1]
CONVENTIONS = ROOT / "docs" / "conventions.md"
CHECKLIST = ROOT / "docs" / "review-checklist.md"
DONE = ROOT / "docs" / "definition-of-done.md"
INDEX = ROOT / "docs" / "adr.json"
RECORD = "ADR-0043"
QUESTIONS = (
    "https://github.com/xippios/sdk-core/issues/355",  # the versions of an entry, no rewording
    "https://github.com/xippios/sdk-core/issues/382",  # the live run on the release's base
    "https://github.com/xippios/sdk-core/issues/747",  # two more cases between §10's kinds
)
BUILT = f"{RECORD}, decision 5, amendment 2026-12-29"
"""The amendment that gives two more cases between §10's kinds a kind, in points a and b."""


def flat(text: str) -> str:
    """The text on one line, so that a phrase matches across the file's line breaks."""
    return " ".join(text.split())


def section(number: int) -> str:
    """Section `## <number>.` of the conventions, up to the next heading."""
    text = CONVENTIONS.read_text(encoding="utf-8")
    found = re.search(rf"^## {number}\. .*?(?=^## |\Z)", text, re.MULTILINE | re.DOTALL)
    assert found, f"the conventions have no section {number}"
    return flat(found.group(0))


def checklist_item(number: int) -> str:
    """Item `<number>.` of the review checklist's list, up to the next item or heading."""
    text = CHECKLIST.read_text(encoding="utf-8")
    pattern = rf"^{number}\. \*\*.*?(?=^\d+\. \*\*|^## |\Z)"
    found = re.search(pattern, text, re.MULTILINE | re.DOTALL)
    assert found, f"the review checklist has no item {number}"
    return flat(found.group(0))


def sentence(text: str, phrase: str) -> str:
    """The sentence of `text` that holds `phrase`, from the end of the one before to its own."""
    start = text.find(phrase)
    assert start >= 0, f"no sentence holds {phrase!r}"
    begin = text.rfind(". ", 0, start)
    end = text.find(". ", start)
    return text[begin + 2 if begin >= 0 else 0 : end + 1 if end >= 0 else len(text)]


RULES = [
    # §5: which of a source's own messages name their request (sdk-core#346).
    pytest.param(
        5,
        "The messages that name their request are those about an answer",
        ("ADR-0030, decision 4",),
        id="s5-the-messages-that-name-their-request",
    ),
    pytest.param(
        5,
        "names no request: it names the argument, the record or the tool that it refuses and "
        "says that nothing was sent",
        ("ADR-0030, decision 4", "`create_thing`"),
        id="s5-a-refusal-of-the-call-as-given",
    ),
    pytest.param(
        5,
        "The subject of a decoder that reads a body without its response names no request",
        ("ADR-0030, decision 4", "`parse`"),
        id="s5-a-decoder-s-subject",
    ),
    # §10: the three cases between the kinds of a built answer, each with the invented source's
    # case (sdk-core#345; ADR-0068, decision 2), beside the two of `BUILT` below.
    pytest.param(
        10,
        "changed in its status, its content type and its body at once is a new answer composed "
        "in a recorded shape, the second kind",
        ("the fourth", "composed in the shape of its recorded 401"),
        id="s10-a-recording-changed-three-ways",
    ),
    pytest.param(
        10,
        "is an input of the test and takes no kind",
        ("no route serves", "a recorder's step"),
        id="s10-an-input-of-the-test",
    ),
    pytest.param(
        10,
        "A recording replayed at its own path for other parameters is the third kind",
        ("names the condition under which upstream answers", "at other years"),
        id="s10-a-recording-at-its-own-path",
    ),
    # §12: the release's pull request and its entries (sdk-core#355), its live run (sdk-core#351,
    # decided by the human in sdk-core#382).
    pytest.param(
        12,
        "assembles each entry as its fragment reads",
        ("rewords or regroups none", "https://github.com/xippios/sdk-core/issues/355"),
        id="s12-a-release-rewords-no-entry",
    ),
    pytest.param(
        12,
        "cites a green run of `live.yml` on the commit of `main` that it starts from",
        (
            "the nightly run or one dispatch",
            "https://github.com/xippios/sdk-core/issues/351",
            "https://github.com/xippios/sdk-core/issues/382",
        ),
        id="s12-the-live-run-a-release-cites",
    ),
    pytest.param(
        12,
        "A run on an earlier commit of `main` is no such run, whatever the merges after it changed",
        (
            "https://github.com/xippios/sdk-core/issues/351",
            "https://github.com/xippios/sdk-core/issues/382",
        ),
        id="s12-an-older-live-run",
    ),
    # §15, item 9: the versions an adoption's entry names (sdk-core#355) and its group
    # (sdk-core#342).
    pytest.param(
        15,
        "names the core bound, the template's tag and the conventions' version as they stand "
        "after the adoption, changed or not",
        ("template-only", "https://github.com/xippios/sdk-core/issues/355"),
        id="s15-the-versions-of-an-adoption-s-entry",
    ),
    pytest.param(
        15,
        "is `breaking` where the adoption brings a core minor",
        ("`changed` where it brings none", "https://github.com/xippios/sdk-core/issues/342"),
        id="s15-the-group-of-an-adoption-s-fragment",
    ),
]


@pytest.mark.parametrize(("number", "phrase", "names"), RULES)
def test_each_rule_is_one_sentence_that_cites_its_record(
    number: int, phrase: str, names: tuple[str, ...]
) -> None:
    rule = sentence(section(number), phrase)
    for name in (RECORD, *names):
        assert name in rule, f"§{number}: {rule!r} does not name {name!r}"


# §10 and ADR-0032, decision 6: the live workflow as sdk-template renders it, the tests in the job
# `live` and the start of a new run in the job `restart` (decided by the maintainer in
# https://github.com/xippios/sdk-template/issues/378; https://github.com/xippios/sdk-core/issues/763).

LIVE_RECORD = "ADR-0032"
LIVE_QUESTION = "https://github.com/xippios/sdk-template/issues/378"
LIVE_JOBS = f"{LIVE_RECORD}, decision 6, amendment 2026-12-29"


def test_section_10_gives_each_job_of_the_live_workflow_its_right_in_one_sentence() -> None:
    rule = sentence(section(10), f"({LIVE_JOBS})")
    for name in (
        "`.github/workflows/live.yml`",
        "secrets differ",
        "`workflow_dispatch`",
        "never on a pull request",
    ):
        assert name in rule, f"§10: {rule!r} does not name {name!r}"
    tests, start = rule.split("`actions: write`")
    for name in ("`live`", "`contents: read`"):
        assert name in tests, f"§10, the job of the tests: {tests!r} does not name {name!r}"
    for name in ("`restart`", "no secret"):
        assert name in start, f"§10, the job of the new run: {start!r} does not name {name!r}"
    # A source on a tag of the template before 0.5.1 has the job `live` alone, so a count of the
    # jobs would call either its workflow or the newer one a breach.
    assert not re.search(r"\b(one|two) jobs?\b", rule), f"§10 counts the jobs: {rule!r}"


def test_section_10_hands_the_key_to_the_pytest_step_of_the_job_live_alone() -> None:
    rule = sentence(section(10), "`uv run pytest -m live`")
    for name in ("The key", "only", "`live`", "`uv sync`"):
        assert name in rule, f"§10: {rule!r} does not name {name!r}"


def test_adr_0032_gives_the_live_workflow_its_second_job_in_its_last_amendment() -> None:
    # A record takes two amendments at most, so a later change takes a record of its own.
    opening, jobs, kept, closing = amendments(LIVE_RECORD, "2026-12-29")
    assert opening.startswith(f"Amended by {LIVE_QUESTION}: "), opening[:60]
    for name in (
        "`live`",
        "`contents: read`",
        "`restart`",
        "`actions: write`",
        "no secret",
        "https://github.com/xippios/sdk-template/issues/369",
    ):
        assert name in jobs, f"{LIVE_RECORD}'s amendment, the jobs: no {name!r}"
    for name in (
        "`uv run pytest -m live`",
        "No pull request",
        "secrets differ",
        "`requests sent by the live run: <n>`",  # which no refused run prints, green or red
    ):
        assert name in kept, f"{LIVE_RECORD}'s amendment, what stays: no {name!r}"
    # A refused run is green at the first and the second refusal alone: at the third in a row its
    # job `restart` fails (the review of https://github.com/xippios/sdk-core/pull/770).
    refused = sentence(kept, "without a failure")
    for name in ("first", "second", "third", "`restart`"):
        assert name in refused, f"{LIVE_RECORD}'s amendment, a refused run: no {name!r}"
    assert closing.endswith("stand as written."), closing[-60:]
    records = {r["id"]: r for r in json.loads(INDEX.read_text(encoding="utf-8"))["records"]}
    assert [entry["by"] for entry in records[LIVE_RECORD]["amended"]] == [
        PUBLISHER_QUESTION,
        LIVE_QUESTION,
    ]


LIVE_LISTS_RULES = [
    # §10, the paragraph on live tests: the nightly comparison of a packaged list
    # (https://github.com/xippios/sdk-core/issues/374).
    pytest.param(
        "A live comparison of a public reference list may name in the log the codes",
        ("gone, new or changed", "never a record's other fields"),
        id="s10-codes-in-the-log",
    ),
    pytest.param(
        "A source declares in `tests/test_live.py`",
        ("`LIVE_LISTS`", "`NO_LIVE_LIST` with the reason", "stands in neither"),
        id="s10-the-declaration",
    ),
    pytest.param(
        "A code gone from upstream's list, a code new in it and a code whose record changed each "
        "fail the nightly run",
        ("the list's declared code in any order",),
        id="s10-what-fails-the-run",
    ),
]


@pytest.mark.parametrize(("phrase", "names"), LIVE_LISTS_RULES)
def test_each_rule_of_the_live_comparison_is_one_sentence_that_cites_adr_0055(
    phrase: str, names: tuple[str, ...]
) -> None:
    rule = sentence(section(10), phrase)
    for name in ("ADR-0055", *names):
        assert name in rule, f"§10: {rule!r} does not name {name!r}"


NAMES_RULES = [
    # §4, at the envelope's meta: the names of the codes of a request and of the answer's
    # records, and the notes of a task (https://github.com/xippios/sdk-core/issues/478).
    pytest.param(
        "`meta.names` maps each code parameter of the request",
        (
            "`dict[str, dict[str, str]]`",
            "left out of a dumped answer while it is empty",
            "decision 2",
        ),
        id="s4-the-field",
    ),
    pytest.param(
        "fills it for the request with core's decorator `names_codes`",
        (
            "takes several codes as a list",
            "withholds an answer for a code its list lacks",
            "decisions 3 and 4",
        ),
        id="s4-the-decorator",
    ),
    pytest.param(
        "A record's model names the codes of a code field",
        ("NamedBy(REGIONS)", "one note per field", "withholds no answer", "decisions 6 and 7"),
        id="s4-the-record-s-model",
    ),
    pytest.param(
        "The family check fails a field that `NamedBy` marks twice",
        ("no word of a parameter's name", "the review's", "decision 8"),
        id="s4-the-family-check",
    ),
    pytest.param(
        "`notes` holds one sentence per fact",
        ("left out of a dumped answer while it is empty", "a cursor is no note", "decision 1"),
        id="s4-the-notes",
    ),
]


@pytest.mark.parametrize(("phrase", "names"), NAMES_RULES)
def test_each_rule_of_the_names_of_codes_and_the_notes_is_one_sentence_that_cites_adr_0067(
    phrase: str, names: tuple[str, ...]
) -> None:
    rule = sentence(section(4), phrase)
    for name in ("ADR-0067", *names):
        assert name in rule, f"§4: {rule!r} does not name {name!r}"


def test_the_json_integer_of_a_decimal_is_one_sentence_that_cites_adr_0067() -> None:
    # §3: a Decimal without fractional digits is a JSON integer, read from its exponent
    # (https://github.com/xippios/sdk-core/issues/478, part 5).
    rule = sentence(section(3), "A `Decimal` field of an `UpstreamModel` serialises as a")
    for name in (
        "as a JSON integer",
        "upstream's `16217.0` stays",
        "ADR-0031",
        "ADR-0067, decision 10",
    ):
        assert name in rule, f"§3: {rule!r} does not name {name!r}"


def test_the_refusal_of_a_hinted_value_is_one_sentence_that_cites_its_amendment() -> None:
    # §5, beside the refusal of a code the packaged list lacks: a value of the check's hint
    # table is no code, so its refusal leaves out the list's age, as the question that amended
    # ADR-0041 decided (https://github.com/xippios/sdk-core/issues/440).
    rule = sentence(section(5), "A refusal of a value of the check's hint table")
    for name in (
        "ADR-0041, decision 8, amendment 2026-11-22",
        "leaves out that the packaged list is out of date",
    ):
        assert name in rule, f"§5: {rule!r} does not name {name!r}"


SERIES_RULES = [
    # §4, the period series: a task calls the ceiling's check before any request of the call,
    # so that its refusal's sentence that nothing was sent is true, as §5 asks of a refusal of
    # the call as given, and a task that checks only after a request words that refusal itself;
    # a later failure names the periods before it as answered, true of a pass that counts, as
    # the two questions that amended ADR-0054 decided
    # (https://github.com/xippios/sdk-core/issues/438,
    # https://github.com/xippios/sdk-core/issues/454).
    pytest.param(
        "A task calls the ceiling's `check` before any request of the call",
        (
            "says that nothing was sent",
            "before its advice",
            "§5",
            "only after a request",
            "words that refusal itself and says what was sent",
            "ADR-0054, decision 5, amendment 2026-11-22",
        ),
        id="s4-the-ceiling-s-refusal",
    ),
    pytest.param(
        "When a request of a period series after the first fails",
        ("the periods answered before it", "ADR-0054, decision 6, amendment 2026-11-22"),
        id="s4-a-later-failure",
    ),
]


@pytest.mark.parametrize(("phrase", "names"), SERIES_RULES)
def test_each_rule_of_a_series_message_is_one_sentence_that_cites_its_amendment(
    phrase: str, names: tuple[str, ...]
) -> None:
    rule = sentence(section(4), phrase)
    for name in names:
        assert name in rule, f"§4: {rule!r} does not name {name!r}"


@pytest.mark.parametrize(
    ("number", "phrase"),
    [
        pytest.param(3, "a refusal the package makes of the call as given", id="errors"),
        pytest.param(4, "the five cases that §10 settles", id="fixtures"),
        pytest.param(13, "a green run of `live.yml`", id="release"),
        # Item 12 judges an adoption by §15's items, which cite the record (ADR-0068, decision 4).
    ],
)
def test_the_review_checklist_judges_each_rule_by_its_record(number: int, phrase: str) -> None:
    item = checklist_item(number)
    assert phrase in item, f"item {number} does not say {phrase!r}"
    assert RECORD in item, f"item {number} does not cite {RECORD}"


@pytest.mark.parametrize(
    ("point", "names"),
    [
        pytest.param(
            "a", ("`classify`", "in memory", "the fourth kind"), id="a-recording-moved-in-memory"
        ),
        pytest.param("b", ("the fifth kind", "HTTP 401"), id="a-composed-body-in-an-unseen-form"),
    ],
)
def test_section_10_gives_each_of_two_more_cases_a_kind_in_one_sentence_that_cites_its_point(
    point: str, names: tuple[str, ...]
) -> None:
    # The kinds stay five, so each case takes one that stands (sdk-core#747), with the invented
    # source's case (ADR-0068, decision 2).
    rule = sentence(section(10), f"{BUILT}, point {point}")
    for name in (*names, "the invented source's"):
        assert name in rule, f"§10: {rule!r} does not name {name!r}"


def test_the_review_checklist_judges_the_two_cases_after_the_three_by_their_kinds() -> None:
    item = checklist_item(4)
    settled = item[item.index("the five cases that §10 settles") :]
    settled = settled[: settled.index(f"({RECORD})")]
    kinds = [settled.index(f"of the {kind}") for kind in ("third", "fourth", "fifth")]
    assert kinds == sorted(kinds), settled
    assert "`classify` in memory" in settled[kinds[0] : kinds[1]], settled


def test_the_record_gives_two_more_cases_a_kind_that_stands_in_its_last_amendment() -> None:
    # A record takes two amendments at most, so a later case takes a record of its own.
    # The paragraph after it points to a record that changes this one in part.
    section_of_the_day = amendments(RECORD, "2026-12-29")
    opening, *paragraphs = (p for p in section_of_the_day if not p.startswith("ADR-"))
    assert opening.startswith(f"Amended by {QUESTIONS[-1]}: "), opening[:60]
    held = {p[1]: p for p in paragraphs if re.match(r"\([a-z]\) ", p)}
    assert sorted(held) == ["a", "b"], f"{RECORD}'s amendment holds two points"
    names = {
        "a": (
            "`classify`",
            "the fourth kind",
            "`kind 3`",  # what a route answers for another request keeps it
            "ADR-0064, decision 5",
            "https://github.com/xippios/sdk-core/issues/740",
        ),
        "b": (
            "the fifth kind",
            "the second kind",  # a form that the snapshot documents keeps it
            "https://github.com/xippios/sdk-core/issues/750",
        ),
    }
    for point, expected in names.items():
        for name in expected:
            assert name in held[point], f"{RECORD}'s amendment, point {point}: no {name!r}"
    assert paragraphs[-1].endswith("stand as written."), paragraphs[-1][-60:]


# §12, the review checklist's item 13 and ADR-0076: a run of `live.yml` whose pytest step was
# skipped may end green and is no live run of a release (decided by the maintainer in
# `LIVE_QUESTION`; https://github.com/xippios/sdk-core/issues/769).

LIVE_RUN = "ADR-0076"
LIVE_RUN_LINE = f"`{plugin._LiveRequests().line(name_hosts=True).removesuffix('0')}<n>`"
"""The line as the testing plugin prints it, so that the texts name what a run's log holds."""


@pytest.mark.parametrize(
    ("read", "number"),
    [
        pytest.param(section, 12, id="conventions-s12"),
        pytest.param(checklist_item, 13, id="review-checklist-item-13"),
    ],
)
def test_a_release_cites_no_live_run_whose_pytest_step_was_skipped(
    read: Callable[[int], str], number: int
) -> None:
    rule = sentence(read(number), f"{LIVE_RUN}, decision 1")
    for name in ("skipped", "no such run", LIVE_RUN_LINE, f"{RECORD}, decision 4"):
        assert name in rule, f"{rule!r} does not name {name!r}"


def test_the_record_of_a_release_s_live_run_changes_one_decision_in_part() -> None:
    records = {r["id"]: r for r in json.loads(INDEX.read_text(encoding="utf-8"))["records"]}
    assert records[LIVE_RUN]["decided_by"] == LIVE_QUESTION
    held = decisions(LIVE_RUN)
    assert sorted(held) == [1], f"{LIVE_RUN} holds one decision"
    for name in (LIVE_RUN_LINE, "`restart`", "one more dispatch", f"changes {RECORD}, decision 4"):
        assert name in held[1], f"{LIVE_RUN}, decision 1: no {name!r}"
    # A refused run is green at its first and second try alone, so the context keeps that limit
    # (the review of https://github.com/xippios/sdk-core/pull/770).
    (path,) = (ROOT / "docs" / "adr").glob(f"{LIVE_RUN.removeprefix('ADR-')}-*.md")
    context = flat(path.read_text(encoding="utf-8").split("## Decision", 1)[0])
    refused = sentence(context, "without a failure")
    for name in ("first", "second", "third", "`restart`"):
        assert name in refused, f"{LIVE_RUN}'s context, a refused run: no {name!r}"
    # What a source edits by hand is the template's to say, and its wording may still change.
    (source,) = (c for c in consequences(LIVE_RUN) if "`/release-prep`" in c)
    assert "Hand-apply notes" in source, f"{LIVE_RUN}'s consequence for a source: {source!r}"
    # ADR-0043 holds two amendments, so it names the record in its status and points to it.
    status = f"Decision 4 changed in part by {LIVE_RUN} ({records[LIVE_RUN]['date']})"
    assert records[RECORD]["other"] == [status]
    pointer = pointer_to(LIVE_RUN, RECORD)
    assert pointer.startswith(
        f"{LIVE_RUN} ({LIVE_QUESTION}), decision 1, changes decision 4 in part"
    )
    assert LIVE_RUN_LINE in pointer, pointer
    assert pointer.endswith("stand as written."), pointer[-60:]


HANDOVER_ROWS = (
    "https://github.com/xippios/sdk-core/issues/334",  # the changes that a source's callers see
    "https://github.com/xippios/sdk-core/issues/349",  # the conventions' rules that changed
)


DOCUMENTS = "ADR-0068"
DOCUMENTS_QUESTION = "https://github.com/xippios/sdk-core/issues/484"
"""The record of which document holds what, and the question it states."""


def test_section_15_holds_an_adoption_against_the_handover_s_two_lists() -> None:
    # Items 8 and 9 read the handover's section for the release, so an adoption's review names
    # the same rules and the same entries in every source (ADR-0068, decision 4).
    for phrase, names in (
        (
            "The current conventions version is applied",
            ("the conventions' rules changed since the version before", HANDOVER_ROWS[1]),
        ),
        (
            "For a core release, each of the changes that a source's callers see",
            ("has its entry among the adoption's fragments", HANDOVER_ROWS[0]),
        ),
    ):
        rule = sentence(section(15), phrase)
        for name in ("`Adopting core X.Y.Z`", *names):
            assert name in rule, f"§15: {rule!r} does not name {name!r}"


ADOPTION_ITEMS = (
    "the conventions' rules changed since",
    "the changes that a source's callers see",
    "`breaking` where",
    "`copier update --vcs-ref=:current:`",
    "`placeholder_api_key`",
    "core floor raised",
)
"""Words of §15's items that neither the checklist nor the definition of done repeats."""


def adoption_block() -> str:
    """The definition of done's Adoption PR block, on one line."""
    text = DONE.read_text(encoding="utf-8")
    return flat(text.split("## Adoption PR", 1)[1].split("\n## ", 1)[0])


def test_the_review_checklist_and_the_definition_of_done_point_an_adoption_to_section_15() -> None:
    # The adoption's items stand once, in §15, and both documents point there (ADR-0068,
    # decision 4).
    for where, text in (
        ("item 12", checklist_item(12)),
        ("the Adoption PR block", adoption_block()),
    ):
        for name in ("conventions §15", "ADR-0039, decision 2", f"{DOCUMENTS}, decision 4"):
            assert name in text, f"{where}: {text!r} does not name {name!r}"
        for copied in ADOPTION_ITEMS:
            assert copied not in text, f"{where} copies §15's item {copied!r}"
    assert "- [ ]" not in adoption_block(), "the Adoption PR block holds no item of its own"


def test_section_15_keeps_two_routes_and_no_frozen_tag() -> None:
    # Route (3), a source frozen on a template tag, left by ADR-0039's amendment of 2026-11-24.
    text = section(15)
    assert "Two routes depart from the list" in text, "§15 names its routes"
    for gone in ("(3)", "frozen on a template tag", "1.22's name rule"):
        assert gone not in text, f"§15 still names {gone!r}"
    for where, words in (
        ("item 12", checklist_item(12)),
        ("the definition of done", flat(DONE.read_text(encoding="utf-8"))),
    ):
        assert "frozen on a template tag" not in words, f"{where} still names route (3)"


HISTORY = (
    "binds a source from",
    "bind a source from",
    "bind such a source from",
    "binds from the source",
    "binds sdk-",
    "until then a client tells",
    "as 1.22 lands",
    "before template v0.3.0",
    "from its patch on core",
)
"""The words of a sentence that names the release from which a rule binds (ADR-0068, decision 3)."""


@pytest.mark.parametrize("path", [CONVENTIONS, CHECKLIST, DONE], ids=lambda path: path.name)
def test_no_document_that_binds_tells_the_release_a_rule_binds_from(path: Path) -> None:
    text = flat(path.read_text(encoding="utf-8"))
    for words in HISTORY:
        assert words not in text, f"{path.name} still says {words!r}"


def test_section_1_reserves_the_invented_source_and_lists_no_source() -> None:
    rule = sentence(section(1), "The slug `example` is the invented source's")
    for name in ("no source of the family takes it", "ADR-0065, decision 4"):
        assert name in rule, f"§1: {rule!r} does not name {name!r}"
    listed = sentence(section(1), "The family's sources are listed where they are loaded")
    assert f"{DOCUMENTS}, decision 2" in listed, f"§1: {listed!r} does not cite its record"


def test_section_1_keeps_the_one_departure_from_upstream_s_name() -> None:
    # A source carries upstream's own name but for the one departure that ADR-0025 records, which
    # no record withdraws (finding 1 of the review of https://github.com/xippios/sdk-core/pull/553).
    rule = sentence(section(1), "`<source>` names the data provider")
    for name in ("in upstream's own name", "the one departure", "ADR-0025"):
        assert name in rule, f"§1: {rule!r} does not name {name!r}"


def test_the_header_names_no_source_but_example_outside_a_public_record_s_citation() -> None:
    # The conventions cite records that name a source, so the sentence says where a name stands
    # (ADR-0068's consequences; finding 2 of the review of
    # https://github.com/xippios/sdk-core/pull/553).
    text = flat(CONVENTIONS.read_text(encoding="utf-8").split("\n## 1.", 1)[0])
    rule = sentence(text, "names no source but `example`")
    # §2 and §3 cite a public decision on an issue, so the sentence names every citation that
    # the test of what core may name admits (finding 11 of the conventions check on
    # https://github.com/xippios/sdk-core/pull/552#issuecomment-7138691721, and finding 1 of
    # the review of https://github.com/xippios/sdk-core/pull/556).
    exception = (
        "outside the citation of a public record of the organization, which is an issue, a pull "
        "request, a record or a report"
    )
    assert exception in rule, f"the header: {rule!r}"


EXCEPTION = "outside the citation of a public record of the organization"
"""The header's exception, which every document that binds words the same way."""


@pytest.mark.parametrize(
    "path",
    [
        CONVENTIONS,
        CHECKLIST,
        DONE,
        ROOT / "docs" / "handover.md",
        ROOT / "README.md",
        ROOT / "CLAUDE.md",
    ],
    ids=lambda path: path.name,
)
def test_every_document_that_binds_words_the_exception_as_the_header_does(path: Path) -> None:
    # One wording for the citation in which a source's name may stand (findings 1 of the reviews
    # of https://github.com/xippios/sdk-core/pull/556), so no document keeps an older one.
    text = flat(path.read_text(encoding="utf-8"))
    for start in [found.start() for found in re.finditer("outside the citation of ", text)]:
        assert text.startswith(EXCEPTION, start), f"{path.name}: {text[start : start + 90]!r}"
    assert "or of a public decision" not in text, f"{path.name} keeps the older exception"


def test_the_conventions_word_the_organization_s_check_as_planned() -> None:
    # ADR-0065, decision 6: the organization's step is planned, and no release of core waits.
    text = flat(CONVENTIONS.read_text(encoding="utf-8").split("\n## 1.", 1)[0])
    rule = sentence(text, "a step of the organization's conventions check")
    for name in (
        "is planned with the organization's package after the sources' first wave",
        "no release of core waits for it",
        "ADR-0065, decisions 5 and 6",
        "https://github.com/xippios/.github/issues/169",
    ):
        assert name in rule, f"the header: {rule!r} does not name {name!r}"


def test_adr_0039_lets_route_3_go_in_one_sentence_of_adr_0068() -> None:
    # A later amendment of the same day stands in the section as a paragraph of its own.
    paragraphs = amendments("ADR-0039", "2026-11-24")
    mark = f"Amended by {DOCUMENTS} ({DOCUMENTS_QUESTION}):"
    amendment = next((p for p in paragraphs if p.startswith(mark)), paragraphs[0])
    assert amendment.startswith(mark), amendment[:60]
    assert amendment.endswith("."), "the sentence ends its paragraph"
    assert ". " not in amendment, "one sentence"
    for name in ("decision 2's third route", "frozen on a template tag", "§15", "point"):
        assert name in amendment, f"ADR-0039's amendment does not name {name!r}"
    records = {r["id"]: r for r in json.loads(INDEX.read_text(encoding="utf-8"))["records"]}
    assert {"date": "2026-11-24", "by": DOCUMENTS_QUESTION} in records["ADR-0039"]["amended"]
    assert records[DOCUMENTS]["decided_by"] == DOCUMENTS_QUESTION
    assert len(decisions(DOCUMENTS)) == 7, "one decision per part of the documents"


def test_each_question_keeps_the_record() -> None:
    # `coordinate decision show <question>` finds a record by its decider and its amendments.
    records = json.loads(INDEX.read_text(encoding="utf-8"))["records"]
    found = next(r for r in records if r["id"] == RECORD)
    kept = [found["decided_by"], *(entry["by"] for entry in found["amended"])]
    assert kept == list(QUESTIONS)


# The boundary of a source package and the one way of each feature, two records beside ADR-0028
# (https://github.com/xippios/sdk-core/issues/474): §14 holds the boundary's six sentences word
# for word, and each rule stands once, in the section of its subject, citing its decision.

BOUNDARY = "ADR-0060"
WAYS = "ADR-0061"
WAYS_QUESTION = "https://github.com/xippios/sdk-core/issues/474"
READINGS = "https://github.com/xippios/sdk-usda-esr/issues/60"
"""The maintainer's answer that read two rules for the family: the order and a printed time."""

BOUNDARY_RULES = [
    pytest.param(
        2,
        "A task is an upstream operation, a list that orients a caller, or a series over periods",
        ("a caller can set what upstream documents", "ADR-0060, decision 4", "ADR-0001"),
        id="s2-a-task",
    ),
    pytest.param(
        2,
        "A package adds no task that fixes filters, sorts, ranks or cuts for the caller",
        ("a slice", "a ranking", "ADR-0060, decisions 4 and 8"),
        id="s2-no-slice",
    ),
    pytest.param(
        2,
        "A caller can set what upstream documents as a parameter",
        ("upstream's own", "ADR-0060, decision 8"),
        id="s2-the-default",
    ),
    pytest.param(
        3,
        "A package returns each value of upstream's data as upstream states it",
        ("derives no value", "the text stands beside it", "ADR-0060, decision 1"),
        id="s3-values",
    ),
    pytest.param(
        3,
        "reaches a caller twice",
        ("the text as printed", "ADR-0060, decision 8"),
        id="s3-the-text-beside-its-number",
    ),
    pytest.param(
        3,
        "A time that upstream prints is read into the type that keeps everything upstream sends",
        ("naive", "no text stands beside it", "ADR-0060, decision 8", f"{READINGS}, part 3"),
        id="s3-a-printed-time",
    ),
    pytest.param(
        3,
        "Upstream's own name is the name in its API document",
        ("`Field(validation_alias=...)`", "never `Field(alias=...)`", "ADR-0028, decision 2"),
        id="s3-upstream-s-name",
    ),
    pytest.param(
        3,
        "A record that a package shapes itself",
        (
            "four rules",
            "a fixed suffix, `<stem>_number` for a number and `<stem>_label` for a label",
            "a code and its label stand side by side",
            "ADR-0060, decision 7",
        ),
        id="s3-a-shaped-record",
    ),
    pytest.param(
        3,
        "Where the file names no value that such a record needs",
        ("says which", "ADR-0060, decision 7"),
        id="s3-the-one-exception",
    ),
    pytest.param(
        3,
        "A label names a code in upstream's own words",
        ("no list, name, grouping or rule of its own", "ADR-0060, decision 3"),
        id="s3-labels",
    ),
    pytest.param(
        3,
        "A ranking leaves the source packages",
        ("groupings and the joins", "ADR-0060, decision 8"),
        id="s3-rankings",
    ),
    pytest.param(
        4,
        "`vintage` is set only from a release identifier that upstream states",
        ("another flow's release list", "ADR-0060, decisions 2 and 8"),
        id="s4-the-vintage",
    ),
    pytest.param(
        4,
        "A series compares no values across the releases of its periods",
        ("ADR-0060, decision 2",),
        id="s4-a-series",
    ),
    pytest.param(
        4,
        "its one reading of the release",
        ("the catalog's release identifier", "ADR-0060, decision 8"),
        id="s4-a-file-s-reading",
    ),
    pytest.param(
        4,
        "sums no counts into `total`",
        ("unless upstream counts the whole request", "ADR-0060, decision 8"),
        id="s4-the-total",
    ),
    pytest.param(
        8,
        "the cut of an answer over MCP is the one choice made for the caller",
        (
            "Beside a task's own cut of a long value by its `start` and `limit`",
            "changes no value",
            "ADR-0060, decision 4",
            "ADR-0073, decision 3",
        ),
        id="s8-the-cut",
    ),
    pytest.param(
        10,
        "The family check fails a model that a task's `Result[T]` reaches",
        (
            "`<stem>_number` or `<stem>_label`",
            "holds no text",
            "upstream's own name and no reading",
            "ADR-0060, decision 9",
        ),
        id="s10-the-reading-s-check",
    ),
]

WAYS_RULES = [
    pytest.param(
        1, "A task's name starts with one of six verbs", ("ADR-0061, decision 3",), id="s1-verbs"
    ),
    pytest.param(
        1,
        "An argument that upstream does not take is one of eight words",
        (
            "`dest` for a download's path",
            "`start` and `limit` for a part of one answer that the package cuts itself",
            "a slice of the rows of one record or of the characters of one text",
            "counted from 0 as §4 counts offset paging",
            "`include_<field>`, a `bool` that is `False` by default, for a field of the answer "
            "that the package leaves out unless asked",
            "`confirm` last",
            "ADR-0061, decision 4",
            "ADR-0073, decision 1",
        ),
        id="s1-eight-words",
    ),
    pytest.param(
        2,
        "Several values of one upstream filter are one argument that takes a list",
        ("no argument form", "ADR-0061, decision 1"),
        id="s2-a-list",
    ),
    pytest.param(
        2,
        "A package filters after the fetch only where upstream offers no filter of its own",
        ("by equality or by prefix", "ADR-0061, decision 2"),
        id="s2-a-filter-of-its-own",
    ),
    pytest.param(
        2,
        "Within a source one concept stands at one position in every task",
        (
            "a tenant comes first and positional",
            "positional, in the order of upstream's path",
            "every optional filter and every other argument of the package's own is keyword-only",
            "`get_series(region_code, year, *, unit=None)`",
            "`get_balance(tenant, account_id, *, as_of=None)`",
            "ADR-0061, decisions 4 and 5",
            f"{READINGS}, part 1",
        ),
        id="s2-one-order",
    ),
    pytest.param(
        5,
        "No data has one answer per kind of task",
        ("the empty list", "`NotFoundError`", "ADR-0061, decision 6"),
        id="s5-no-data",
    ),
    pytest.param(
        5,
        "A refusal of the call as given names the first problem",
        ("no list of every problem", "ADR-0061, decision 7"),
        id="s5-the-first-problem",
    ),
    pytest.param(
        6,
        "A request that upstream bills and a request that writes are sent once",
        ("its outcome is unknown", "ADR-0061, decision 10", "ADR-0011, amendment 2026-11-24"),
        id="s6-sent-once",
    ),
    pytest.param(
        6,
        "A read-only source of public data gives its client core's response cache",
        ("says why", "ADR-0061, decision 11"),
        id="s6-the-cache",
    ),
    pytest.param(
        8,
        "A task that spends more than one request states",
        ("retries counted", "about two dozen", "ADR-0061, decision 8"),
        id="s8-the-bound",
    ),
    pytest.param(
        8,
        "A source pages a tool only where a second run of its task costs upstream nothing",
        ("ADR-0061, decision 9", "ADR-0047, decision 2, amendment 2026-11-24"),
        id="s8-the-paged-cap",
    ),
    pytest.param(
        10,
        "The family check fails a read task",
        ("bulk or not", "ADR-0061, decision 3"),
        id="s10-the-verbs-check",
    ),
    pytest.param(
        10,
        "A value set that a package writes by hand from upstream's document",
        ("an offline test", "ADR-0061, decision 12"),
        id="s10-a-value-set",
    ),
]


@pytest.mark.parametrize(("number", "phrase", "names"), BOUNDARY_RULES + WAYS_RULES)
def test_each_rule_of_the_boundary_and_the_ways_is_one_sentence_that_cites_its_decision(
    number: int, phrase: str, names: tuple[str, ...]
) -> None:
    rule = sentence(section(number), phrase)
    for name in names:
        assert name in rule, f"§{number}: {rule!r} does not name {name!r}"


def decisions(record: str) -> dict[int, str]:
    """The numbered decisions of a record under `docs/adr/`, each on one line."""
    (path,) = (ROOT / "docs" / "adr").glob(f"{record.removeprefix('ADR-')}-*.md")
    text = path.read_text(encoding="utf-8").split("## Decision", 1)[1].split("\n## ", 1)[0]
    found = re.findall(r"^(\d+)\. (.*?)(?=^\d+\. |\Z)", text, re.MULTILINE | re.DOTALL)
    return {int(number): flat(body) for number, body in found}


def test_section_14_holds_the_six_sentences_word_for_word() -> None:
    # The organization's check quotes §14, so it holds ADR-0060's decisions 1 to 6 as they are.
    text = CONVENTIONS.read_text(encoding="utf-8")
    found = re.search(r"^## 14\. .*?(?=^## |\Z)", text, re.MULTILINE | re.DOTALL)
    assert found, "the conventions have no section 14"
    items = re.findall(
        r"^(\d+)\. (.*?)(?=^\d+\. |^\S|\Z)", found.group(0), re.MULTILINE | re.DOTALL
    )
    held = {int(number): flat(body) for number, body in items}
    stated = decisions(BOUNDARY)
    assert held == {number: stated[number] for number in range(1, 7)}
    assert BOUNDARY in flat(found.group(0)).split(" 1. ")[0], "§14 opens citing ADR-0060"


def test_the_verbs_stand_in_sections_1_and_10_as_the_family_check_reads_them() -> None:
    # The two sentences list exactly the verbs the check looks for, in their order.
    verbs = [f"`{verb}_`" for verb in family._READ_VERBS]
    listed = ", ".join(verbs[:-1]) + f" or {verbs[-1]}"
    for number, phrase in (
        (1, "A task's name starts with one of six verbs"),
        (10, "The family check fails a read task"),
    ):
        rule = sentence(section(number), phrase)
        assert listed in rule, f"§{number}: {rule!r} does not list {listed!r}"


def test_the_review_checklist_judges_the_boundary_and_the_ways_by_their_records() -> None:
    item = checklist_item(2)
    for name in ("boundary of conventions §14", "§3's four rules", BOUNDARY, WAYS):
        assert name in item, f"item 2 does not say {name!r}"


# §5 and ADR-0061, decision 6: a list under one record that upstream lacks answers as upstream
# does (decided by the maintainer in https://github.com/xippios/sdk-core/issues/746), a packaged
# table that no `check` declares is a packaged list there
# (https://github.com/xippios/sdk-core/issues/637), and a period is no such record.

MISSING = "ADR-0061, decision 6, amendment 2026-12-28"
MISSING_QUESTION = "https://github.com/xippios/sdk-core/issues/746"
PERIOD_ROW = "https://github.com/xippios/sdk-core/issues/628"


def no_data_paragraph() -> str:
    """The paragraph of §5 that says how no data answers, on one line."""
    text = CONVENTIONS.read_text(encoding="utf-8")
    (found,) = (p for p in text.split("\n\n") if p.startswith("No data has one answer per kind"))
    return flat(found)


MISSING_RULES = [
    pytest.param(
        "a",
        (
            "`list_labels(thing_id)`",  # a record that `example` packages no list of
            "`example`",
            "packaged list",
            "`NotFoundError`",
            "404",
            "refusal",
            "the empty list with a note",
        ),
        id="a-list-under-one-record",
    ),
    pytest.param(
        "b", ("own list", "`UnknownCode`", "ADR-0074, decision 2"), id="upstream-s-own-list"
    ),
    pytest.param("c", ("`NotFoundError`", "no note", "ADR-0041, decision 8"), id="a-listed-record"),
    pytest.param("c", ("no `check`", "packaged list"), id="a-table-without-a-check"),
    pytest.param(
        "d",
        ("empty 404", "release list", "the empty list", "note", "§4", PERIOD_ROW),
        id="a-period",
    ),
]


@pytest.mark.parametrize(("point", "names"), MISSING_RULES)
def test_each_rule_of_a_list_under_a_missing_record_is_one_sentence_that_cites_its_point(
    point: str, names: tuple[str, ...]
) -> None:
    sentences = re.split(r"(?<=\.) ", no_data_paragraph())
    rules = [rule for rule in sentences if f"{MISSING}, point {point}" in rule]
    assert any(all(name in rule for name in names) for rule in rules), (
        f"§5: no sentence that cites {MISSING}, point {point}, names {names}: {rules}"
    )


def test_section_5_s_tree_gives_not_found_error_to_a_list_under_a_missing_record() -> None:
    text = section(5).replace("│", " ")
    tree = flat(text[text.index("── NotFoundError ") : text.index("── ValidationError ")])
    for name in ("one record", "a list under a record", MISSING):
        assert name in tree, f"§5's tree: {tree!r} does not name {name!r}"


def test_adr_0061_answers_a_list_under_a_missing_record_in_its_one_amendment() -> None:
    opening, *paragraphs = amendments(WAYS, "2026-12-28")
    assert opening.startswith(f"Amended by {MISSING_QUESTION}: "), opening[:60]
    held = {p[1]: p for p in paragraphs if re.match(r"\([a-z]\) ", p)}
    assert sorted(held) == ["a", "b", "c", "d"], f"{WAYS}'s amendment holds four points"
    row = "https://github.com/xippios/sdk-core/issues/637"
    names = {
        "a": ("`NotFoundError`", "404", "whatever the refusal's HTTP status", "note", row),
        "b": ("own list", "No task has to", "`UnknownCode`", "ADR-0074, decision 2", row),
        "c": ("`NotFoundError`", "ADR-0041, decision 8", "no note", "no `check`", row),
        "d": ("empty 404", "own release list", "note", PERIOD_ROW),
    }
    for point, expected in names.items():
        for name in expected:
            assert name in held[point], f"{WAYS}'s amendment, point {point}: no {name!r}"
    (closing,) = (p for p in paragraphs if p.startswith("No source's answer changes"))
    assert closing.endswith("stand as written."), closing[-60:]
    records = {r["id"]: r for r in json.loads(INDEX.read_text(encoding="utf-8"))["records"]}
    assert records[WAYS]["amended"] == [{"date": "2026-12-28", "by": MISSING_QUESTION}]


AMENDED = {
    "ADR-0028": BOUNDARY,
    "ADR-0001": BOUNDARY,
    "ADR-0020": BOUNDARY,
    "ADR-0034": BOUNDARY,
    "ADR-0041": BOUNDARY,
    "ADR-0047": WAYS,
    "ADR-0011": WAYS,
}


def amendments(record: str, date: str) -> list[str]:
    """The paragraphs of a record's `## Amendment <date>` section, its last, each on one line."""
    (path,) = (ROOT / "docs" / "adr").glob(f"{record.removeprefix('ADR-')}-*.md")
    text = path.read_text(encoding="utf-8").split(f"## Amendment {date}", 1)[1]
    return [flat(paragraph) for paragraph in text.split("\n\n") if paragraph.strip()]


@pytest.mark.parametrize(("record", "by"), AMENDED.items())
def test_each_record_the_two_touch_takes_one_sentence_that_points_to_them(
    record: str, by: str
) -> None:
    # A later amendment of the same day stands in the section as a paragraph of its own.
    paragraphs = amendments(record, "2026-11-24")
    amendment = next((p for p in paragraphs if p.startswith(f"Amended by {by}")), paragraphs[0])
    assert amendment.startswith(f"Amended by {by}"), f"{record}: {amendment[:60]!r}"
    assert amendment.endswith("."), f"{record}: the sentence ends its paragraph"
    assert ". " not in amendment, f"{record}: one sentence"
    records = json.loads(INDEX.read_text(encoding="utf-8"))["records"]
    found = next(r for r in records if r["id"] == record)
    assert {"date": "2026-11-24", "by": WAYS_QUESTION} in found["amended"]


# §4 and ADR-0034: the one walk of pages, which refuses at its bound (decided by the human in
# https://github.com/xippios/sdk-core/issues/480).

WALK_QUESTION = "https://github.com/xippios/sdk-core/issues/480"
DECIDED_QUESTION = "https://github.com/xippios/sdk-core/issues/555"
DECIDED = "ADR-0059, amendment 2026-11-24"
"""A piece that a maintainer's answer adds enters with fewer than two consumers when that answer
decided it, as the human decided in https://github.com/xippios/sdk-core/issues/555."""
LEAVING = "ADR-0059, decision 6"
"""The count of consumers is a report by which no piece leaves: no reason for a piece to enter."""


def test_adr_0034_names_the_one_walk_in_one_sentence_after_the_ways() -> None:
    first, walk = amendments("ADR-0034", "2026-11-24")
    assert first.startswith(f"Amended by {BOUNDARY}"), "step 2's sentence stands first"
    assert walk.startswith(f"Amended by {WALK_QUESTION}"), walk[:60]
    assert walk.endswith("."), "the sentence ends the record"
    assert ". " not in walk, "one sentence"
    for name in (
        "decision 2",
        "`paginate_offset` with `collect`",
        "`fetch_pages`",
        "at or past upstream's count",
        "returns nothing",
        "stop rule",
        "has one consumer",
        "key",
        "no consumer",
        "ADR-0061, decision 8",
        DECIDED,
    ):
        assert name in walk, f"ADR-0034's amendment does not name {name!r}"
    # Decision 6 of ADR-0059 speaks of a piece leaving, never of one entering (the organization's
    # check, https://github.com/xippios/sdk-core/pull/552#issuecomment-7138691721, finding 1).
    assert LEAVING not in walk, f"ADR-0034's amendment still cites {LEAVING!r}"
    records = json.loads(INDEX.read_text(encoding="utf-8"))["records"]
    found = next(r for r in records if r["id"] == "ADR-0034")
    assert found["amended"][-2:] == [
        {"date": "2026-11-24", "by": WAYS_QUESTION},
        {"date": "2026-11-24", "by": WALK_QUESTION},
    ]


def test_fetch_pages_s_docstring_cites_the_decided_addition_for_stop_and_key() -> None:
    from xippios.core import fetch_pages

    doc = flat(fetch_pages.__doc__ or "")
    assert DECIDED in doc, f"fetch_pages's docstring does not cite {DECIDED!r}"
    assert LEAVING not in doc, f"fetch_pages's docstring still cites {LEAVING!r}"
    # The README's paragraph on the walk says the same (the review of
    # https://github.com/xippios/sdk-core/pull/558, the panel's carry of step 25's text).
    readme = flat((ROOT / "README.md").read_text(encoding="utf-8"))
    words = readme.split("no source uses it yet. ", 1)[1].split(". ", 1)[0]
    for name in ("fewer than two consumers", "a maintainer's answer decided them", DECIDED):
        assert name in words, f"the README's walk: {words!r} does not name {name!r}"
    assert LEAVING not in words, f"the README's walk still cites {LEAVING!r}"


def test_adr_0059_admits_a_decided_piece_with_fewer_than_two_consumers_in_one_sentence() -> None:
    (amendment,) = amendments("ADR-0059", "2026-11-24")
    assert amendment.startswith(f"Amended by {DECIDED_QUESTION}:"), amendment[:60]
    assert amendment.endswith("."), "the sentence ends the record"
    assert ". " not in amendment, "one sentence"
    for name in (
        "a maintainer's answer adds",
        "fewer than two consumers",
        "when that answer decided it",
        "with its one consumer or with none",
        "the release's statement of core's surface",
        "ADR-0068, decision 6",
        "https://github.com/xippios/sdk-core/issues/485, part 6",
        "decision 8's review",
        "`fetch_pages(stop=, key=)`",
        "`download(headers=)`",
        "`MemoryCache(max_bytes=)`",
        "the rest of decisions 4, 5 and 8",
    ):
        assert name in amendment, f"ADR-0059's amendment does not name {name!r}"
    # The words of decision 4 that the amendment changes, and how far (the review of
    # https://github.com/xippios/sdk-core/pull/558, finding 2).
    for words in (
        '"alone", in "one consumer is enough for the family\'s contract alone"',
        "\"the maintainer's decision on a step's design question stops being a reason of its own\"",
        "give way for a piece that a maintainer's answer to a question names as added",
        "stand for every other piece",
    ):
        assert words in amendment, f"ADR-0059's amendment does not name {words!r}"
    records = json.loads(INDEX.read_text(encoding="utf-8"))["records"]
    found = next(r for r in records if r["id"] == "ADR-0059")
    assert found["amended"] == [{"date": "2026-11-24", "by": DECIDED_QUESTION}]


CACHE_QUESTION = "https://github.com/xippios/sdk-core/issues/479"


def adr_0040_s_cache_amendment() -> str:
    """The paragraph of ADR-0040 that the answer on the cache opens, on one line."""
    (path,) = (ROOT / "docs" / "adr").glob("0040-*.md")
    opening = f"Amended 2026-11-24 by {CACHE_QUESTION}:"
    (paragraph,) = (
        flat(part) for part in path.read_text(encoding="utf-8").split("\n\n") if opening in part
    )
    return paragraph


def test_adr_0040_admits_download_s_headers_with_no_consumer_by_the_decided_addition() -> None:
    # The amendment that the answer on the cache opens gave `headers` no reason (the
    # organization's check on the range, finding 2); the answer on #555 admits it.
    paragraph = adr_0040_s_cache_amendment()
    for name in ("`headers`", "no consumer", DECIDED_QUESTION, DECIDED):
        assert name in paragraph, f"ADR-0040's amendment does not name {name!r}"
    assert "no caller yet" not in paragraph, "ADR-0040's amendment still gives headers no reason"


def test_adr_0040_admits_the_cache_s_max_bytes_with_no_consumer_by_the_decided_addition() -> None:
    # Part 4 of the answer on the cache decided that the cache bounds the bytes it holds in all,
    # and no source passes `max_bytes=`, so it enters as a decided addition too.
    paragraph = adr_0040_s_cache_amendment()
    words = sentence(paragraph, "`max_bytes=`")
    clause = words.split("`max_bytes=`", 1)[1].split("whose default of 64 MiB", 1)[0]
    for name in ("no consumer", "part 4 of the answer on that issue", DECIDED):
        assert name in clause, f"ADR-0040's amendment does not name {name!r} for max_bytes"
    assert "no source passes yet" not in paragraph, "ADR-0040 still gives max_bytes no reason"


def test_section_4_holds_the_walk_and_its_refusal_in_one_sentence() -> None:
    rule = sentence(section(4), "collects every page of an offset-paged list with core's")
    for name in (
        "`fetch_pages(fetch, *, page_size, most, paging)`",
        "retries counted",
        "no request at or past upstream's count",
        "returns nothing",
        "the task's stop rule",
        "the count, the bound, the paging argument, the requests sent, the page reached and the "
        "total of pages",
        "ADR-0061, decision 8",
        "ADR-0034, decision 2, amendment 2026-11-24",
    ):
        assert name in rule, f"§4: {rule!r} does not name {name!r}"
    assert "caps what it collects" not in section(4), "the walk caps nothing: it refuses"


def test_both_records_keep_their_question_and_adr_0041_its_last_amendment() -> None:
    records = {r["id"]: r for r in json.loads(INDEX.read_text(encoding="utf-8"))["records"]}
    assert records[BOUNDARY]["decided_by"] == records[WAYS]["decided_by"] == WAYS_QUESTION
    assert len(decisions(WAYS)) == 12, "one decision per way"
    assert len(records["ADR-0041"]["amended"]) == 2


# §6 and ADR-0011: no write is repeated, and a failed write says its outcome is unknown (decided
# by the human in https://github.com/xippios/sdk-core/issues/480).

SENT_ONCE_QUESTION = WALK_QUESTION  # one question decided the walk and the write sent once


def test_adr_0011_lets_its_two_switches_go_in_one_sentence_after_the_ways() -> None:
    first, once = amendments("ADR-0011", "2026-11-24")
    assert first.startswith(f"Amended by {WAYS}"), "step 2's sentence stands first"
    assert once.startswith(f"Amended by {SENT_ONCE_QUESTION}"), once[:60]
    assert once.endswith("."), "the sentence ends the record"
    assert ". " not in once, "one sentence"
    for name in (
        "`IDEMPOTENT_METHODS` alone",
        "after a 429",
        "decision 1 holds for `GET`, `HEAD` and `OPTIONS`",
        "a renewing bearer's flow sends a write refused with a status of its `renew_on` no "
        "second time",
        "decision 3",
        "`retry_non_idempotent`",
        "`retry_transport_errors`",
        "no keyword and no mark",
        "the request was sent once and that its outcome is unknown",
        "nothing was sent where the connection failed",
        "a 4xx",
        "names the read",
    ):
        assert name in once, f"ADR-0011's amendment does not name {name!r}"
    records = json.loads(INDEX.read_text(encoding="utf-8"))["records"]
    found = next(r for r in records if r["id"] == "ADR-0011")
    assert found["amended"][-2:] == [
        {"date": "2026-11-24", "by": WAYS_QUESTION},
        {"date": "2026-11-24", "by": SENT_ONCE_QUESTION},
    ]


def test_section_6_repeats_a_read_alone_and_says_what_became_of_a_failed_write() -> None:
    retries = sentence(section(6), "Retries with exponential backoff and jitter")
    assert "`GET`, `HEAD` and `OPTIONS` alone" in retries, retries
    assert "retry_non_idempotent" not in section(6), "the switch left the client"
    once = sentence(section(6), "A request that upstream bills and a request that writes")
    for name in (
        "no `POST`, `PUT`, `PATCH` or `DELETE`, not after a 429",
        "`RetryPolicy(max_attempts=1)`",
        "that the request was sent once and that its outcome is unknown",
        "nothing was sent where the connection failed",
        "a write task's docstring names the read",
        "ADR-0061, decision 10",
        "ADR-0011, amendment 2026-11-24",
    ):
        assert name in once, f"§6: {once!r} does not name {name!r}"
    bearer = sentence(section(7), "The base keeps the bearer until 60 seconds")
    for name in (
        "sends a read again, once",
        "a write's refusal goes back to its caller and the next request exchanges first",
        "ADR-0011, amendment 2026-11-24",
    ):
        assert name in bearer, f"§7: {bearer!r} does not name {name!r}"


# §7, §12 and the three records that ADR-0065 amends: core names no publisher, and a source
# depends on its publisher's shared package (decided by the human in
# https://github.com/xippios/sdk-core/issues/485).

PUBLISHER_RECORD = "ADR-0065"
PUBLISHER_QUESTION = "https://github.com/xippios/sdk-core/issues/485"


def test_section_7_puts_a_shared_key_s_code_in_the_publisher_s_shared_package() -> None:
    rule = sentence(section(7), "Code that several sources share for one key")
    for name in (
        "its reading",
        "its issuer's documented answers",
        "one `QuotaPolicy` per process for the key",
        "their publisher's shared package and never in core",
        "ADR-0065, decisions 1 and 3",
    ):
        assert name in rule, f"§7: {rule!r} does not name {name!r}"
    for module in re.findall(r"`(xippios\.core(?:\.[a-z_]+)+)", section(7)):
        assert importlib.util.find_spec(module), f"§7 names {module}, which core does not hold"


SHARED_PACKAGE_RULES = [
    pytest.param(
        "A source may depend on its publisher's shared package",
        (
            "the rules that §11, §12 and §15 have for a dependency on another source package",
            "public names in place of a task layer",
            "on core and on no source",
            "ADR-0021, amendment 2026-11-24",
            "ADR-0065, decision 3",
        ),
        id="s12-the-dependency-on-a-publisher-s-shared-package",
    ),
    pytest.param(
        "A publisher's shared package is held to",
        (
            "§1, §5, §6, §7, §10, §11, §12, §13 and §15",
            "without `docs/upstream/`",
            "to no other section",
            "ADR-0065, decision 3",
        ),
        id="s12-the-sections-that-bind-a-publisher-s-shared-package",
    ),
]


@pytest.mark.parametrize(("phrase", "names"), SHARED_PACKAGE_RULES)
def test_each_rule_of_a_publisher_s_shared_package_is_one_sentence_of_section_12(
    phrase: str, names: tuple[str, ...]
) -> None:
    rule = sentence(section(12), phrase)
    for name in names:
        assert name in rule, f"§12: {rule!r} does not name {name!r}"


AMENDED_BY_PUBLISHER = {
    "ADR-0032": (
        "decision 5 leaves core",
        "whose first record takes the decision",
        "one key variable",
    ),
    "ADR-0021": ("its publisher's shared package", "the task layer", "decision 2 binds nothing"),
    "ADR-0025": (
        # ADR-0065, decision 4: what binds names no real source or publisher, so the test finds
        # the module that the amendment takes back by its places in the record, D-d and point
        # (b), and by the reason, never by its import path
        # (https://github.com/xippios/sdk-core/issues/667).
        "the sentence of D-d",
        "the account registry that point (b) of the amendment of 2026-11-18",
        "core holds no code that knows one publisher",
        "taken back",
        "a shared package of their publisher",
        # https://github.com/xippios/sdk-core/issues/524: the record's last amendment carries
        # what ADR-0011's amendment changed of point (c), the resend after a status of renew_on.
        "point (c)",
        "holds for a read alone",
        "a write refused with that status no second time",
        "ADR-0011's amendment of 2026-11-24 (https://github.com/xippios/sdk-core/issues/480)",
    ),
}


@pytest.mark.parametrize(("record", "names"), AMENDED_BY_PUBLISHER.items())
def test_each_record_adr_0065_amends_takes_one_sentence_that_points_to_it(
    record: str, names: tuple[str, ...]
) -> None:
    # The amendment is the first paragraph of its section: ADR-0025 points to ADR-0073, which
    # changes its decoded view in part, in a paragraph after it, and ADR-0032 takes a later
    # amendment, on the live workflow (https://github.com/xippios/sdk-core/issues/763).
    amendment = amendments(record, "2026-11-24")[0]
    assert amendment.startswith(f"Amended by {PUBLISHER_RECORD} ({PUBLISHER_QUESTION}):")
    assert amendment.endswith("."), f"{record}: the sentence ends its paragraph"
    assert ". " not in amendment, f"{record}: one sentence"
    for name in names:
        assert name in amendment, f"{record}'s amendment does not name {name!r}"
    records = json.loads(INDEX.read_text(encoding="utf-8"))["records"]
    found = next(r for r in records if r["id"] == record)
    dated = [entry for entry in found["amended"] if entry["date"] == "2026-11-24"]
    assert dated[-1] == {"date": "2026-11-24", "by": PUBLISHER_QUESTION}


def test_the_record_that_core_names_no_publisher_keeps_its_question() -> None:
    records = {r["id"]: r for r in json.loads(INDEX.read_text(encoding="utf-8"))["records"]}
    found = records[PUBLISHER_RECORD]
    assert (found["title"], found["decided_by"]) == ("Core names no publisher", PUBLISHER_QUESTION)


def test_the_record_holds_the_organization_s_check_to_no_date_of_core_s_tag() -> None:
    # The maintainer placed the organization's check after the sources' first wave
    # (https://github.com/xippios/.github/issues/170), so core's own test holds the line alone.
    checks = decisions(PUBLISHER_RECORD)[6]
    for name in (
        "https://github.com/xippios/.github/issues/169",
        "https://github.com/xippios/.github/issues/170",
        "after the sources' first wave",
        "core's own test is the one check",
    ):
        assert name in checks, f"{PUBLISHER_RECORD}, decision 6, does not name {name!r}"


# §8: what a write tool's preview shows, and its check (sdk-core#182, decided by the human in
# https://github.com/xippios/sdk-core/issues/369). The confirm rule stays ADR-0036's, decision 9.

PREVIEW_RECORD = "ADR-0050"
PREVIEW_QUESTION = "https://github.com/xippios/sdk-core/issues/369"

PREVIEW_RULES = [
    pytest.param(
        "A write task's preview sends no write and shows the action as the confirmed call would "
        "send it",
        ("ADR-0036, decision 9", "ADR-0050, decision 1"),
        id="s8-what-a-preview-shows",
    ),
    pytest.param(
        "is the write task's choice, and its docstring says whether its preview reads and what "
        "that read costs",
        ("Whether a preview reads first", "ADR-0050, decision 2"),
        id="s8-whether-a-preview-reads",
    ),
    pytest.param(
        "The preview carries `reads: list[str]`",
        ("the operations it read", "`[]` when it read nothing", "ADR-0050, decision 3"),
        id="s8-the-preview-s-reads",
    ),
    pytest.param(
        "fails a write task unless its `Result`'s data has exactly one member tagged "
        "`performed: Literal[False]`",
        ("in every call", "declares `reads`", "ADR-0050, decision 4"),
        id="s8-the-check-of-the-annotations",
    ),
    pytest.param(
        "calls each write tool without `confirm`",
        (
            "dry_run=...",
            "no request but a read",
            "`is_read`",
            "`reads` is empty exactly when it sent no request",
            "ADR-0050, decisions 5 and 6",
        ),
        id="s8-the-dry-run",
    ),
    pytest.param(
        "A source declares `reads` on its preview, and the dry run at its own choice",
        ("off by default", "ADR-0050, decisions 4 and 5"),
        id="s8-when-a-source-declares-reads",
    ),
]


@pytest.mark.parametrize(("phrase", "names"), PREVIEW_RULES)
def test_each_rule_of_the_preview_is_one_sentence_that_cites_its_record(
    phrase: str, names: tuple[str, ...]
) -> None:
    rule = sentence(section(8), phrase)
    for name in names:
        assert name in rule, f"§8: {rule!r} does not name {name!r}"


def test_the_review_checklist_judges_a_write_task_s_preview_by_its_record() -> None:
    item = checklist_item(18)
    for name in (
        "**Write tools**",
        "whether its preview reads first and what the read costs",
        "the source's tests hold it with `assert_write_tools`",
        "conventions §8",
        PREVIEW_RECORD,
    ):
        assert name in item, f"item 18 does not name {name!r}"


def test_the_readme_calls_assert_write_tools_with_the_write_tool_set() -> None:
    # The check takes the write tool set first and no source= (ADR-0063, decision 5).
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    calls = [text[m.end() : m.end() + 80] for m in re.finditer(r"assert_write_tools\(", text)]
    assert len(calls) == 2, f"the README calls assert_write_tools {len(calls)} times, not 2"
    for call in calls:
        start = " ".join(call.split())
        assert start.startswith("mcp_write.build(), write_tasks,"), f"the README calls {start!r}"
        assert "source=" not in call, f"the README passes source= in {start!r}"


def test_the_preview_record_keeps_its_question() -> None:
    # Amended once, when preview_reads left (https://github.com/xippios/sdk-core/issues/475).
    records = json.loads(INDEX.read_text(encoding="utf-8"))["records"]
    found = next(r for r in records if r["id"] == PREVIEW_RECORD)
    amended = [{"date": "2026-11-24", "by": "https://github.com/xippios/sdk-core/issues/475"}]
    assert (found["decided_by"], found["amended"]) == (PREVIEW_QUESTION, amended)


# §10, the layout of fixtures and the recorder: a task's fixtures, the recorder's plain names and
# a secret's encoded forms (decided by the human in https://github.com/xippios/sdk-core/issues/483).

RECORDER_RECORD = "ADR-0066"

RECORDER_RULES = [
    pytest.param(
        "The exchanges of one recording of a task are numbered in the order the task made them",
        (
            "the first as `<case>.json`",
            "from the second on, as `<case>_<k>.json`",
            "ADR-0066, decision 10",
        ),
        id="s10-the-numbering",
    ),
    pytest.param(
        "`record` and `send_once` are the sync functions under their plain names",
        ("`record.async_fn`", "`send_once.async_fn`", "ADR-0066, decision 8"),
        id="s10-the-plain-names",
    ),
    pytest.param(
        "The scrub replaces and verifies each such value in its every form",
        ("percent-encoded", "behind a JSON escape", "ADR-0066, decision 11"),
        id="s10-a-secret-s-encoded-forms",
    ),
]


@pytest.mark.parametrize(("phrase", "names"), RECORDER_RULES)
def test_each_rule_of_the_recorder_is_one_sentence_that_cites_adr_0066(
    phrase: str, names: tuple[str, ...]
) -> None:
    rule = sentence(section(10), phrase)
    for name in (RECORDER_RECORD, *names):
        assert name in rule, f"§10: {rule!r} does not name {name!r}"


def test_the_recording_of_a_task_is_no_rule_of_core_any_more() -> None:
    # ADR-0066, decision 9: record_task went back to its one source, and its refusal of a
    # numbered file beyond the last exchange with it.
    for gone in ("record_task", "ADR-0057", "ADR-0048", "beyond its last exchange writes nothing"):
        assert gone not in section(10), f"§10 still names {gone!r}"


def test_a_recorder_redacts_a_field_of_a_request_and_drops_none_by_adr_0066() -> None:
    # §10, the recorder's rewrite step: what it writes for a field of a request that it must
    # not keep, the maintainer's answer on https://github.com/xippios/sdk-core/issues/439. It
    # drops none of a request's fields, and says nothing of an answer's.
    rule = sentence(section(10), "A recorder writes `REDACTED` in place of the value of a field")
    for name in ("of a request that it must not keep", "drops none of them", "key by key"):
        assert name in rule, f"§10: {rule!r} does not name {name!r}"
    assert "drops no field" not in rule, f"§10: {rule!r} reaches an answer's fields"
    assert "ADR-0066, decision 7" in rule, f"§10: {rule!r} does not cite its record"


# §3, the snapshot: the script's form, the mark of FETCHED.md's form, and no check of a committed
# FETCHED.md without a request, which the maintainer's answer on
# https://github.com/xippios/sdk-core/issues/483, part 3, took back (ADR-0062).

SNAPSHOT_RULES = [
    pytest.param(
        "names its `Snapshot` `SNAPSHOT` at its top level",
        (
            "sends no request and writes no file",
            'if __name__ == "__main__":',
            "sdk-template renders",
            "ADR-0062, decision 3",
        ),
        id="s3-the-name-of-the-declaration",
    ),
    pytest.param(
        "ends `FETCHED.md` with one line that names the file's form",
        ("rewords what the frame writes into the file raises the form", "ADR-0062, decision 8"),
        id="s3-the-mark-of-the-form",
    ),
    pytest.param(
        "No check compares a committed `FETCHED.md` with its script's declaration",
        ("without a request", "`--check`", "the one comparison", "whole", "ADR-0062, decision 9"),
        id="s3-no-check-without-a-request",
    ),
    # https://github.com/xippios/sdk-core/issues/579: what a source's login and its own
    # check across pages meet in the frame.
    pytest.param(
        "A keyed sample is never retried by the frame",
        (
            "a renewing auth sends it once more after a refused bearer",
            "ADR-0062, decision 4",
            "ADR-0025",
        ),
        id="s3-a-keyed-sample-and-a-renewing-auth",
    ),
    pytest.param(
        "A check of one page against another runs in the snapshot's `sections`",
        (
            "before anything is written",
            "returns `()`",
            "`changed`",
            "ADR-0062, decision 5",
        ),
        id="s3-a-check-across-pages-runs-in-sections",
    ),
]


def test_adr_0062_decision_5_states_the_check_of_one_page_against_another() -> None:
    # §3 cites the decision that states the rule, not two that state none of it: finding 2 of the
    # organization's conventions check on
    # https://github.com/xippios/sdk-core/pull/595#issuecomment-7155690175.
    held = decisions("ADR-0062")[5]
    for name in (
        "A check of one page against another",
        "before anything is written",
        "returns `()`",
        "`changed`",
    ):
        assert name in held, f"ADR-0062, decision 5, does not state {name!r}"


@pytest.mark.parametrize(("phrase", "names"), SNAPSHOT_RULES)
def test_each_rule_of_the_snapshot_s_form_is_one_sentence_that_cites_adr_0062(
    phrase: str, names: tuple[str, ...]
) -> None:
    rule = sentence(section(3), phrase)
    for name in names:
        assert name in rule, f"§3: {rule!r} does not name {name!r}"
    assert "the family check" not in rule, f"§3: {rule!r} names a family check that left"
    assert "ADR-0046, decision 6" not in rule, f"§3: {rule!r} cites the check that left"


def test_no_sentence_of_section_3_holds_the_check_without_a_request() -> None:
    # The family check's test of FETCHED.md left with compare_fetched (ADR-0062, decision 9).
    text = section(3)
    for gone in ("compare_fetched", "read back from the file", "differs from its `SNAPSHOT`"):
        assert gone not in text, f"§3 still holds {gone!r}"


# §3, the snapshot: what the frame's attribution check reads and accepts, by the maintainer's
# answer on https://github.com/xippios/sdk-core/issues/437, and the rule on an API document's
# `info` that only the code and its tests stated (https://github.com/xippios/sdk-x/issues/57)
# (finding 2 of the review of https://github.com/xippios/sdk-core/pull/451). ADR-0062,
# decision 10, carries both from ADR-0046, decision 7, and its Consequences, which it
# supersedes, so each rule cites it (finding 5 of the conventions check on
# https://github.com/xippios/sdk-core/pull/552#issuecomment-7138691721).

ATTRIBUTION_DECISION = "ADR-0062, decision 10"
SUPERSEDED = "ADR-0046"

ATTRIBUTION_RULES = [
    pytest.param(
        "The frame's attribution check reads an HTML page's visible text",
        ATTRIBUTION_DECISION,
        (
            "alternative text",
            "where the image stands",
            "no other attribute",
            "without the alternative text",
            "a sample",
        ),
        id="s3-what-the-attribution-check-reads",
    ),
    pytest.param(
        "A statement recorded with a link passes the check only as the text of a link",
        ATTRIBUTION_DECISION,
        ("on any page", "without a link", "vocabulary", "no HTML"),
        id="s3-a-statement-recorded-with-a-link",
    ),
    pytest.param(
        "An API document in JSON names a licence, terms or a contact in its `info`",
        ATTRIBUTION_DECISION,
        ("`license`", "`termsOfService`", "`contact`", "YAML"),
        id="s3-an-api-document-s-info",
    ),
]


@pytest.mark.parametrize(("phrase", "record", "names"), ATTRIBUTION_RULES)
def test_each_rule_of_the_attribution_check_is_one_sentence_that_cites_adr_0062(
    phrase: str, record: str, names: tuple[str, ...]
) -> None:
    rule = sentence(section(3), phrase)
    for name in (record, *names):
        assert name in rule, f"§3: {rule!r} does not name {name!r}"
    assert SUPERSEDED not in rule, f"§3: {rule!r} cites the superseded record"


def test_section_3_cites_no_superseded_record_of_the_frames() -> None:
    # ADR-0062 supersedes ADR-0046 and ADR-0051 whole and numbers their decisions anew.
    for record in ("ADR-0046", "ADR-0051"):
        assert record not in section(3), f"§3 still cites {record}"


def test_no_file_of_the_package_and_no_document_that_binds_cites_a_superseded_record() -> None:
    # A rule cites the record that holds it now, so a docstring of the package cites the
    # successor too: the frame's three still cited ADR-0046, decision 7, for the attribution check
    # (finding 3 of the organization's conventions check on
    # https://github.com/xippios/sdk-core/pull/558#issuecomment-7140020024). The handover names a
    # superseded record only as what a rule's citation replaces, and the records and the
    # changelog tell history, so neither is read here.
    records = json.loads(INDEX.read_text(encoding="utf-8"))["records"]
    superseded = {r["id"] for r in records if r["superseded_by"]}
    paths = [
        *sorted((ROOT / "src").rglob("*.py")),
        CONVENTIONS,
        CHECKLIST,
        DONE,
        ROOT / "README.md",
        ROOT / "CLAUDE.md",
    ]
    cited = [
        f"{path.relative_to(ROOT)}:{number}: {found}"
        for path in paths
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1)
        for found in re.findall(r"ADR-\d{4}", line)
        if found in superseded
    ]
    assert not cited, "cites a superseded record:\n" + "\n".join(cited)


def test_the_review_checklist_holds_the_script_s_form() -> None:
    # No check of core reads the script any more, so the review alone holds its form
    # (ADR-0062, decision 3).
    item = checklist_item(2)
    for name in ("`SNAPSHOT`", "`scripts/refresh_upstream.py`", "ADR-0062, decision 3"):
        assert name in item, f"item 2 does not name {name!r}"
    left = "the family check holds the committed `FETCHED.md`"
    assert left not in item, "item 2 names a family check that left"


# §12 and the code a core PR adds: the maintainer's answer on
# https://github.com/xippios/sdk-core/issues/455, ADR-0058, decision 2: a patch keeps a source's
# package and its callers compatible while a stricter check may fail a source's own test. Its
# decision 1, a fourth reason for one consumer, left for ADR-0059, decision 4.

PATCH_RECORD = "ADR-0058"
PATCH_QUESTION = "https://github.com/xippios/sdk-core/issues/455"
COMPATIBLE = "Core patch releases stay compatible."
"""The sentence of §12 that the organization's check quoted, whose reach ADR-0058 states."""


def test_what_a_core_patch_keeps_compatible_is_one_sentence_that_cites_adr_0058() -> None:
    # It stands right after the sentence it says the reach of, so the check reads them together.
    text = section(12)
    phrase = "A patch of core keeps a source's package and its callers compatible"
    rule = sentence(text, phrase)
    for name in (
        "a check of `xippios.core.testing`",
        "the family check",
        "the recorder",
        "makes stricter",
        "may fail a source's own test at the lock's move",
        "`Adopting core X.Y.Z`",
        PATCH_QUESTION,
        "ADR-0058, decision 2",
    ):
        assert name in rule, f"§12: {rule!r} does not name {name!r}"
    assert f"{COMPATIBLE} {phrase}" in text, f"§12: {phrase!r} does not follow {COMPATIBLE!r}"


SCOPE_RECORD = "ADR-0059"
SCOPE_QUESTION = "https://github.com/xippios/sdk-core/issues/473"
"""The record of core's scope and the question it states: the two-consumer rule of 0.5.0."""


def test_a_core_pr_s_consumers_are_judged_by_the_record_of_core_s_scope() -> None:
    # The definition of done's line on consumers and the review checklist's item 11 judge a core
    # PR by ADR-0059: who a consumer is, what the rule binds, and the family's contract, the one
    # reason for one consumer of a piece that no maintainer's answer names as added. By the
    # amendment, a piece that such an answer names as added may have fewer than two. Neither
    # names ADR-0023's reasons or a maintainer's decision on a step's design question, which the
    # record ended for every other piece.
    done = DONE.read_text(encoding="utf-8").splitlines()
    lines = [flat(line) for line in done if "the two consumers of each piece it adds" in line]
    assert len(lines) == 1, "the definition of done has one line on a core PR's consumers"
    for where, rule in (("the definition of done", lines[0]), ("item 11", checklist_item(11))):
        for name in (
            "the family's contract",
            f"{SCOPE_RECORD}, decisions 1, 2 and 4",
            "a maintainer's answer adds",
            "fewer than two consumers",
            "one consumer or none",
            DECIDED,
        ):
            assert name in rule, f"{where}: {rule!r} does not name {name!r}"
        for gone in ("ADR-0023", "ADR-0058", "the maintainer's decision"):
            assert gone not in rule, f"{where}: {rule!r} still names {gone!r}"


def test_the_definition_of_done_points_core_s_surface_to_the_release_s_two_counts() -> None:
    # Core's README keeps no status table, so its surface stands in the release's statement in
    # two counts (ADR-0068, decision 6; the organization's check on the range, finding 10).
    done = DONE.read_text(encoding="utf-8").splitlines()
    lines = [flat(line) for line in done if "public surface changes are reflected" in line]
    assert len(lines) == 1, "the definition of done has one line on the public surface"
    for name in (
        "`__init__.py`",
        "a source's README status table (conventions §13)",
        "in core",
        "the release's statement of the surface",
        "`scripts/count_surface.py`",
        "ADR-0068, decision 6",
    ):
        assert name in lines[0], f"the definition of done: {lines[0]!r} does not name {name!r}"
    assert "exports and the README status table" not in lines[0], "core keeps no status table"


@pytest.mark.parametrize(
    ("phrase", "decision"),
    [
        ("code that core removed for its one consumer", "decision 2"),
        ("a third never: core takes it in that minor", "decision 5"),
        ("An issue of sdk-core names its consumers", "decision 8"),
    ],
)
def test_the_adoption_s_copies_cite_the_record_of_core_s_scope(phrase: str, decision: str) -> None:
    rule = sentence(section(15), phrase)
    assert f"{SCOPE_RECORD}, {decision}" in rule, f"§15: {rule!r} does not cite {decision}"
    assert "ADR-0023" not in rule, f"§15: {rule!r} cites the superseded record"


def test_the_patch_record_keeps_its_question_and_its_second_decision() -> None:
    records = json.loads(INDEX.read_text(encoding="utf-8"))["records"]
    found = next((r for r in records if r["id"] == PATCH_RECORD), None)
    assert found, f"the index holds no {PATCH_RECORD}"
    assert found["decided_by"] == PATCH_QUESTION
    assert [entry["by"] for entry in found["amended"]] == [SCOPE_QUESTION]
    text = flat((ROOT / found["path"]).read_text(encoding="utf-8"))
    amendment = text.split(f"Amended 2026-11-24 by {SCOPE_QUESTION}:", 1)
    assert len(amendment) == 2, f"{PATCH_RECORD} has no amendment of 2026-11-24"
    for name in ("decision 1 leaves", f"{SCOPE_RECORD}, decision 4", "decision 2", "stands"):
        assert name in amendment[1], f"{PATCH_RECORD}'s amendment does not name {name!r}"


def test_adr_0023_is_superseded_by_the_record_of_core_s_scope() -> None:
    # A reader of ADR-0023 and of the index finds the rule where it stands now.
    records = {r["id"]: r for r in json.loads(INDEX.read_text(encoding="utf-8"))["records"]}
    assert records["ADR-0023"]["superseded_by"] == SCOPE_RECORD
    scope = records[SCOPE_RECORD]
    assert (scope["decided_by"], scope["supersedes"]) == (SCOPE_QUESTION, ["ADR-0023"])
    assert [entry["by"] for entry in records["ADR-0052"]["amended"]][-1] == SCOPE_QUESTION


def test_adr_0052_s_amendment_ends_every_sentence_on_core_s_reader() -> None:
    # Its decision 1, decision 6's example and its third consequence named core's reader of a
    # naive time, which left with ADR-0059, so its amendment of 2026-11-24 ends each of them.
    record = ROOT / "docs" / "adr" / "0052-one-filter-for-a-vintage-taken-back.md"
    text = flat(record.read_text(encoding="utf-8"))
    amendment = text.split(f"Amended 2026-11-24 by {SCOPE_QUESTION}:", 1)
    assert len(amendment) == 2, "ADR-0052 has no amendment of 2026-11-24"
    for name in ("decision 1", "decision 6", "the third consequence", "no longer"):
        assert name in amendment[1], f"ADR-0052's amendment does not name {name!r}"
    assert "the other consequences stand" not in amendment[1], "the third does not stand"


# §8 and §10: a tool's description and its bound, and what a source no longer tests again
# (ADR-0063, decisions 8 and 9; https://github.com/xippios/sdk-core/issues/477 and
# https://github.com/xippios/sdk-core/issues/485, part 7).

CONTRACT_RULES = [
    pytest.param(
        8,
        "A tool's description is the text of its task's docstring before `Args:`",
        ("under 1,000 characters", "into the tool's input schema", "ADR-0063, decision 9"),
        id="s8-the-description-and-its-bound",
    ),
    pytest.param(
        10,
        "A source does not test again what core's adapters answer for every source",
        ("keeps the test of a refusal of its own", "ADR-0063, decision 8"),
        id="s10-no-test-of-core-s-adapters",
    ),
    pytest.param(
        10,
        "no probe of upstream's base URL stands beside them",
        ("one live smoke test", "ADR-0063, decision 8"),
        id="s10-no-live-probe",
    ),
]


@pytest.mark.parametrize(("number", "phrase", "names"), CONTRACT_RULES)
def test_each_rule_of_the_contract_and_the_description_cites_adr_0063(
    number: int, phrase: str, names: tuple[str, ...]
) -> None:
    rule = sentence(section(number), phrase)
    for name in names:
        assert name in rule, f"§{number}: {rule!r} does not name {name!r}"


def test_a_narrowed_tool_set_s_caller_drops_the_caps_of_the_tasks_it_drops() -> None:
    # ADR-0063, decision 4, and ToolSet's docstring said that a copy that drops a task drops its
    # cap, while the check of decision 3 refuses a key of `caps` that names no task of the copy,
    # which the host's adoption on the candidate met
    # (https://github.com/xippios/sdk-core/issues/565).
    from xippios.core.mcp import ToolSet

    items = decisions("ADR-0063")[4].split(" - ")
    (bullet,) = (item for item in items if item.startswith("a narrowed copy"))
    docstring = flat(ToolSet.__doc__ or "").replace("``", "`")
    for name, text in (("ADR-0063, decision 4", bullet), ("ToolSet's docstring", docstring)):
        assert "a copy that drops a task drops its cap" not in text, f"{name} still says so"
        for words in (
            "the caller drops the cap of each task it drops",
            "with `caps=` beside `tasks=` in the same `replace`",
            "refuses the copy with a `ValueError` naming the key",
        ):
            assert words in text, f"{name} does not say {words!r}"


def test_adr_0063_and_tool_set_s_docstring_say_what_each_refusal_of_a_tool_set_names() -> None:
    # The refusal of a key of `caps` names the key, and those of a write task without `confirm`
    # and of a paged cap name the tool (`_check`), where decision 3 and the docstring's Raises
    # said of each that it names the tool (the review of
    # https://github.com/xippios/sdk-core/pull/568, finding 1).
    from xippios.core.mcp import ToolSet

    rule = sentence(decisions("ADR-0063")[3], "Each refusal is a `ValueError`")
    raises = flat((ToolSet.__doc__ or "").split("Raises:", 1)[1]).replace("``", "`")
    for name, text in (("ADR-0063, decision 3", rule), ("ToolSet's Raises", raises)):
        assert "names the tool and says why" not in text, f"{name} still says so of each"
        for words in (
            "the refusal of a key of `caps` names the key",
            "the refusals of the other two checks name the tool",
        ):
            assert words in text, f"{name} does not say {words!r}"


def test_core_s_text_says_what_a_host_meets_of_a_tool_set_s_options() -> None:
    # The host's adoption on the candidate met three things that core's text left unsaid, none a
    # fault of the code (https://github.com/xippios/sdk-core/issues/571): what a hook sets is
    # the process's, a ceiling's value among it, so every endpoint of a host holds one value; a
    # `XippiosError` that a hook raises reaches a host, which stops as `main` does; and
    # `option_defaults()` holds no tenant's option, which `main` alone adds (`_add_tenant`).
    from xippios.core import Ceiling
    from xippios.core.mcp import ToolSet

    process = "every endpoint that a host serves from one process"
    error = ("`XippiosError`", "exit status 2", "a host")
    tenant = ("`--<param>`", "no such attribute under a host")
    readme = flat((ROOT / "README.md").read_text(encoding="utf-8"))
    host = readme.split("A host builds one server from the tool sets of several packages", 1)[1]
    host = host.split("## HTTP routes", 1)[0]
    args = flat(ToolSet.__doc__ or "").replace("``", "`")
    hook = args.split("apply_options: ", 1)[1].split(" read_only: ", 1)[0]
    texts = {
        "Ceiling's docstring": (flat(Ceiling.__doc__ or "").replace("``", "`"), (process,)),
        "the README's ceiling": (
            sentence(readme, "The entry point, and a host that applies"),
            (process,),
        ),
        "ToolSet's apply_options": (hook, error),
        "option_defaults' docstring": (
            flat(ToolSet.option_defaults.__doc__ or "").replace("``", "`"),
            tenant,
        ),
        "the README's host paragraph": (host, (process, *error, *tenant)),
        "ADR-0063, decision 4": (decisions("ADR-0063")[4], (process, *error, *tenant)),
    }
    for name, (text, phrases) in texts.items():
        for words in phrases:
            assert words in text, f"{name} does not say {words!r}"
    assert "one MCP server per process" not in texts["Ceiling's docstring"][0]


def test_no_sentence_of_section_8_makes_the_whole_docstring_the_description() -> None:
    assert "The function docstring is the tool description" not in section(8)


# §12, a failed release run: the recovery stood in the handover's part of core 0.2.1 and moved to
# §12 when the handover kept one part (ADR-0068, decision 5), citing ADR-0039, decision 6, which
# states none of it. ADR-0069 states the four rules as they stand, among them that a release PR
# is not merged while another release run waits at `pypi`, the one constraint that the missing
# `concurrency` group adds to ADR-0039, decision 3: finding 2 of the organization's conventions
# check on https://github.com/xippios/sdk-core/pull/558#issuecomment-7140020024
# (https://github.com/xippios/sdk-core/issues/559).

FAILED_RUN = "ADR-0069"
"""The record of how a release run that fails is finished."""
RELEASE_TRAIN = "ADR-0039"
"""The release train's record, whose decision 6 states none of the four rules."""
MERGE = "ADR-0039, decision 3"
"""Who merges a release PR, and when, is the process of the work, but for ADR-0069's one
constraint."""


@pytest.mark.parametrize(
    ("phrase", "decision", "names"),
    [
        pytest.param(
            "A release run that fails is finished by its own jobs",
            1,
            ("never by a push", '"Re-run failed jobs"', "`release-check`", "a patch release"),
            id="its-own-jobs",
        ),
        pytest.param(
            "A `ci` that fails before the tag is re-run",
            2,
            ("the deployment-branch policy of `pypi`", "to `main`"),
            id="before-the-tag",
        ),
        pytest.param(
            "`publish.yml` keeps no `concurrency` group",
            3,
            (
                "one pending run of a group",
                "both find the version untagged",
                "not merged while another release run waits at `pypi`",
            ),
            id="no-concurrency-group",
        ),
        pytest.param(
            "Where two runs found the version untagged",
            4,
            ("the run whose commit is the release", "rejects", "made again as a patch"),
            id="two-runs",
        ),
    ],
)
def test_section_12_says_how_a_failed_release_run_is_finished_by_adr_0069(
    phrase: str, decision: int, names: tuple[str, ...]
) -> None:
    # One sentence per rule, citing the decision of the record that states it as it stands.
    rule = sentence(section(12), phrase)
    for name in (*names, f"{FAILED_RUN}, decision {decision}"):
        assert name in rule, f"§12: {rule!r} does not name {name!r}"
    assert RELEASE_TRAIN not in rule, f"§12: {rule!r} cites the release train's record"
    held = decisions(FAILED_RUN)[decision]
    for name in names:
        assert name in held, f"{FAILED_RUN}, decision {decision}, does not state {name!r}"


def test_adr_0069_adds_one_constraint_on_a_release_pr_s_merge_to_adr_0039_decision_3() -> None:
    # The missing `concurrency` group lets two runs find the version untagged, so the record
    # adds that one constraint to ADR-0039, decision 3, and leaves the rest of who merges a
    # release PR, and when, to the process of the work.
    held = decisions(FAILED_RUN)[3]
    for name in (MERGE, "the one constraint", "the process of the work"):
        assert name in held, f"{FAILED_RUN}, decision 3, does not name {name!r}"


def test_the_record_of_a_failed_release_run_stands_beside_the_release_train() -> None:
    # It states rules that no record held and supersedes nothing. ADR-0039 held two amendments
    # already, so the constraint on its decision 3 is a record of its own: ADR-0039 keeps its two
    # amendments, names ADR-0069 in a status field that the index keeps under `other`, as
    # ADR-0024 names ADR-0025, and points to it in one paragraph of its section of the day (the
    # findings of the reviews of https://github.com/xippios/sdk-core/pull/562).
    records = {r["id"]: r for r in json.loads(INDEX.read_text(encoding="utf-8"))["records"]}
    found = records[FAILED_RUN]
    assert found["decided_by"] == DOCUMENTS_QUESTION
    assert (found["supersedes"], found["amends"]) == ([], [])
    assert len(decisions(FAILED_RUN)) == 4, "one decision per rule of §12"
    train = records[RELEASE_TRAIN]
    assert train["superseded_by"] is None
    assert len(train["amended"]) == 2, "the release train keeps its two amendments"
    assert f"Decision 3 constrained by {FAILED_RUN} (2026-11-24)" in train["other"]
    paragraphs = amendments(RELEASE_TRAIN, "2026-11-24")
    pointer = next((p for p in paragraphs if p.startswith(FAILED_RUN)), paragraphs[-1])
    assert pointer.startswith(f"{FAILED_RUN} ({DOCUMENTS_QUESTION}), decision 3,"), pointer[:60]
    for name in (
        "adds to decision 3 the one constraint",
        "not merged while another release run waits at `pypi`",
        "stand as written",
    ):
        assert name in pointer, f"{RELEASE_TRAIN}'s pointer does not name {name!r}"


def test_the_handover_cites_the_record_for_a_failed_release_run() -> None:
    text = flat((ROOT / "docs" / "handover.md").read_text(encoding="utf-8"))
    item = text.split("**§12, versioning and releases**", 1)[1].split("- **§13", 1)[0]
    rule = sentence(item, "how a release run that fails is finished")
    assert FAILED_RUN in rule, f"the handover: {rule!r} does not cite {FAILED_RUN}"
    assert f"{RELEASE_TRAIN}, decision 6" not in rule, f"the handover: {rule!r} cites decision 6"


# The two sentences that step 26 added to §12 cite the records that state them: findings 1 and 2
# of the organization's conventions check on
# https://github.com/xippios/sdk-core/pull/595#issuecomment-7155690175
# (https://github.com/xippios/sdk-core/issues/597).

TEMPLATE_CHANGELOG = "https://github.com/xippios/sdk-template/issues/300, part 4"
"""The maintainer's answer on how sdk-template's own changelog keeps its older sections."""


def test_section_12_s_sentence_on_sdk_template_s_changelog_cites_adr_0068() -> None:
    rule = sentence(section(12), "sdk-template's own `CHANGELOG.md`")
    names = (
        "the oldest tag that a source records",
        "names the tag whose file holds the older ones",
    )
    for name in (*names, f"{DOCUMENTS}, decision 5", TEMPLATE_CHANGELOG):
        assert name in rule, f"§12: {rule!r} does not name {name!r}"
    held = decisions(DOCUMENTS)[5]
    for name in ("sdk-template's own `CHANGELOG.md`", *names, TEMPLATE_CHANGELOG):
        assert name in held, f"{DOCUMENTS}, decision 5, does not state {name!r}"
    text = flat((ROOT / "docs" / "handover.md").read_text(encoding="utf-8"))
    item = text.split("**§12, versioning and releases**", 1)[1].split("- **§13", 1)[0]
    line = sentence(item, "sdk-template's own `CHANGELOG.md`")
    assert f"{DOCUMENTS}, decision 5" in line, f"the handover: {line!r} does not cite it"


def test_section_12_scopes_the_race_s_remedy_to_a_release_with_a_pypi_stage() -> None:
    rule = sentence(section(12), "This remedy of the race")
    for name in ("a `pypi` stage", "`release.yml`", f"{FAILED_RUN}, decisions 3 and 4"):
        assert name in rule, f"§12: {rule!r} does not name {name!r}"
    held = decisions(FAILED_RUN)
    for decision in (3, 4):
        assert "a `pypi` stage" in held[decision], f"{FAILED_RUN}, decision {decision}: no scope"
    assert "`release.yml`" in held[3], f"{FAILED_RUN}, decision 3, does not name `release.yml`"
    (path,) = (ROOT / "docs" / "adr").glob(f"{FAILED_RUN.removeprefix('ADR-')}-*.md")
    consequences = flat(path.read_text(encoding="utf-8").split("## Consequences", 1)[1])
    assert "one sentence each" not in consequences, "the Consequences count one sentence each"


def test_section_13_s_rule_on_a_workflow_s_comments_cites_its_record() -> None:
    # Finding 6 of the conventions check on
    # https://github.com/xippios/sdk-core/pull/552#issuecomment-7138691721: the rule cites
    # ADR-0039's amendment, with the organization's issue beside it.
    rule = sentence(section(13), "A workflow carries no comment but the version")
    for name in (
        "ADR-0039, decision 7, amendment 2026-11-24",
        "https://github.com/xippios/.github/issues/111",
    ):
        assert name in rule, f"§13: {rule!r} does not name {name!r}"


# A release PR told by its title: by the answer on https://github.com/xippios/sdk-core/issues/561
# core's `main` carries the coming version before its tag and the release PR raises none, so the
# review checklist's item 13, which told a release PR by the version in `pyproject.toml`
# changed, and ADR-0039, decision 2, which tells it by its version, no longer held for core:
# finding 2 of the organization's conventions check on
# https://github.com/xippios/sdk-core/pull/572#issuecomment-7142719021.

VERSION_RECORD = "ADR-0070"
"""The record of core's version before its tag and of a release PR told by its title."""
VERSION_QUESTION = "https://github.com/xippios/sdk-core/issues/561"
FRAGMENT_QUESTION = "https://github.com/xippios/sdk-core/issues/566"
ORGANIZATION_CHECK = (
    "https://github.com/xippios/.github/blob/main/.github/workflows/conventions.yml"
)
"""The organization's workflow, whose job tells a release PR by its label or its title."""
GATE = "https://github.com/xippios/.github/pull/124"
"""The organization's gate, which reviews a title that is `X.Y.Z Release` whole."""
ANSWER_QUESTION = "https://github.com/xippios/sdk-core/issues/575"
"""The answer that kept the record, its version before the tag written for 0.5.0 alone."""
RELEASE_TITLE = "`X.Y.Z Release` whole"
RELEASE_LABEL = "the `release` label"


def test_the_review_checklist_tells_a_release_pr_by_its_title() -> None:
    # The item's parenthesis tells a release PR; the files and the refresh it judges stay.
    item = checklist_item(13)
    tell = item.split("):", 1)[0]
    for name in (RELEASE_TITLE, RELEASE_LABEL, f"{VERSION_RECORD}, decision 3"):
        assert name in tell, f"item 13 does not tell a release PR by {name!r}"
    assert "`pyproject.toml` changed" not in item, "item 13 tells a release PR by its version"
    for name in ("it changes only the files of conventions §12", "the reference-data refresh"):
        assert name in item, f"item 13 no longer says {name!r}"


def test_the_record_of_core_s_version_before_its_tag_states_the_answer() -> None:
    # Decisions 1 and 2 are the answer on #561 with its fragment (#566), for 0.5.0 alone, as #575
    # kept them, and a later release stays with §12 as it stands; decision 3 is the tell that
    # follows, the organization's gate's, which reviews a title that is `X.Y.Z Release` whole
    # (the findings of the review of https://github.com/xippios/sdk-core/pull/574).
    records = {r["id"]: r for r in json.loads(INDEX.read_text(encoding="utf-8"))["records"]}
    found = records[VERSION_RECORD]
    assert found["decided_by"] == VERSION_QUESTION
    assert (found["supersedes"], found["amends"], found["amended"]) == ([], [], [])
    held = decisions(VERSION_RECORD)
    assert sorted(held) == [1, 2, 3], f"{VERSION_RECORD} holds three decisions"
    names = {
        1: (
            "core's `pyproject.toml`",
            "`uv.lock`",
            "`src/`",
            "`~=0.5.0`",
            "https://github.com/xippios/sdk-core/pull/564",
            FRAGMENT_QUESTION,
            "A later release of core is left to conventions §12 as it stands",
        ),
        2: ("0.5.0 release PR raises no version", "`## [0.5.0] - `", "`v0.5.0`", "§12"),
        3: (
            RELEASE_TITLE,
            RELEASE_LABEL,
            ORGANIZATION_CHECK,
            GATE,
            VERSION_QUESTION,
            ANSWER_QUESTION,
            f"{RELEASE_TRAIN}, decision 2",
        ),
    }
    for number, expected in names.items():
        for name in expected:
            assert name in held[number], f"{VERSION_RECORD}, decision {number}: no {name!r}"
    for number in (1, 2):
        assert "X.Y" not in held[number], f"{VERSION_RECORD}, decision {number}, is for 0.5.0"
    (path,) = (ROOT / "docs" / "adr").glob(f"{VERSION_RECORD.removeprefix('ADR-')}-*.md")
    text = flat(path.read_text(encoding="utf-8"))
    assert "ends in" not in text, f"{VERSION_RECORD} tells a release title by its end"
    assert GATE in text.split("## Decision", 1)[0], f"{VERSION_RECORD}'s Context cites no gate"


def test_adr_0039_points_to_the_record_that_tells_a_release_pr_by_its_title() -> None:
    # ADR-0039 holds two amendments, so it names the record in a status field that the index
    # keeps under `other`, as it names ADR-0069, and points to it in one paragraph of its
    # section of the day; its decision 2 stands as written.
    records = {r["id"]: r for r in json.loads(INDEX.read_text(encoding="utf-8"))["records"]}
    train = records[RELEASE_TRAIN]
    assert len(train["amended"]) == 2, "the release train keeps its two amendments"
    assert train["other"] == [
        f"Decision 3 constrained by {FAILED_RUN} (2026-11-24)",
        f"Decision 2 changed in part by {VERSION_RECORD} (2026-11-24)",
    ]
    assert "a release PR is told by its version" in decisions(RELEASE_TRAIN)[2]
    pointer = amendments(RELEASE_TRAIN, "2026-11-24")[-1]
    assert pointer.startswith(f"{VERSION_RECORD} ({VERSION_QUESTION}), decision 3,"), pointer[:60]
    for name in (
        "changes decision 2 in part",
        RELEASE_TITLE,
        RELEASE_LABEL,
        "carries 0.5.0 before its tag",
        "stand as written",
    ):
        assert name in pointer, f"{RELEASE_TRAIN}'s pointer does not name {name!r}"


# Four cases that the conventions check on the proving pull requests found open, each answered by
# the maintainer in a prompted dialog: one sentence of the conventions each, citing its record and
# its question, and the record new in 0.5.0 states it (https://github.com/xippios/sdk-core/issues/612).

OPEN_CASES = [
    pytest.param(
        8,
        "An answer that the response cache holds is one under `cache_max_bytes`",
        (
            "within its path's lifetime",
            "says why in its `CLAUDE.md`",
            "ADR-0061, decision 9",
            "ADR-0040, decision 3",
            "https://github.com/xippios/sdk-core/issues/608",
        ),
        ("ADR-0061", 9, ("under `cache_max_bytes` within its path's lifetime", "`CLAUDE.md`")),
        id="s8-an-answer-that-the-cache-holds",
    ),
    pytest.param(
        10,
        "A recorded body that no route serves and no `classify` reads",
        (
            "a replaced wrapper or straight to a parser",
            "the input's sentence",
            "`kind 3` or `kind 4`",
            "ADR-0043, decision 5",
            "https://github.com/xippios/sdk-core/issues/609",
        ),
        ("ADR-0064", 3, ("A recorded body that no route serves", "`kind 3` or `kind 4`")),
        id="s10-a-recorded-body-as-an-input",
    ),
    pytest.param(
        4,
        "A catalogue on another origin of the publisher goes as its files go",
        (
            "without its credentials",
            "under its one limiter",
            "ADR-0037, decision 4",
            "ADR-0033, decision 1",
            "ADR-0060, decision 8",
            "https://github.com/xippios/sdk-core/issues/610",
        ),
        ("ADR-0060", 8, ("A catalogue on another origin of the publisher", "one limiter")),
        id="s4-a-catalogue-on-another-origin",
    ),
    pytest.param(
        2,
        "A documented parameter that a caller cannot set yet stands",
        (
            "`## Scope`",
            "its public issue",
            "ADR-0060, decision 8",
            "https://github.com/xippios/sdk-core/issues/611",
        ),
        ("ADR-0060", 8, ("A documented parameter that a caller cannot set yet", "`## Scope`")),
        id="s2-a-parameter-a-caller-cannot-set-yet",
    ),
]


@pytest.mark.parametrize(("number", "phrase", "names", "held"), OPEN_CASES)
def test_each_open_case_is_one_sentence_that_its_record_states(
    number: int,
    phrase: str,
    names: tuple[str, ...],
    held: tuple[str, int, tuple[str, ...]] | None,
) -> None:
    rule = sentence(section(number), phrase)
    for name in names:
        assert name in rule, f"§{number}: {rule!r} does not name {name!r}"
    if held is not None:
        record, decision, words = held
        stated = decisions(record)[decision]
        for word in words:
            assert word in stated, f"{record}, decision {decision}, does not state {word!r}"


def test_section_10_s_input_case_gives_no_example_that_takes_a_kind() -> None:
    # The examples of a value that takes a kind went stale: the input case cites its record alone.
    rule = sentence(section(10), "is an input of the test and takes no kind")
    assert "a time value given to a model" not in rule, f"§10: {rule!r} keeps its stale example"


# §2 and ADR-0060, decision 8: a default page smaller than upstream's, in three cases (decided by
# the maintainer in https://github.com/xippios/sdk-core/issues/648).

PAGE_QUESTION = "https://github.com/xippios/sdk-core/issues/648"
PAGE_CASES = (
    "a smaller page than upstream",
    "where upstream bills each row that it returns",
    "where the task sends one more request for each row",
    "where upstream documents no default",
    "docstring then names upstream's own default, or says that upstream documents none, and why "
    "the package's is smaller",
)


def test_section_2_lets_a_default_page_be_smaller_than_upstream_s_in_one_sentence() -> None:
    rule = sentence(section(2), "may default to a smaller page than upstream")
    for name in (*PAGE_CASES, "ADR-0060, decision 8, amendment 2026-12-02"):
        assert name in rule, f"§2: {rule!r} does not name {name!r}"
    # The clause is about a page's size, so the rule of every other default stands before it.
    default = sentence(section(2), "a package's default for it is upstream's own")
    assert section(2).index(default) < section(2).index(rule)
    item = checklist_item(2)
    assert "a default page smaller than upstream's, which conventions §2 permits" in item


def test_adr_0060_names_the_smaller_default_page_in_one_sentence_its_last_amendment() -> None:
    # ADR-0073's pointer to its change of decision 4 follows the amendment, its own paragraph.
    amendment = amendments(BOUNDARY, "2026-12-02")[0]
    assert amendment.startswith(f"Amended by {PAGE_QUESTION}:"), amendment[:60]
    assert amendment.endswith("."), "the sentence ends its paragraph"
    assert ". " not in amendment, "one sentence"
    for name in (
        "decision 8",
        *PAGE_CASES,
        "the default of every other parameter stays upstream's own",
        "no default page larger than upstream's",
        "asks nothing new of a source",
    ):
        assert name in amendment, f"{BOUNDARY}'s amendment does not name {name!r}"
    records = {r["id"]: r for r in json.loads(INDEX.read_text(encoding="utf-8"))["records"]}
    assert records[BOUNDARY]["amended"] == [
        {"date": "2026-11-29", "by": "https://github.com/xippios/sdk-core/issues/644"},
        {"date": "2026-12-02", "by": PAGE_QUESTION},
    ]


# §2 and ADR-0033, decision 1, point 3: a dependent sends nothing to a host that its dependency
# sends to, and the live workflow's one request to that dependency's address is no task's (decided
# by the maintainer in https://github.com/xippios/sdk-template/issues/370;
# https://github.com/xippios/sdk-core/issues/777).

PACE = "ADR-0033"
ADDRESS_QUESTION = "https://github.com/xippios/sdk-template/issues/370"
ADDRESS_ASKED = f"{PACE}, decision 1, amendment 2026-12-29"


def test_section_2_names_the_live_workflow_s_one_request_in_the_sentence_of_its_rule() -> None:
    rule = sentence(section(2), f"{ADDRESS_ASKED})")
    kept, request = rule.split("the one request")
    for name in ("sends nothing", "dependency's tasks alone"):
        assert name in kept, f"§2, what stays: {kept!r} does not name {name!r}"
    for name in (
        "live workflow (§10)",
        "in a run",
        "before its tests",
        "without a credential",
        "no task",
        "no client",
        "ADR-0021, §12",
    ):
        assert name in request, f"§2, the workflow's request: {request!r} does not name {name!r}"
    # No other sentence of §2 speaks of the workflow, so none lets a further request pass.
    named = [s for s in re.split(r"(?<=\.) ", section(2)) if "live workflow" in s]
    assert named == [rule]


def test_adr_0033_bounds_the_live_workflow_s_request_in_its_one_amendment() -> None:
    opening, asked, kept, closing = amendments(PACE, "2026-12-29")
    assert opening.startswith(f"Amended by {ADDRESS_QUESTION}: "), opening[:60]
    for name in (
        "`live`",
        "at most one GET",
        "in a run",
        "without a credential",
        "no redirect",
        "not tried again",
        "`restart`",  # its new run asks anew
        "ADR-0032, amendment 2026-12-29",
        LIVE_QUESTION,
    ):
        assert name in asked, f"{PACE}'s amendment, the request: no {name!r}"
    for name in ("tasks alone", "own client sends nothing", "limiter alone", "no other request"):
        assert name in kept, f"{PACE}'s amendment, what stays: no {name!r}"
    assert closing.endswith("stand as written."), closing[-60:]
    records = {r["id"]: r for r in json.loads(INDEX.read_text(encoding="utf-8"))["records"]}
    assert records[PACE]["amended"] == [{"date": "2026-12-29", "by": ADDRESS_QUESTION}]


# §3 and §14: the rule on own lists names the fixed table of a report's layout, its one exception,
# which §3's sentence on a shaped record allows (the conventions check's finding,
# https://github.com/xippios/sdk-core/pull/650#issuecomment-7347582901).

FIXED_TABLE = "ADR-0060, decision 7, amendment 2026-11-29"


def test_section_3_names_the_fixed_table_beside_the_rule_on_own_lists() -> None:
    rule = sentence(section(3), "a package builds no list, name, grouping or rule of its own")
    for name in (
        "with one exception, the fixed table of a report's layout",
        "ADR-0060, decision 3",
        FIXED_TABLE,
    ):
        assert name in rule, f"§3: {rule!r} does not name {name!r}"
    # The sentence that allows the table cites the same amendment and stands before the rule.
    allowed = sentence(section(3), "from a fixed table of the report's layout")
    assert FIXED_TABLE in allowed
    assert section(3).index(allowed) < section(3).index(rule)


def test_section_14_s_opening_points_to_the_third_sentence_s_exception() -> None:
    # The six sentences stand word for word as the record has them, so the opening holds the link.
    opening = section(14).split(" 1. ")[0]
    assert "§3 that of the third sentence with its one exception" in opening, f"§14: {opening!r}"


# The host leaves the family's public packages, so the conventions, the review checklist and the
# definition of done bind the `sdk-*` repositories and say once that the host keeps its own
# (ADR-0072; https://github.com/xippios/sdk-core/issues/692), and the record names no way to the
# host, whose access is its own (https://github.com/xippios/sdk-core/issues/696).

LEAVE = "ADR-0072"
LEAVE_QUESTION = "https://github.com/xippios/sdk-core/issues/692"
ACCESS_QUESTION = "https://github.com/xippios/sdk-core/issues/696"
"""The maintainer's answer that the record changes ADR-0026's decision 10 too and names no way of
authentication, which amends the record."""
HOST_RECORD = "ADR-0026"
HOST = "host `xippios-mcp`"
BOUND_BY_THE_FAMILY = (
    "where ADR-0026 binds it",
    "A group of the host",
    "not the host's",
    "for the host",
    "ADR-0026, decision 1)",
    "ADR-0026, amendment 2026-11-18, point e",
)
"""The words by which a document bound the host, gone with ADR-0072, decision 2."""


def test_the_conventions_bind_the_sdk_repositories_and_say_that_the_host_keeps_its_own() -> None:
    text = flat(CONVENTIONS.read_text(encoding="utf-8"))
    head = text.split(" ## 1. ", 1)[0]
    assert head.startswith("# xippios SDK family — conventions Version 1.35 · "), head[:60]
    scope = sentence(head, "applies to every `sdk-*` repository under github.com/xippios")
    assert "host" not in scope, f"the version line binds the host: {scope!r}"
    own = sentence(head, f"The {HOST}")
    for name in (
        "is no public package of the family",
        "keeps its own",
        f"{LEAVE}, decisions 1 and 2",
    ):
        assert name in own, f"the header: {own!r} does not name {name!r}"
    adoption = sentence(section(15), f"The {HOST}")
    for name in ("adopts a core release by its own procedure", f"{LEAVE}, decision 2"):
        assert name in adoption, f"§15: {adoption!r} does not name {name!r}"
    for words in BOUND_BY_THE_FAMILY:
        assert words not in text, f"the conventions still bind the host: {words!r}"


@pytest.mark.parametrize("path", [CHECKLIST, DONE], ids=lambda path: path.name)
def test_the_review_documents_say_that_the_host_keeps_its_own(path: Path) -> None:
    text = flat(path.read_text(encoding="utf-8"))
    own = sentence(text, f"The {HOST} keeps its own")
    assert f"{LEAVE}, decision 2" in own, f"{path.name}: {own!r}"
    for words in BOUND_BY_THE_FAMILY:
        assert words not in text, f"{path.name} still binds the host: {words!r}"


def test_the_record_of_the_host_s_leave_changes_four_decisions_of_adr_0026() -> None:
    records = {r["id"]: r for r in json.loads(INDEX.read_text(encoding="utf-8"))["records"]}
    assert records[LEAVE]["decided_by"] == LEAVE_QUESTION
    assert records[LEAVE]["amended"] == [{"date": "2026-12-14", "by": ACCESS_QUESTION}]
    (amendment,) = amendments(LEAVE, "2026-12-14")
    assert amendment.startswith(f"Amended 2026-12-14 by {ACCESS_QUESTION}:"), amendment[:60]
    for name in (
        "decision 10",
        "names no way of authentication",
        "decision 3 rests on that answer",
    ):
        assert name in amendment, f"{LEAVE}'s amendment does not name {name!r}"
    assert records[HOST_RECORD]["other"] == [
        f"Decision {number} changed in part by {LEAVE} (2026-12-14)" for number in (1, 2, 5, 10)
    ]
    assert len(records[HOST_RECORD]["amended"]) == 2, "the host's record keeps its two amendments"
    held = decisions(LEAVE)
    assert sorted(held) == [1, 2, 3, 4, 5], f"{LEAVE} holds five decisions"
    names = {
        1: ("is private", "publishes nothing to a registry", "no image as a product", "decision 2"),
        2: ("its own release procedure", "definition of done no longer bind it"),
        3: ("is authenticated", "what stands in front of", "decision 5", "decision 10"),
        4: ("builds on sdk-core and the sources as released", "ADR-0063, decision 4"),
        5: ("part (b) has nothing left to hold", "part (e)'s rule", "point (e) gives way"),
    }
    for number, expected in names.items():
        for name in expected:
            assert name in held[number], f"{LEAVE}, decision {number}: no {name!r}"
    pointer = amendments(HOST_RECORD, "2026-11-18")[-1]  # after the amendment of 2026-11-24
    assert pointer.startswith(f"{LEAVE} ({LEAVE_QUESTION}) changes decisions 1, 2, 5 and 10"), (
        pointer[:60]
    )
    assert pointer.endswith("the rest of the amendments above stand as written."), pointer[-60:]
    # The record says where the host's access is decided and names no way to it, and the pointer
    # neither (https://github.com/xippios/sdk-core/issues/696).
    (path,) = (ROOT / "docs" / "adr").glob(f"{LEAVE.removeprefix('ADR-')}-*.md")
    for where, words in (
        ("the record", path.read_text(encoding="utf-8")),
        ("the pointer", pointer),
    ):
        for word in ("bearer", "oauth", "proxy", "docker"):
            assert word not in words.lower(), f"{where} names {word!r}"


# The check of the range from v0.5.2 found two citations that the host's leave left behind
# (https://github.com/xippios/sdk-core/issues/697, https://github.com/xippios/sdk-core/issues/699).

TOOL_SET_HOLD = "ADR-0063, decision 5"
"""The tool set's record of the hold to loopback, which the README cites for a host's hold."""
HOST_HOLD = "ADR-0026, decision 5"
"""The host's record of its hold to loopback, which ADR-0072, decision 3, leaves to the host."""
BINDING = (
    "README.md",
    "CLAUDE.md",
    "docs/conventions.md",
    "docs/review-checklist.md",
    "docs/definition-of-done.md",
    "docs/handover.md",
)
"""The documents that bind, beside the package under `src/`."""
HOST_RULES = ("ADR-0043's decision 1", "ADR-0068's decision 4", "ADR-0039's decision 1")
"""The records that state a rule for the host's adoption or its versions, which conventions 1.33
no longer hold."""


def attribute_doc(path: Path, name: str) -> str:
    """The string after the annotated assignment of `name` at a module's top, on one line."""
    body = ast.parse(path.read_text(encoding="utf-8")).body
    for statement, following in itertools.pairwise(body):
        if (
            isinstance(statement, ast.AnnAssign)
            and isinstance(statement.target, ast.Name)
            and statement.target.id == name
            and isinstance(following, ast.Expr)
            and isinstance(following.value, ast.Constant)
        ):
            return flat(str(following.value.value))
    raise AssertionError(f"{path.name} documents no {name}")


def consequences(record: str) -> list[str]:
    """The bullets of a record's `## Consequences`, each on one line."""
    (path,) = (ROOT / "docs" / "adr").glob(f"{record.removeprefix('ADR-')}-*.md")
    text = path.read_text(encoding="utf-8").split("## Consequences", 1)[1].split("\n## ", 1)[0]
    return [flat(item) for item in re.split(r"^- ", text, flags=re.MULTILINE) if item.strip()]


def test_loopback_hosts_cites_the_tool_set_s_record_for_a_host_s_hold_as_the_readme_does() -> None:
    cli = ROOT / "src" / "xippios" / "core" / "mcp" / "cli.py"
    doc = attribute_doc(cli, "LOOPBACK_HOSTS")
    assert TOOL_SET_HOLD in doc, f"LOOPBACK_HOSTS: {doc!r} does not cite {TOOL_SET_HOLD!r}"
    readme = flat((ROOT / "README.md").read_text(encoding="utf-8"))
    twin = sentence(readme, "say whether to hold its server to loopback as `main` does")
    assert TOOL_SET_HOLD in twin, f"the README: {twin!r} does not cite {TOOL_SET_HOLD!r}"
    # No twin of the old citation is left in what binds; the records keep theirs, which ADR-0072's
    # consequences read with its decision 3.
    paths = [*sorted((ROOT / "src").rglob("*.py")), *(ROOT / name for name in BINDING)]
    for path in paths:
        text = flat(path.read_text(encoding="utf-8"))
        assert HOST_HOLD not in text, f"{path.relative_to(ROOT)} still cites {HOST_HOLD!r}"


def test_the_record_of_the_host_s_leave_names_three_records_of_the_host_s_adoption() -> None:
    named = [item for item in consequences(LEAVE) if HOST_RULES[0] in item]
    assert len(named) == 1, f"{LEAVE}'s consequences name {HOST_RULES[0]!r} in {len(named)} bullets"
    (item,) = named
    for name in (*HOST_RULES, "decision 2", "up to its 0.4", "stands as written"):
        assert name in item, f"{LEAVE}'s consequences: {item!r} do not name {name!r}"
    for record, what in zip(
        HOST_RULES,
        (
            "the core bound and the conventions' version",
            "adopts a core release by its own procedure",
            "keeps its minors",
        ),
        strict=True,
    ):
        stated = sentence(item, record)
        assert what in stated, f"{LEAVE} on {record}: {stated!r} does not say {what!r}"


# A package's own parts of one answer, a field on request and the text of an HTML part: ADR-0073
# states the four wordings of https://github.com/xippios/sdk-core/issues/727 and changes ADR-0061,
# decision 4, ADR-0060, decision 4, and the decoded view of ADR-0025 in part
# (https://github.com/xippios/sdk-core/issues/726).

PARTS = "ADR-0073"
PARTS_QUESTION = "https://github.com/xippios/sdk-core/issues/727"
PARTS_DATE = "2026-12-19"
REFUSAL_OF_START = "pages upstream or answers a part of one answer itself"
"""What a task that takes `start` does, which the refusal of its paged cap names: either."""
BROWSER_READING = (
    "its tags and the content of `script`, `style` and `title` dropped, its character references "
    "decoded, its white space collapsed and each block's end a line break"
)
"""What the text of an HTML part as a browser shows it drops, decodes and collapses: tags dropped
alone would keep the markup's indentation and give no line break where a block ends."""

PARTS_RULES = [
    pytest.param(
        3,
        "A MIME message's decoded view is a projection by role",
        (
            "decoding the MIME tree is parsing a value",
            "`text`, the first `text/plain` part, else the text of the first `text/html` part "
            "as a browser shows it",
            BROWSER_READING,
            "`text_from`, the media type of the part that `text` was read from",
            "the faithful tree stays on the wrapper",
            "ADR-0025",
            "ADR-0073, decision 4",
        ),
        id="s3-the-decoded-view",
    ),
    pytest.param(
        8,
        "A task may cut a long value of one answer for every caller",
        (
            "a Python caller among them",
            "by its own `start` and `limit` (§1) alone",
            "gives in its note the value's length and the `start` to resume with",
            "the cut changes no other value",
            "the parts read in turn give the whole value",
            "ADR-0073, decision 3",
        ),
        id="s8-a-task-s-own-cut",
    ),
    pytest.param(
        8,
        "A package's own `start` and `limit` (§1) are no paged cap",
        (
            "each part that they pick is one run of the task",
            "sends upstream what the first part sent",
            "the tool's description states what one part spends",
            "ADR-0073, decision 2",
        ),
        id="s8-a-part-is-one-run",
    ),
    pytest.param(
        8,
        "A tool set refuses a paged cap when it is built for a task that takes `start`",
        (
            REFUSAL_OF_START,
            "keeps its `resume with start=` note",
            "a parameter named `offset`, which the adapter's would shadow",
            "ADR-0063, decision 3",
            "ADR-0073, decision 2",
        ),
        id="s8-the-refusal-for-start",
    ),
]


@pytest.mark.parametrize(("number", "phrase", "names"), PARTS_RULES)
def test_each_rule_of_a_package_s_own_parts_is_one_sentence_that_cites_adr_0073(
    number: int, phrase: str, names: tuple[str, ...]
) -> None:
    rule = sentence(section(number), phrase)
    for name in names:
        assert name in rule, f"§{number}: {rule!r} does not name {name!r}"


def test_section_8_states_a_part_beside_the_paged_cap_and_the_cut_over_mcp() -> None:
    # Each part sits beside the rule that it is no case of: one run beside the paged cap of
    # ADR-0061, decision 9, and a task's own cut after the cut over MCP of ADR-0060, decision 4.
    text = section(8)
    paged = sentence(text, "A source pages a tool only where a second run of its task costs")
    run = sentence(text, "A package's own `start` and `limit` (§1) are no paged cap")
    refusal = sentence(text, "A tool set refuses a paged cap when it is built for a task")
    assert text.index(paged) < text.index(run) < text.index(refusal)
    cut = sentence(text, "the cut of an answer over MCP is the one choice made for the caller")
    own = sentence(text, "A task may cut a long value of one answer for every caller")
    assert text.index(cut) < text.index(own)
    assert "pages upstream itself" not in text, "§8 names one kind of a task that takes `start`"


def test_section_14_s_opening_points_to_the_fourth_sentence_s_exception() -> None:
    # §14 holds ADR-0060's six sentences word for word, so its opening says where the cut that
    # ADR-0073 sets beside the fourth sentence's cut over MCP stands.
    opening = section(14).split(" 1. ")[0]
    for name in (
        "§3 that of the third sentence with its one exception",
        "§8 that of the fourth with the cut of a long value by a task's own `start` and `limit`",
        "ADR-0073, decision 3",
    ):
        assert name in opening, f"§14: {opening!r} does not name {name!r}"


def pointer_to(by: str, record: str) -> str:
    """The paragraph at the end of `record` that points to the record `by`, on one line.

    Each later record that changes `record` in part adds its own, so another may follow it.
    """
    (path,) = (ROOT / "docs" / "adr").glob(f"{record.removeprefix('ADR-')}-*.md")
    paragraphs = [flat(p) for p in path.read_text(encoding="utf-8").split("\n\n") if p.strip()]
    (at,) = (n for n, paragraph in enumerate(paragraphs) if paragraph.startswith(f"{by} ("))
    assert all(p.startswith("ADR-") for p in paragraphs[at:]), f"{record}: {by} is not at its end"
    return paragraphs[at]


def test_the_record_of_a_package_s_own_parts_changes_three_records_in_part() -> None:
    records = {r["id"]: r for r in json.loads(INDEX.read_text(encoding="utf-8"))["records"]}
    assert records[PARTS]["decided_by"] == PARTS_QUESTION
    assert records[PARTS]["amended"] == []
    held = decisions(PARTS)
    assert sorted(held) == [1, 2, 3, 4], f"{PARTS} holds four decisions"
    names = {
        1: ("one of seven words", "`include_<field>`", "changes ADR-0061, decision 4", "part 1"),
        2: ("no paged cap", "one run of the task", "what one part spends", "part 2"),
        3: ("a Python caller among them", "changes ADR-0060, decision 4, in part", "part 3"),
        4: (
            "else the text of the first `text/html` part as a browser shows it",
            BROWSER_READING,
            "`text_from`",
            "part 4",
        ),
    }
    for number, expected in names.items():
        for name in expected:
            assert name in held[number], f"{PARTS}, decision {number}: no {name!r}"
    # Each changed record names the record in its status and points to it in a paragraph at its
    # end; ADR-0060 and ADR-0025 keep their two amendments, and ADR-0061 holds the one of #746.
    for record, decision, amended, what in (
        (WAYS, 4, 1, "one of seven words"),
        (BOUNDARY, 4, 2, "beside the cut of an answer over MCP"),
        ("ADR-0025", 5, 2, "the decoded view, the fifth head of the decision"),
    ):
        status = f"Decision {decision} changed in part by {PARTS} ({PARTS_DATE})"
        assert records[record]["other"][0] == status, record
        assert len(records[record]["amended"]) == amended, f"{record} keeps its amendments"
        pointer = pointer_to(PARTS, record)
        assert pointer.startswith(f"{PARTS} ({PARTS_QUESTION})"), f"{record}: {pointer[:60]!r}"
        assert what in pointer, f"{record}'s pointer does not say {what!r}"
        assert pointer.endswith("stand as written."), f"{record}: {pointer[-60:]!r}"


def test_the_tool_set_and_the_readme_word_the_refusal_for_start_as_section_8_does() -> None:
    # The refusal of a paged cap for a task that takes `start` stands, worded for a task that
    # pages upstream and for one that answers a part of one answer itself (ADR-0073, decision 2).
    from xippios.core.mcp import ToolSet
    from xippios.core.mcp.toolset import _paged_problem

    raises = flat((ToolSet.__doc__ or "").split("Raises:", 1)[1]).replace("``", "`")
    problem = flat(_paged_problem.__doc__ or "").replace("``", "`")
    readme = flat((ROOT / "README.md").read_text(encoding="utf-8"))
    refusal = sentence(readme, "A tool set refuses a paged cap when it is built, with")
    for name, text in (
        ("ToolSet's Raises", raises),
        ("_paged_problem's docstring", problem),
        ("the README", refusal),
    ):
        assert REFUSAL_OF_START in text, f"{name} does not say {REFUSAL_OF_START!r}"
        assert PARTS in text, f"{name} does not cite {PARTS}"
    paths = [*sorted((ROOT / "src").rglob("*.py")), ROOT / "README.md"]
    for path in paths:
        text = flat(path.read_text(encoding="utf-8")).replace("``", "`")
        assert "pages upstream itself" not in text, f"{path.relative_to(ROOT)} names one kind"


HANDOVER = ROOT / "docs" / "handover.md"


def test_the_handover_names_conventions_1_35_and_the_paragraphs_of_the_last_two_patches() -> None:
    text = flat(HANDOVER.read_text(encoding="utf-8"))
    applies = sentence(text, "the conventions that the source then applies read 1.30")
    fragment = sentence(text, "The adoption's `breaking` fragment names the core bound")
    for named in (applies, fragment):
        assert "1.34 once v0.5.5 stands, or 1.35 once v0.5.6 stands" in named, named
    start = text.index("Core 0.5.5, a patch,")
    after = text.index("Core 0.5.6, a patch,", start)
    for paragraph, names in (
        (
            text[start:after],
            (
                "raises the conventions to 1.34",
                "`start` and `limit` for a part of one answer",
                "`include_<field>`",
                "`text_from`",
                PARTS,
                "applies 1.34 and names it in its fragment",
            ),
        ),
        (
            text[after : text.index(" ### Every source", after)],
            ("raises the conventions to 1.35", "`~=0.5.0`", "`Adopting core 0.5.6`"),
        ),
    ):
        for name in names:
            assert name in paragraph, f"the handover: {paragraph[:20]!r} does not name {name!r}"


# The handover's section on core 0.5.6: conventions §15, items 8 and 9, hold an adoption against
# its rules and its entries, and §12 against its checks that became stricter (ADR-0058,
# decision 2). It stands inside the handover's one part (ADR-0068, decision 5).


def adopting_0_5_6() -> tuple[str, dict[int, str], str]:
    """The section's text before its numbered items, the items by number, and the text after."""
    text = HANDOVER.read_text(encoding="utf-8")
    assert len(re.findall(r"^## ", text, re.MULTILINE)) == 1, "the handover holds one part"
    (body,) = re.findall(r"^### Adopting core 0\.5\.6\n(.*?)(?=^##|\Z)", text, re.M | re.S)
    lead, *rest = re.split(r"^(?=\d+\. \*\*)", body, flags=re.MULTILINE)
    last, after = rest[-1].split("\n\n", 1)
    items = {int(item.split(".", 1)[0]): flat(item) for item in (*rest[:-1], last)}
    return flat(lead), items, flat(after)


ADOPTING_ITEMS = [
    pytest.param(
        1,
        (
            "`look_up(param, value, fetch)`",
            "`check`",
            "`names_codes`",
            "`hints=`",  # a value that is no code to look up
            "`meta.names`",
            "`Nothing was sent.`",
            "ADR-0074, decisions 1 to 4",
            "§4",
            "§5",
            "§7",  # a kept list that differs between tenants
            "§8",  # the request that the description counts
            "`changed`",
        ),
        id="the-look-up",
    ),
    pytest.param(
        2,
        (
            "`UnknownCode.from_live_list`",
            "`sent=`",
            "`closest=`",
            "ADR-0074, decision 2",
            "§5",
            "`changed`",
        ),
        id="the-refusal-of-a-live-list",
    ),
    pytest.param(
        3,
        (
            "`origin`",
            "keyword-only",
            "`packaged`",
            "`upstream`",
            "`meta.retrieved_at`",
            "§1",
            "§4",
            "ADR-0074, decision 5",
            "`added`",
        ),
        id="origin",
    ),
    pytest.param(
        4,
        (
            "`ParsedKeep(lifetime=..., maxsize=...)`",
            "`Answer`",
            "`retrieved_at`",
            "`None`",  # a path that the cache keeps for the life of the process
            "`live`",
            "ADR-0075",
            "§6",
            "§10",
            "`changed`",
        ),
        id="the-keep",
    ),
    pytest.param(
        5,
        (
            "`NotFoundError`",
            "the empty list",
            "`UnknownCode`",  # a code that a look-up refuses is no missing record
            "`check`",  # a packaged table that none declares is a packaged list
            "§4",
            "§5",
            MISSING,
            PERIOD_ROW,
            "none",
        ),
        id="a-list-under-a-missing-record",
    ),
    pytest.param(
        6,
        ("`classify`", "`kind 3`", "`kind 4`", "`kind 5`", "§10", BUILT, "none"),
        id="two-marks-of-a-built-answer",
    ),
    pytest.param(
        7,
        (
            "`live.yml`",
            "sdk-template 0.5.1",
            "`live`",
            "`restart`",
            "`actions: write`",
            "secrets differ",
            "`README.md`",  # the one text of a source that the template's update never writes
            "§10",
            LIVE_JOBS,
            "none",
        ),
        id="the-jobs-of-the-live-workflow",
    ),
    pytest.param(
        8,
        (
            "`live.yml`",
            LIVE_RUN_LINE,
            "`/release-prep`",
            "sdk-template 0.5.1",
            "Hand-apply notes",  # what that release asks by hand, which the item only points to
            "§12",
            LIVE_RUN,
            "none",
        ),
        id="the-live-run-of-a-release",
    ),
    pytest.param(
        9,
        (
            "`live`",
            "no task",
            "no client",
            "without a credential",
            "sdk-template 0.5.1",
            "Hand-apply notes",  # what that release asks by hand, which the item only points to
            "depends on no other source",
            "§2",
            ADDRESS_ASKED,
            "none",
        ),
        id="the-live-workflow-s-question-to-a-dependency-s-host",
    ),
]


@pytest.mark.parametrize(("number", "names"), ADOPTING_ITEMS)
def test_each_change_of_core_0_5_6_says_what_a_source_does_leaves_and_enters(
    number: int, names: tuple[str, ...]
) -> None:
    items = adopting_0_5_6()[1]
    assert sorted(items) == [1, 2, 3, 4, 5, 6, 7, 8, 9]
    for name in names:
        assert name in items[number], f"the handover's item {number} does not name {name!r}"
    assert "leaves" in items[number], f"item {number} does not say who leaves it"
    entry = items[number].rsplit("Entry: ", 1)[1]
    assert names[-1] in entry, f"item {number}'s entry is not {names[-1]!r}: {entry!r}"


@pytest.mark.parametrize(
    ("items", "sections", "cited"),
    [
        pytest.param((1, 2, 3), (1, 4, 5), r"ADR-0074, (decision \d)", id="the-look-up"),
        pytest.param((4,), (6, 10), r"ADR-0075, (decision \d)", id="the-keep"),
        pytest.param((5,), (5,), rf"{MISSING}, (point [a-z])", id="a-list-under-a-missing-record"),
        pytest.param((6,), (10,), rf"{BUILT}, (point [a-z])", id="two-marks-of-a-built-answer"),
        pytest.param((8,), (12,), rf"{LIVE_RUN}, (decision \d)", id="the-live-run-of-a-release"),
    ],
)
def test_the_items_on_core_0_5_6_cite_each_part_of_a_record_that_the_conventions_state(
    items: tuple[int, ...], sections: tuple[int, ...], cited: str
) -> None:
    # §15's item 8 holds a source to the changed rules that the section lists, so an item that
    # leaves one out frees the source from it.
    stated = {part for number in sections for part in re.findall(cited, section(number))}
    held = adopting_0_5_6()[1]
    said = {
        part
        for number in items
        for part in re.findall(r"\(((?:decision|point) \w)\)", held[number])
    }
    assert stated, f"§§{sections}: no sentence cites {cited!r}"
    assert said == stated, f"the handover's items {items}: {sorted(stated ^ said)}"


def test_a_list_task_s_filter_by_another_list_checks_by_the_origin_it_answers_from() -> None:
    # ADR-0074's decision 5 has `packaged` send no request and need no key, and its decision 3
    # keeps the synchronous `check`, so the filter's look-up belongs to `upstream` alone.
    rule = sentence(adopting_0_5_6()[1][3], "a code of another packaged list")
    packaged, upstream = rule.split('`origin="packaged"`')
    assert "synchronous `check`" in packaged, rule
    assert "no request" in upstream, rule
    assert "`look_up`" in upstream.split('`origin="upstream"`')[0], rule


def test_the_section_on_core_0_5_6_names_its_bound_its_rules_and_no_stricter_check() -> None:
    lead, _, after = adopting_0_5_6()
    for name in (
        "`xippios-core~=0.5.6`",
        "ADR-0039, decision 1",
        "§15's route (1)",
        "conventions 1.35",
        "§1, §2, §4, §5, §6, §10 and §12",
    ):
        assert name in lead, f"the section's lead does not name {name!r}"
    for name in (
        "`xippios.core.testing`",
        "ADR-0058, decision 2",
        "`ParsedKeep`",
        "`look_up`",
        "`live`",
    ):
        assert name in after, f"what the lock's move fails: no {name!r}"


# A parsed value kept beside the response cache: ADR-0075 states what
# https://github.com/xippios/sdk-core/issues/744 decided and changes ADR-0035, decision 6, in part.

KEEP = "ADR-0075"
KEEP_QUESTION = "https://github.com/xippios/sdk-core/issues/744"

KEEP_RULES = [
    pytest.param(6, 1, ("`ParsedKeep`", "`Answer`"), id="s6-the-keep"),
    pytest.param(6, 2, ("key", "release"), id="s6-the-key"),
    pytest.param(6, 3, ("`lifetime`", "`retrieved_at`", "`maxsize`"), id="s6-the-two-bounds"),
    pytest.param(6, 4, ("itself", "`retrieved_at`", "copies it"), id="s6-a-hit"),
    pytest.param(
        10, 5, ("`MemoryCache`", "`ParsedKeep`", "`live`", "ADR-0035, decision 6"), id="s10-cleared"
    ),
]


@pytest.mark.parametrize(("number", "decision", "names"), KEEP_RULES)
def test_each_rule_of_the_keep_is_one_sentence_that_cites_its_decision(
    number: int, decision: int, names: tuple[str, ...]
) -> None:
    rule = sentence(section(number), f"{KEEP}, decision {decision})")
    for name in names:
        assert name in rule, f"§{number}: {rule!r} does not name {name!r}"


def test_section_6_holds_a_keep_s_least_lifetime_in_the_words_of_its_record() -> None:
    # A keep shorter-lived than the cache's entry parses on every later call (the review of
    # https://github.com/xippios/sdk-core/pull/761).
    cited = f" ({KEEP}, decision 3)"
    bounds, *least = [s for s in re.split(r"(?<=\.) ", section(6)) if cited in s]
    assert "`maxsize`" in bounds
    named = [("`lifetime`", "`MemoryCache`"), ("`lifetime`", "`MemoryCache`", "`None`")]
    for rule, names in zip(least, named, strict=True):
        for name in names:
            assert name in rule, f"§6: {rule!r} does not name {name!r}"
        assert rule.replace(cited, "") in decisions(KEEP)[3]


def test_the_record_of_the_keep_changes_one_decision_in_part_and_leaves_the_cache_s() -> None:
    records = {r["id"]: r for r in json.loads(INDEX.read_text(encoding="utf-8"))["records"]}
    assert records[KEEP]["decided_by"] == KEEP_QUESTION
    held = decisions(KEEP)
    names = {
        1: ("`ParsedKeep`", "`get_answer`, `download`", "ADR-0037, decision 5"),
        2: ("hashable",),
        3: ("`lifetime`", "`maxsize`", "no default", "`retrieved_at`"),
        4: ("copies it first", "frozen"),
        5: ("`MemoryCache`", "`live`", "changes ADR-0035, decision 6"),
    }
    assert sorted(held) == sorted(names)
    for number, expected in names.items():
        for name in expected:
            assert name in held[number], f"{KEEP}, decision {number}: no {name!r}"
    assert records["ADR-0035"]["other"] == [
        f"Decision 6 changed in part by {KEEP} ({records[KEEP]['date']})"
    ]
    assert not any(KEEP in status for status in records["ADR-0037"]["other"])
    pointer = pointer_to(KEEP, "ADR-0035")
    assert pointer.startswith(f"{KEEP} ({KEEP_QUESTION}), decision 5, changes decision 6 in part")
    assert pointer.endswith("stand as written.")


# The way past the packaged list, a look-up on a miss, and the `origin` of a list task: ADR-0074
# states what https://github.com/xippios/sdk-core/issues/743 and
# https://github.com/xippios/sdk-core/issues/745 decided and changes seven decisions of five
# records in part (https://github.com/xippios/sdk-core/issues/686).

LOOK_UP = "ADR-0074"
LOOK_UP_QUESTION = "https://github.com/xippios/sdk-core/issues/743"
ORIGIN_QUESTION = "https://github.com/xippios/sdk-core/issues/745"
LOOK_UP_DATE = "2026-12-28"


def citing(number: int, decision: int) -> list[str]:
    """The sentences of section `number` that cite this decision of ADR-0074."""
    cited = re.compile(rf"{LOOK_UP}, decision {decision}(?!\d)")
    return [s for s in re.split(r"(?<=\.) ", section(number)) if cited.search(s)]


LOOK_UP_RULES = [
    pytest.param(1, 5, ("`search`", "`origin`", "§4", "ADR-0073, decision 1"), id="s1-the-word"),
    pytest.param(
        4, 5, ("`origin`", "`packaged`", "`upstream`", "`meta.retrieved_at`"), id="s4-origin"
    ),
    pytest.param(4, 5, ("`origin`", "one way", "no such task has to"), id="s4-no-duty"),
    pytest.param(
        4, 4, ("`names_codes`", "§5) of the call", "ADR-0067, decisions 3 and 4"), id="s4-a-request"
    ),
    pytest.param(
        4,
        4,
        ("NamedBy(REGIONS)", "§5) of the call", "ADR-0067, decisions 6 and 7"),
        id="s4-a-record",
    ),
    pytest.param(4, 4, ("`meta.names`", "upstream's list", "withheld"), id="s4-the-kept-name"),
    pytest.param(4, 4, ("`meta.names`", "an earlier call"), id="s4-a-list-kept-before"),
    pytest.param(5, 1, ("upstream's list", "a day", "no argument"), id="s5-the-look-up"),
    pytest.param(5, 1, ("no request", "one request", "§8"), id="s5-its-cost"),
    pytest.param(5, 1, ("`check`", "hint table", "other type", "empty list"), id="s5-no-code"),
    pytest.param(5, 2, ("`UnknownCode`", "the day it was read", "sent"), id="s5-its-refusal"),
    pytest.param(5, 2, ("`Nothing was sent.`", "before any other request"), id="s5-its-place"),
    pytest.param(5, 3, ("`UnknownCode`", "ADR-0041, decision 8"), id="s5-no-list-to-read"),
    pytest.param(
        5, 3, ("`look_up(param, value, fetch)`", "`check`", "awaited"), id="s5-beside-check"
    ),
]


@pytest.mark.parametrize(("number", "decision", "names"), LOOK_UP_RULES)
def test_each_rule_of_the_look_up_and_of_origin_is_one_sentence_that_cites_its_decision(
    number: int, decision: int, names: tuple[str, ...]
) -> None:
    rules = citing(number, decision)
    assert any(all(name in rule for name in names) for rule in rules), (
        f"§{number}: no sentence that cites {LOOK_UP}, decision {decision}, names {names}: {rules}"
    )


def test_section_5_names_unknown_code_as_the_refusal_of_either_list() -> None:
    # The tree and the sentences on `Nothing was sent.` cover the code that the packaged list
    # lacks and the one that upstream's own list lacks too (ADR-0074, decision 2).
    text = section(5)
    tree = text[text.index("── UnknownCode ") : text.index("── QueryTooLarge ")]
    for name in ("packaged list", "upstream's", "ADR-0041", LOOK_UP):
        assert name in tree, f"§5's tree: {tree!r} does not name {name!r}"
    refusals = sentence(text, "Core's own refusals before a request say `Nothing was sent.`")
    assert "`UnknownCode` for a packaged list" in refusals, refusals
    assert any("`UnknownCode` for upstream's list" in rule for rule in citing(5, 2))


def test_section_5_and_the_handover_word_the_refusal_of_no_code_after_an_awaited_task() -> None:
    # `check` answers as before there, so both texts say where the look-up's words differ
    # (https://github.com/xippios/sdk-core/issues/775). The words are those of core's own call.
    call = reference._Call()
    call.tasks = 2  # the task that opened the call and one that it awaited
    said = f"`{call.sent()}`"
    for text, cited in ((section(5), f"{LOOK_UP}, "), (adopting_0_5_6()[1][1], "")):
        rule = sentence(text, said)
        for name in (
            "`check`",
            "empty list",
            "other type",
            f"({cited}decision 1)",
            "`names_codes`",
            "`Nothing was sent.`",
            f"({cited}decision 2)",
        ):
            assert name in rule, f"{rule!r} does not name {name!r}"


def test_the_record_of_the_look_up_changes_five_records_in_part() -> None:
    records = {r["id"]: r for r in json.loads(INDEX.read_text(encoding="utf-8"))["records"]}
    assert records[LOOK_UP]["decided_by"] == f"{LOOK_UP_QUESTION}, {ORIGIN_QUESTION}"
    held = decisions(LOOK_UP)
    assert sorted(held) == [1, 2, 3, 4, 5], f"{LOOK_UP} holds five decisions"
    names = {
        1: ("a day", "`retrieved_at`", "changes ADR-0041, decision 8", LOOK_UP_QUESTION),
        2: ("`UnknownCode`", "`Nothing was sent.`", LOOK_UP_QUESTION),
        3: ("`check`", "changes ADR-0045, decision 2", LOOK_UP_QUESTION),
        4: (
            "`names_codes`",
            "`meta.names`",
            "a list kept from an earlier call",
            "changes ADR-0067, decisions 2, 4 and 7",
        ),
        5: (
            "`origin`",
            "no such task has to",
            "`packaged`, the default",
            "`upstream`",
            "`meta.retrieved_at`",
            "ADR-0073, decision 1",
            "ADR-0061, decision 4",
            ORIGIN_QUESTION,
        ),
    }
    for number, expected in names.items():
        for name in expected:
            assert name in held[number], f"{LOOK_UP}, decision {number}: no {name!r}"
    # What a source pages stays: a list read by `origin="upstream"` is the case of the response
    # cache that §8 names, and the record adds no other (ADR-0061, decision 9).
    (paged,) = (c for c in consequences(LOOK_UP) if "ADR-0061, decision 9" in c)
    for name in ("conventions §8", "the client's cache", "stays unpaged"):
        assert name in paged, f"{LOOK_UP}'s consequence on paging: no {name!r}"
    # Each changed record names the record in its status, once per decision, and points to it in
    # a paragraph at its end, by the question that decided the change.
    for record, changed, question, what in (
        ("ADR-0041", (8,), LOOK_UP_QUESTION, "decisions 1 and 2, changes decision 8 in part"),
        ("ADR-0045", (2,), LOOK_UP_QUESTION, "decision 3, changes decision 2 in part"),
        (WAYS, (4,), ORIGIN_QUESTION, "decision 5, changes decision 4 in part"),
        ("ADR-0067", (2, 4, 7), LOOK_UP_QUESTION, "a look-up of the call admitted"),
        (PARTS, (1,), ORIGIN_QUESTION, "decision 5, changes decision 1 in part"),
    ):
        status = [f"Decision {n} changed in part by {LOOK_UP} ({LOOK_UP_DATE})" for n in changed]
        assert [s for s in records[record]["other"] if LOOK_UP in s] == status, record
        pointer = pointer_to(LOOK_UP, record)
        assert pointer.startswith(f"{LOOK_UP} ({question}), "), f"{record}: {pointer[:60]!r}"
        assert what in pointer, f"{record}'s pointer does not say {what!r}"
        assert pointer.endswith("stand as written."), f"{record}: {pointer[-60:]!r}"
