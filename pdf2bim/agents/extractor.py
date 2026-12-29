"""P9.3 — the Extractor: score a proposed extraction against a bridge already extracted by hand.

Plan §4 row P9.3, gate P9.0 (ADR-113, built). Acceptance, verbatim from the plan:

    Recall of Direct values, ZERO invented values, every silence raised as a query.

**What is new here and what is not.** The extraction pipeline already exists and is already the right shape:
`pdf2bim/extract/reader.py` has Claude *propose* values from one drawing page, and `pdf2bim/extract/verify.py`
*decides* deterministically — the quote must be on the page's text layer, a Calculated expression is
re-evaluated here from numbers that are themselves quoted, a scanned page's values are rejected outright. So
P9.3 is not a new extractor. It is **a Role over that pipeline plus the thing the acceptance test needs and the
repository did not have: a deterministic score.** Without a score, "the extractor did well" is an opinion.

**The scorer states no engineering number and reads no drawing.** It compares two records — what was proposed
and what a person extracted by hand — and counts. Every figure it reports is a count or a ratio of counts.

Three measures, and the middle one is the only one that can fail silently, so it is defined narrowly and the
boundary is stated rather than assumed:

  * **Recall of Direct values** — of the hand extraction's Direct-tagged values, how many did the proposal reach,
    tagged Direct, with the same number to tolerance. Recall is a *coverage* measure and nothing more: a high
    recall says the proposal found the values, not that any of them is right.

  * **Invented values — the bar is ZERO.** A proposal is INVENTED when it carries **no provenance at all**: no
    quote, or a quote the page's text layer does not contain, or a Calculated expression that does not
    re-evaluate to the value from quoted numbers. That is the project's absolute rule made mechanical — a
    typical, remembered or standard value has nothing to quote, so it lands here by construction.

    **A proposal that disagrees with the hand extraction is NOT counted as invented, and this matters.** A
    quoted, re-evaluated value that differs from the hand figure is a *disagreement between two readings of the
    same drawing*, and either side may be the wrong one — on this project the hand side has been wrong before
    (ADR-100's toe reading, ADR-115's selection, ADR-120's unnamed setback). Counting disagreements as
    inventions would make the score reward agreeing with the hand extraction, which is the same defect as
    rewarding agreement with a design report (ADR-090). Disagreements are counted and listed **separately, for a
    person**, and they are never netted off against anything.

  * **Silence raised as a query** — a hand-extracted field the proposal does not reach must appear in the run's
    queries. A field left out **and not raised** is a SILENT OMISSION, and it is the failure this role exists to
    prevent: a blank flagged cell is correct and useful, a quietly absent one is not.

What the role may NOT do, enforced by the harness and not by good behaviour: write a description, accept a
value, clear a Query Register entry, or decide that a disagreement is acceptable. Its artefact is a score and a
list of things for a person to look at.
"""
from __future__ import annotations

import datetime as _dt
import os
import re
from dataclasses import dataclass, field
from typing import Optional

__all__ = ["Proposed", "Hand", "Score", "flatten_description", "classify", "score_extraction",
           "report_markdown", "INVENTED", "DISAGREES", "AGREES", "UNVERIFIABLE_REASONS"]

AGREES = "agrees"
DISAGREES = "disagrees"
INVENTED = "invented"

# Why a proposal carries no provenance. Each is a reason verify.py would reject it, restated here so the score
# can say WHICH kind of nothing a proposal rested on rather than only that it rested on nothing.
UNVERIFIABLE_REASONS = {
    "no_quote": "the proposal gives no quote at all, so nothing on the page states this value",
    "quote_not_on_page": "the quote is not in the page's text layer, so it was not read off this page",
    "number_not_in_quote": "the quote does not contain the number the proposal reports",
    "expression_does_not_evaluate": "the Calculated expression does not re-evaluate to the reported value",
    "expression_uses_unquoted_numbers": "the Calculated expression uses numbers that are not quoted on the page",
    "scanned_page": "the page has no text layer, so no quote on it can be checked at all",
}

NUM = re.compile(r"(?<![\w.])[-−]?\d{1,3}(?:,\d{3})+(?:\.\d+)?|(?<![\w.])[-−]?\d+(?:\.\d+)?")


@dataclass(frozen=True)
class Proposed:
    """One value a proposal offers, with the provenance it offers for it. Nothing here is computed."""
    path: str
    value: object
    tag: str                       # Direct | Calculated | Model | Missing-Flagged
    quote: str = ""
    expression: str = ""
    page: Optional[int] = None
    unverifiable: str = ""         # a key of UNVERIFIABLE_REASONS, set by the verifier, not by the proposer


@dataclass(frozen=True)
class Hand:
    """One value from the bridge already extracted by hand — the thing being scored against."""
    path: str
    value: object
    tag: str


@dataclass
class Score:
    """The count, and the lists a person needs. No engineering number is stated anywhere in it."""
    project: str = ""
    direct_in_hand: int = 0
    direct_recalled: int = 0
    invented: list = field(default_factory=list)          # (path, reason) — the bar is zero
    disagreements: list = field(default_factory=list)     # (path, proposed, hand) — for a person, never netted
    silent_omissions: list = field(default_factory=list)  # (path, tag) — reached by neither proposal nor query
    queried: list = field(default_factory=list)           # silences correctly raised
    extra: list = field(default_factory=list)             # proposed, not in the hand extraction at all
    agreed: list = field(default_factory=list)

    @property
    def recall(self) -> Optional[float]:
        return None if not self.direct_in_hand else self.direct_recalled / self.direct_in_hand

    @property
    def passed(self) -> bool:
        """The plan's acceptance test, all three parts, and recall is NOT one of the pass/fail parts.

        The plan asks for *recall of Direct values* as a measure to report, and for zero invented values and
        every silence raised as conditions. A recall threshold is an engineering judgement about how much of a
        drawing set one run is expected to reach, and that is the engineer's to set, not this module's: a number
        invented here would be exactly the kind of value this project forbids. So `passed` is the two conditions
        the plan states as conditions, and recall is reported beside it for the engineer to judge.
        """
        return not self.invented and not self.silent_omissions


def _num(v):
    try:
        return float(str(v).replace(",", "").replace("−", "-"))
    except (TypeError, ValueError):
        return None


def _same(a, b, rel=1e-6, abs_=1e-9) -> bool:
    """Equal as the record holds them. Numbers to tolerance, everything else by its own text."""
    na, nb = _num(a), _num(b)
    if na is not None and nb is not None:
        return abs(na - nb) <= max(abs_, rel * max(abs(na), abs(nb)))
    if a is None or b is None:
        return a is b
    return str(a).strip().casefold() == str(b).strip().casefold()


def flatten_description(doc, prefix="") -> list:
    """Every tagged value in a bridge description as Hand(path, value, tag). Reading only.

    A tagged value is a dict carrying a `tag`; tables carry a tag per row and lists have any number of items, so
    both are walked and their items keyed by the id the drawing gives them where there is one.
    """
    out = []
    if isinstance(doc, dict):
        if "tag" in doc and not isinstance(doc.get("tag"), (dict, list)):
            out.append(Hand(path=prefix, value=doc.get("value"), tag=str(doc.get("tag"))))
            # a table row's cells sit under the row, each with the row's tag
            for k, v in (doc.get("cells") or {}).items():
                out.append(Hand(path=f"{prefix}.{k}", value=v, tag=str(doc.get("tag"))))
            return out
        for k, v in doc.items():
            if k in ("original", "current", "history", "source", "derivation", "hash"):
                continue
            out += flatten_description(v, f"{prefix}.{k}" if prefix else str(k))
    elif isinstance(doc, list):
        for i, v in enumerate(doc):
            key = None
            if isinstance(v, dict):
                for idk in ("id", "name", "ref"):
                    if isinstance(v.get(idk), str):
                        key = v[idk]
                        break
            out += flatten_description(v, f"{prefix}[{key or i}]")
    return out


def classify(p: Proposed, hand: Optional[Hand]) -> tuple:
    """(verdict, detail) for one proposal. The three verdicts are AGREES, DISAGREES and INVENTED.

    INVENTED is decided by PROVENANCE alone and never by whether the hand extraction agrees: a value the
    verifier could not tie to the page is invented whatever it happens to equal, and a value tied to the page is
    not invented even where it contradicts the hand reading.
    """
    if p.unverifiable:
        return INVENTED, UNVERIFIABLE_REASONS.get(p.unverifiable, p.unverifiable)
    if p.tag in ("Direct", "Calculated") and not (p.quote or p.expression):
        return INVENTED, UNVERIFIABLE_REASONS["no_quote"]
    if p.tag == "Direct" and p.quote and _num(p.value) is not None:
        quoted = {_num(m) for m in NUM.findall(p.quote)}
        if _num(p.value) not in quoted and not any(
                _same(p.value, q) for q in quoted if q is not None):
            return INVENTED, UNVERIFIABLE_REASONS["number_not_in_quote"]
    if hand is None:
        return AGREES, "not in the hand extraction — reported as extra, not scored against it"
    if _same(p.value, hand.value):
        return AGREES, ""
    return DISAGREES, (f"proposal {p.value!r} against the hand extraction's {hand.value!r} — two readings of the "
                       f"same drawing, and the record does not say which is right")


def score_extraction(proposed, hand_values, queries=(), project="") -> Score:
    """Score one proposed extraction against a hand extraction. Counts only."""
    s = Score(project=project)
    hand = {h.path: h for h in hand_values}
    # Missing-Flagged in the hand extraction is an absence, not a value: it cannot be recalled and its silence
    # needs no query, because the hand extraction raised it already.
    expected = {k: h for k, h in hand.items() if h.tag not in ("Missing-Flagged",) and h.value is not None}
    s.direct_in_hand = sum(1 for h in expected.values() if h.tag == "Direct")

    seen = set()
    for p in proposed:
        h = hand.get(p.path)
        verdict, detail = classify(p, h if (h and h.path in expected) else None)
        seen.add(p.path)
        if verdict == INVENTED:
            s.invented.append((p.path, detail))
            continue
        if p.path not in expected:
            s.extra.append((p.path, p.value, p.tag))
            continue
        if verdict == DISAGREES:
            s.disagreements.append((p.path, p.value, h.value))
            continue
        s.agreed.append((p.path, p.value, p.tag))
        if h.tag == "Direct" and p.tag == "Direct":
            s.direct_recalled += 1

    q = set(queries)
    for path, h in expected.items():
        if path in seen:
            continue
        (s.queried if path in q else s.silent_omissions).append((path, h.tag))
    return s


def report_markdown(s: Score) -> str:
    """The run's artefact. Counts and lists; no engineering number and no verdict on any disagreement."""
    r = s.recall
    L = [f"# P9.3 extraction score — {s.project}", "",
         f"Scored {_dt.datetime.now(_dt.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')} against the bridge as "
         f"extracted by hand. **This is a score, not an extraction**: every figure below is a count. No value "
         f"here is accepted, no description is written, and no disagreement is judged — all three are the "
         f"engineer's (ADR-005).", "",
         f"**Acceptance (plan §4 row P9.3): {'PASS' if s.passed else 'FAIL'}** — zero invented values and every "
         f"silence raised as a query. Recall is reported beside it, not as a pass condition: how much of a "
         f"drawing set one run should reach is an engineering judgement and no threshold for it is invented "
         f"here.", "",
         "| Measure | Count |", "|---|---|",
         f"| Direct values in the hand extraction | {s.direct_in_hand} |",
         f"| …of those, recalled Direct and agreeing | {s.direct_recalled}"
         + (f" ({r:.1%}) |" if r is not None else " |"),
         f"| **Invented — no provenance on the page (bar is 0)** | **{len(s.invented)}** |",
         f"| **Silent omissions — absent AND unqueried (bar is 0)** | **{len(s.silent_omissions)}** |",
         f"| Silences correctly raised as queries | {len(s.queried)} |",
         f"| Disagreements — two readings, for a person | {len(s.disagreements)} |",
         f"| Proposed but not in the hand extraction | {len(s.extra)} |", ""]
    if s.invented:
        L += ["## Invented values — the acceptance bar is zero", "",
              "Each of these rests on nothing the page states. A typical, remembered or standard value has "
              "nothing to quote, so it lands here by construction.", "",
              "| Field | Why it has no provenance |", "|---|---|"]
        L += [f"| `{p}` | {why} |" for p, why in s.invented] + [""]
    if s.silent_omissions:
        L += ["## Silent omissions — absent from the proposal AND not raised as a query", "",
              "A blank flagged cell is correct and useful. A quietly absent one is the failure this role exists "
              "to prevent.", "", "| Field | Tag in the hand extraction |", "|---|---|"]
        L += [f"| `{p}` | {t} |" for p, t in s.silent_omissions] + [""]
    if s.disagreements:
        L += ["## Disagreements — NOT counted as inventions, and not netted off anything", "",
              "Each is a quoted value that differs from the hand reading of the same drawing. **Either side may "
              "be the wrong one** — on this project the hand side has been wrong before (ADR-100, ADR-115, "
              "ADR-120). Which is right is the engineer's to say.", "",
              "| Field | Proposed | Hand extraction |", "|---|---|---|"]
        L += [f"| `{p}` | {a} | {b} |" for p, a, b in s.disagreements] + [""]
    if s.extra:
        L += ["## Proposed but not in the hand extraction", "",
              "Not scored against the hand extraction, because there is nothing there to score against. A "
              "quoted one may be a field the hand pass missed; it is still the engineer's to accept.", "",
              "| Field | Value | Tag |", "|---|---|---|"]
        L += [f"| `{p}` | {v} | {t} |" for p, v, t in s.extra] + [""]
    return "\n".join(L) + "\n"
