"""P9.2 — the like-for-like auditor: for each gap, is each side the SAME QUANTITY, MEMBER, SCOPE and LOCATION?

Plan §4 row P9.2, gate P9.0 (ADR-113, now built). Acceptance: *re-derives ADR-092 and ADR-094 from the record
without being told the answer.*

Why this role and not another. Evidence row 3 of the plan is that most apparent gaps on this project turned out
to be SCOPE rather than accuracy: the report's critical girder sitting on a different bridge of the same set
(ADR-092), a per-pile envelope set against what behaves like a shared pier-line reaction (ADR-094), a pile axial
force read at the toe against a benchmark stated at the head (ADR-100). In each case the platform's number and
the benchmark were both right and the COMPARISON was wrong. An auditor that catches that before a gap is called
real is the cheapest thing left to build.

What it does, and the one rule that makes it an auditor rather than an opinion: **it states no engineering number
of its own.** It reads the record — the comparison rows, their own Source and note columns, and the report
preamble — and reports, per row, whether the two sides are the same thing. Every flag it raises carries the
VERBATIM text from the record that produced it, so a reader can check the derivation rather than trust it. Where
the record does not say what a benchmark is stated at, the auditor says so and raises it as a question: an
unstated scope is not an agreeing scope.

Five mismatch classes, each from a real one on this project:

  * `member`      — the benchmark names a member and the platform row is a different member      (ADR-092)
  * `population`  — the two sides are drawn from different sets of bridges, spans or elements     (ADR-092)
  * `aggregation` — one side is a per-item envelope and the other a group or shared design value  (ADR-094)
  * `location`    — the two sides are stated at different locations along the member              (ADR-100)
  * `load_model`  — the two sides carry different live-load models or load factors                (A20)

What it may NOT do: accept a value, write a description, clear a Query Register entry, change a comparison row,
or decide whether a gap is acceptable. Its output is "these two sides are / are not the same thing, and here is
the record that says so".
"""
from __future__ import annotations

import datetime as _dt
import os
import re
from dataclasses import dataclass, field
from typing import Optional

__all__ = ["Row", "Flag", "audit_row", "audit_report", "parse_report", "report_markdown", "CLASSES"]

CLASSES = ("member", "population", "aggregation", "location", "load_model")

# A member id as the reports write them: G01-01, 42-S1-05, 41A-S3-04, A01-11, P2-04, B-03.
RE_MEMBER = re.compile(r"\b([A-Z]{1,3}\d{1,3}[A-Z]?(?:-[A-Z]?\d{1,3})+|\d{2}[A-Z]?-S\d-\d{2})\b")
RE_LS = re.compile(r"\b(SLS|ULS)\b")

# Scope language, taken from the reports' own wording. Each phrase is evidence, and the auditor quotes it.
GROUP_WORDS = ("design max for the abutment", "covers the whole abutment", "per abutment", "for this range",
               "design max", "whole abutment", "group maximum", "shared", "pier-line", "for the abutment")
ENVELOPE_WORDS = ("upper bound", "sum of the two spans", "span 1 + span 2", "each envelope maximised separately",
                  "maximised separately", "per pile", "worst pile", "envelope")
POPULATION_WORDS = ("over the three bridges", "critical element over the three bridges", "3 bridges",
                    "three bridges", "critical girder, 3 bridges", "all bearings, 3 bridges", "of the set",
                    "another bridge of the same set")
LOCATION_WORDS = ("pile head", "at the toe", "whole-pile", "critical section", "largest |v| along",
                  "along the girder", "at midspan", "at mid-span", "topmost element")
LOAD_WORDS = ("hlp400 alone", "live-load model", "load factor", "factored", "dla", "m1600", "s1600",
              "live load", "sdl")


@dataclass(frozen=True)
class Row:
    """One comparison row, exactly as the record holds it. Nothing here is computed."""
    item: str
    reference: str
    source: str
    platform: str
    where: str
    difference: str
    note: str = ""
    report: str = ""
    line: int = 0
    preamble: str = ""


@dataclass
class Flag:
    """One scope mismatch, with the verbatim record text that produced it."""
    kind: str
    says: str
    evidence: str
    side: str = "both"
    resolved_by: Optional[str] = None     # the decision the row's own note cites as resolving this mismatch

    def __post_init__(self):
        if self.kind not in CLASSES:
            raise ValueError(f"{self.kind!r} is not one of the auditor's classes {CLASSES}")
        if not self.evidence:
            raise ValueError("a flag without the record text that produced it is an opinion, not a finding")

    @property
    def open(self) -> bool:
        return self.resolved_by is None


def _low(*parts):
    return " ".join(p or "" for p in parts).lower()


def _members(text):
    return [m for m in RE_MEMBER.findall(text or "")]


def _quote(text, phrase, width=90):
    """The phrase in its own context, from the record, so the reader checks rather than trusts."""
    t = " ".join((text or "").split())
    i = t.lower().find(phrase.lower())
    if i < 0:
        return ""
    a, b = max(0, i - width // 3), min(len(t), i + len(phrase) + 2 * width // 3)
    return ("…" if a else "") + t[a:b] + ("…" if b < len(t) else "")


def _first(text, words):
    t = _low(text)
    for w in words:
        if w in t:
            return w
    return None


# The subject a row is about, from its own Item text: the word a preamble clause must name for its scope
# statement to apply to this row.
SUBJECTS = ("girder", "bearing", "pile", "sill", "headstock", "deck", "barrier", "abutment", "pier")


def _subjects(item):
    t = _low(item)
    return [w for w in SUBJECTS if w in t]


# A preamble clause can carry its own EXCEPTION — SB02's reads "...the critical element over the three bridges
# unless marked per abutment", and its pile rows ARE marked per abutment. Flagging those is crying wolf, which is
# the one failure that makes an auditor worth ignoring. So an exception the row satisfies cancels the flag.
RE_EXCEPT = re.compile(r"\b(?:unless|except|other than|apart from)\b(.*)$", re.I)
_STOP = {"the", "a", "an", "is", "are", "as", "of", "for", "and", "or", "in", "on", "to", "marked", "where",
         "which", "that", "it", "its", "be", "been", "has", "have", "with", "by", "at", "per", "only", "value",
         "values"}


def _exception_applies(clause, item) -> Optional[str]:
    """The exception text, where the clause carries one and this row satisfies it. Otherwise None.

    Conservative on purpose: the exception counts only where a content word of it appears in the row's own item,
    so a general 'unless stated otherwise' cancels nothing.
    """
    m = RE_EXCEPT.search(clause or "")
    if not m:
        return None
    tail = m.group(1)
    words = [w for w in re.findall(r"[a-z]+", tail.lower()) if w not in _STOP and len(w) > 2]
    it = (item or "").lower()
    if any(w in it for w in words):
        return tail.strip()
    return None


# A note that only defers to the row above ("as above", "ditto") states the SAME scope as that row and
# nothing of its own. Pure deferral only: a note that defers AND adds its own text is read as written.
RE_DEFERS = re.compile(r"^\s*(?:as\s+above|as\s+per\s+above|ditto|same\s+as\s+above|\u2033|\")\s*[.;]?\s*$", re.I)


def _defers(note) -> bool:
    return bool(RE_DEFERS.match(note or ""))


def _preamble_population(row) -> tuple:
    """A population statement in the report preamble, but ONLY from a clause that names this row's own subject
    and whose own exception this row does not satisfy.

    The preamble is one sentence covering the whole report, so taken whole it would flag every row alike. Split
    into clauses, it says different things about different subjects — and a clause that does not name this row's
    subject says nothing about this row.
    """
    subs = _subjects(row.item)
    if not subs:
        return None, ""
    for clause in re.split(r"[;.]", row.preamble or ""):
        w = _first(clause, POPULATION_WORDS)
        if not w:
            continue
        # A clause that names a subject speaks about THAT subject (scoped, as before). A clause that names
        # NO subject at all was written about the whole report, so it speaks about every row - T30 / ADR-122:
        # SB02's record as written (337523d) said "report values are the critical element over the three
        # bridges unless marked per abutment", named no subject, and therefore reached no row, so ADR-092's
        # own defect passed the auditor clean. Requiring a subject let a blanket statement apply to nothing.
        # The subjects a clause NAMES are the ones in its statement, not the ones in its exception: SB02's
        # clause names none and excepts "per abutment", and reading the exception's own word as the clause's
        # subject was what made the blanket statement apply to nothing at all.
        stated = RE_EXCEPT.sub("", clause).lower()
        named = [sub for sub in SUBJECTS if sub in stated]
        if named and not any(sub in clause.lower() for sub in subs):
            continue
        if _exception_applies(clause, row.item):
            continue
        return w, clause.strip()
    return None, ""


# A row whose note already states what was done about its scope mismatch is a DIFFERENT thing from one that does
# not, and the difference is the whole value of the audit: 39 flagged rows nobody can act on is not a worklist.
#
# The bar is deliberately two-part, because "resolved" must not become a rubber stamp. The note must BOTH use a
# word of resolution AND cite a decision by number. A note that merely explains a difference, or that says a
# designer has been asked, is NOT resolved — being asked is not being answered.
RESOLUTION_WORDS = ("not a gap", "resolved", "withdrawn", "ruled out", "closed as", "no longer flagged",
                    "re-issued", "settled", "superseded")
RE_DECISION = re.compile(r"\bADR-\d{3}\b")


def _resolution(row) -> Optional[str]:
    """The decision the row's own note cites as resolving its scope, or None. Reading only — no judgement."""
    note = row.note or ""
    w = _first(note, RESOLUTION_WORDS)
    if not w:
        return None
    adrs = RE_DECISION.findall(note)
    if not adrs:
        return None
    return f"{w} — {', '.join(sorted(set(adrs)))}"


def audit_row(row: Row) -> list:
    """Every scope mismatch this row's own record shows. No engineering number is read or stated."""
    flags = []

    # --- member: the benchmark names a member and the platform row is a different one (ADR-092's class) --------
    ref_members = _members(row.source) + _members(row.reference)
    plat_members = _members(row.where) + _members(row.platform)
    if ref_members and plat_members and not (set(ref_members) & set(plat_members)):
        flags.append(Flag(
            kind="member",
            says=(f"the benchmark is stated for {', '.join(sorted(set(ref_members)))} and the platform row is "
                  f"{', '.join(sorted(set(plat_members)))} — a different member, so the two sides are not the "
                  f"same quantity on the same element"),
            evidence=f"Source: {row.source.strip()!r} | Where: {row.where.strip()!r}"))

    # --- population: the two sides are drawn from different sets (ADR-092's class, the set-wide version) -------
    # A preamble statement is scoped: SB01's reads "Report girder / bearing values are the critical element over
    # the three bridges; pile values are SB01's", and applying it to the pile rows as well would flag every row
    # of the report and say nothing. So a preamble clause counts only where it names this row's own subject.
    pw = _first(row.note, POPULATION_WORDS) or _first(row.source, POPULATION_WORDS)
    src = row.note if _first(row.note, POPULATION_WORDS) else row.source
    if not pw:
        pw, src = _preamble_population(row)
    if pw:
        flags.append(Flag(
            kind="population",
            says=("the record states this benchmark is the critical value over a SET of bridges while the "
                  "platform side is one run. The report's critical element may sit on a bridge this run does not "
                  "contain, so a difference here can be scope and not accuracy"),
            evidence=f"{_quote(src, pw)!r}"))

    # --- aggregation: a group or shared design value against a per-item envelope (ADR-094's class) -------------
    gw = _first(row.source, GROUP_WORDS) or _first(row.note, GROUP_WORDS) or _first(row.item, GROUP_WORDS)
    ew = _first(row.note, ENVELOPE_WORDS) or _first(row.where, ENVELOPE_WORDS) or _first(row.item, ENVELOPE_WORDS)
    if gw and ew:
        gsrc = row.source if _first(row.source, GROUP_WORDS) else (
            row.note if _first(row.note, GROUP_WORDS) else row.item)
        esrc = row.note if _first(row.note, ENVELOPE_WORDS) else (
            row.where if _first(row.where, ENVELOPE_WORDS) else row.item)
        flags.append(Flag(
            kind="aggregation",
            says=("one side is a GROUP or shared design value and the other is a per-item envelope. An envelope "
                  "taken item by item is an upper bound by construction — no single load position produces every "
                  "item's worst case at once — so comparing it against a value stated for the group overstates "
                  "the platform side by construction, whatever the model does"),
            evidence=f"group side: {_quote(gsrc, gw)!r} | envelope side: {_quote(esrc, ew)!r}"))
    elif gw and not ew:
        flags.append(Flag(
            kind="aggregation", side="benchmark",
            says=("the benchmark is stated for a group, and the record does not say whether the platform side is "
                  "a per-item envelope or the same group value. An unstated aggregation is not an agreeing one"),
            evidence=f"{_quote(row.source if _first(row.source, GROUP_WORDS) else row.note, gw)!r}"))
    elif ew and not gw:
        # The mirror case, and the one ADR-094 actually turned on: the PLATFORM side declares itself an envelope
        # or an upper bound, and the record nowhere states what the benchmark is an aggregation of. An upper
        # bound against an unknown aggregation cannot be read as a gap in either direction until the benchmark's
        # own basis is stated, and only the designer can state it.
        esrc = row.note if _first(row.note, ENVELOPE_WORDS) else (
            row.where if _first(row.where, ENVELOPE_WORDS) else row.item)
        flags.append(Flag(
            kind="aggregation", side="benchmark",
            says=("the platform side declares itself an envelope or an upper bound, and the record does not state "
                  "what the benchmark is an aggregation of — one value per item, or one shared across the group. "
                  "A per-item envelope is an upper bound by construction, so against a shared value it overstates "
                  "the platform side and against a per-item value it does not. Which it is decides whether there "
                  "is a gap here at all, and the record does not say"),
            evidence=f"envelope side: {_quote(esrc, ew)!r} | benchmark: {row.source.strip()!r} — no aggregation stated"))

    # --- location: the two sides stated at different places along the member (ADR-100's class) ----------------
    locs = [w for w in LOCATION_WORDS if w in _low(row.note, row.where, row.source, row.item)]
    if len(locs) >= 2:
        flags.append(Flag(
            kind="location",
            says=("the record names more than one location for this quantity. Two readings at different places "
                  "along a member differ by what lies between them — on a pile, the shaft's own weight — so the "
                  "comparison only means something once both sides name the same location"),
            evidence=" | ".join(f"{_quote(row.note or row.where or row.source, w)!r}" for w in locs[:3])))

    # --- load model: different live-load models or factors on the two sides (A20's class) ---------------------
    if "alone" in _low(row.note, row.source) and _first(row.note + row.source, ("hlp", "m1600", "s1600")):
        flags.append(Flag(
            kind="load_model",
            says=("the record states the two sides carry different live-load models. A single vehicle against an "
                  "envelope of several is not a like-for-like demand, whatever either number is"),
            evidence=f"{_quote(row.note + ' ' + row.source, 'alone')!r}"))

    # Classify, never suppress. A resolved flag stays in the audit with the decision that resolved it attached,
    # so a reader can check the resolution rather than take the auditor's word that there is one.
    res = _resolution(row)
    if res:
        for f in flags:
            f.resolved_by = res
    return flags


def parse_report(path: str) -> list:
    """Every comparison row of one report, plus its preamble. Reading only — nothing is computed or checked."""
    rows, pre, in_table = [], [], False
    text = open(path).read().splitlines()
    for n, line in enumerate(text, 1):
        if line.startswith("|") and "---" in line:
            in_table = True
            continue
        if not line.startswith("|"):
            if not in_table and line.strip() and not line.startswith("#"):
                pre.append(line.strip())
            continue
        cells = [c.strip() for c in line.split("|")[1:-1]]
        if len(cells) < 6 or cells[0].lower() == "item":
            continue
        note = cells[6] if len(cells) > 6 else ""
        if _defers(note) and rows:
            # T30 / ADR-122: a note that only says "as above" carries the PRECEDING row's scope, and the
            # auditor reads rows one at a time. On the SB41 EB record as written (662861d) the three pier
            # pile SLS rows were flagged and their ULS twins - the same defect, same table, same drawing
            # value - were silent, because their note abbreviated to two words. Resolving the deferral is
            # reading the record as a person reads it; it invents nothing.
            note = f"{note} [resolved from the row above: {rows[-1].note}]" if rows[-1].note else note
        rows.append(Row(item=cells[0], reference=cells[1], source=cells[2], platform=cells[3],
                        where=cells[4], difference=cells[5], note=note,
                        report=path, line=n, preamble=" ".join(pre)))
    return rows


def audit_report(path: str) -> list:
    """(row, flags) for every comparison row of one report."""
    return [(r, audit_row(r)) for r in parse_report(path)]


def report_markdown(audited: list, project: str, when: Optional[str] = None) -> str:
    when = when or _dt.date.today().isoformat()
    flagged = [(r, f) for r, f in audited if f]
    counts = {}
    for _, fl in audited:
        for f in fl:
            counts[f.kind] = counts.get(f.kind, 0) + 1
    openf = [(r, [f for f in fl if f.open]) for r, fl in audited if any(f.open for f in fl)]
    donef = [(r, [f for f in fl if not f.open]) for r, fl in audited if any(not f.open for f in fl)]
    L = [f"# Like-for-like audit — {project} ({when})", "",
         f"**{len(openf)} of {len(audited)} comparison rows carry an OPEN scope mismatch**"
         + (f", and {len(donef)} carry one the record itself resolves." if donef else ".")
         + (f"  ({', '.join(f'{k} {v}' for k, v in sorted(counts.items()))})" if counts else ""), "",
         "**The open ones are the worklist.** A row whose own note states what was done about its mismatch, and "
         "cites the decision that did it, is listed separately below — classified, not dropped, so the "
         "resolution can be checked rather than taken on trust. Being asked is not being answered: a row that "
         "says a question has been raised with the designer stays open.", "",
         "Produced by the Auditor (P9.2) through the P9.0 harness (ADR-113). It asks one question of each row: "
         "are the two sides the same quantity, on the same member, at the same location, over the same scope? "
         "**It states no engineering number of its own** — every flag carries the verbatim text from the record "
         "that produced it, so the derivation can be checked rather than trusted.", "",
         "A flag is **not** a statement that the platform is right or that the gap is not real. It says the "
         "comparison does not yet mean what it appears to mean. Nothing is adopted, no value accepted, no "
         "comparison row changed.", ""]
    for r, fl in (openf + donef):
        L += [f"## {r.item}" + ("" if fl[0].open else "  — resolved in the record"), "",
              f"- recorded, benchmark: **{r.reference}** ({r.source})",
              f"- recorded, platform: **{r.platform}** at {r.where}, difference {r.difference}",
              f"- row: `{os.path.basename(r.report)}` line {r.line}", ""]
        for f in fl:
            L += [f"**{f.kind.upper()}** — {f.says}", "", f"> record: {f.evidence}", ""]
            if f.resolved_by:
                L += [f"**Resolved in the record:** the row's own note states *{f.resolved_by}*. The mismatch is "
                      f"real; what is recorded is what was done about it.", ""]
    clean = [r for r, f in audited if not f]
    if clean:
        L += ["## Rows this audit raises nothing about", "",
              "The two sides name the same member, scope and location as far as the record states them. That is "
              "not a finding that the numbers agree — only that a difference between them would be about the "
              "engineering rather than about the comparison.", ""]
        for r in clean:
            L.append(f"- {r.item} — benchmark {r.reference} ({r.source}), platform {r.platform} at {r.where}")
        L.append("")
    return "\n".join(L) + "\n"
