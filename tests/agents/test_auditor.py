#!/usr/bin/env python3
"""P9.2 — the like-for-like auditor, and §4's acceptance test for it (plan row P9.2).

    Acceptance: re-derives ADR-092 and ADR-094 from the record without being told the answer.

"Without being told the answer" is the whole test, so it is built to be failable:

  * The auditor is run over the committed comparison reports **as they stand**. Nothing names ADR-092 or
    ADR-094 to it, no expected row is passed in, and the assertions below check that the two decisions'
    findings fall out of the record's own wording.
  * A **control** is run beside each: the same auditor, on a row rewritten so the two sides ARE like for like,
    must raise nothing. An auditor that flags everything would pass the first half and fail here, and flagging
    everything is this role's characteristic failure mode.
  * A **negative** is run too: a row whose two sides differ in scope in a way the record states plainly must be
    flagged even though its percentage difference is small. A scope mismatch is not a function of the gap size.

The two decisions being re-derived:

  * **ADR-092 — the wrong critical member.** SB01's and SB02's report values are the critical element over the
    three bridges of the set, so the report's critical girder may sit on a bridge a single run does not contain.
    Naming the member matters more than most of the gaps being chased: SB01's girder-to-girder spread is +17.3 %.
  * **ADR-094 — per-pile against shared.** A per-pile envelope is an upper bound by construction, because no
    single load position produces every pile's worst case at once. Set against a drawing value that behaves like
    a shared pier-line reaction, it overstates the platform side whatever the model does.

The auditor states no engineering number of its own; the last block pins that too.
"""
import glob
import os
import re as _re2
import sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)

from pdf2bim.agents import auditor as A
from pdf2bim.agents import harness as H

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


REPORTS = sorted(glob.glob(os.path.join(R, "projects", "*", "model", "COMPARISON_REPORT*.md")))
t("the committed comparison reports are found", len(REPORTS) >= 5, f"{len(REPORTS)} reports")

AUDITED = {p: A.audit_report(p) for p in REPORTS}
ALL = [(p, r, f) for p, rows in AUDITED.items() for r, f in rows]
t("every report parses into comparison rows", all(len(v) for v in AUDITED.values()),
  f"{sum(len(v) for v in AUDITED.values())} rows")


def project(p):
    return os.path.basename(os.path.dirname(os.path.dirname(p)))


def flags(kind, pred=lambda p, r: True):
    return [(p, r, [x for x in f if x.kind == kind]) for p, r, f in ALL
            if any(x.kind == kind for x in f) and pred(p, r)]


# --- ACCEPTANCE, HALF 1: ADR-092, re-derived ---------------------------------------------------------------
# Nothing below names ADR-092. The question asked of the record is only "are the two sides the same member or
# the same population", and the SB01 / SB02 girder rows must come back as not.
g092 = flags("population", lambda p, r: project(p) in ("B12452", "B12453") and "Girder" in r.item)
t("ADR-092 RE-DERIVED: the auditor flags the SB01 / SB02 girder rows as drawn from a different population, "
  "without being told to look at them",
  len(g092) >= 2, f"{len(g092)} girder rows flagged on B12452 / B12453")
t("and the finding it states is ADR-092's: the report's critical element may sit on a bridge this run does not "
  "contain",
  all("set" in x.says.lower() or "bridges" in x.says.lower() for _, _, fl in g092 for x in fl))
t("each one quotes the record text it was derived from, so the derivation can be checked",
  all(x.evidence and "three bridges" in x.evidence.lower() for _, _, fl in g092 for x in fl),
  g092[0][2][0].evidence[:70] if g092 else "")
t("and it flags a member mismatch where the benchmark names a girder the platform row is not",
  len(flags("member")) >= 1, f"{len(flags('member'))} member mismatches")

# The discrimination that makes half 1 mean something: the same report's PILE rows are not flagged for
# population, because SB01's preamble says the pile values are that bridge's own. An auditor that applied the
# preamble whole would flag every row of the report and say nothing.
sb01_piles = flags("population", lambda p, r: project(p) == "B12452" and "Pile" in r.item)
t("the SAME report's pile rows are NOT flagged for population — the preamble is read clause by clause, not whole",
  not sb01_piles, f"{len(sb01_piles)} pile rows flagged (want 0)")

# --- ACCEPTANCE, HALF 2: ADR-094, re-derived ---------------------------------------------------------------
g094 = flags("aggregation", lambda p, r: "Pier" in r.item)
t("ADR-094 RE-DERIVED: the auditor flags the pier pile rows as an aggregation mismatch",
  len(g094) >= 3, f"{len(g094)} pier rows flagged across the set")
t("and the finding it states is ADR-094's: a per-item envelope is an upper bound by construction",
  all("upper bound" in x.says.lower() for _, _, fl in g094 for x in fl))
t("it quotes the envelope side of every one of them from the record",
  all("envelope side" in x.evidence for _, _, fl in g094 for x in fl),
  g094[0][2][0].evidence[:80] if g094 else "")
unstated = [x for _, _, fl in g094 for x in fl if x.side == "benchmark"]
t("and on most of them it says the BENCHMARK's aggregation is the thing the record does not state — which is the "
  "question ADR-094 put to the designer, not an assertion that it is shared",
  len(unstated) >= 3 and all("no aggregation stated" in x.evidence or "does not state" in x.says
                             for x in unstated),
  f"{len(unstated)} of {sum(len(fl) for _, _, fl in g094)} name the benchmark side")
both = [x for _, _, fl in g094 for x in fl if x.side == "both"]
t("where the record DOES state a shared pier on one side, it quotes both sides instead of asking",
  all("group side" in x.evidence and "envelope side" in x.evidence for x in both),
  f"{len(both)} row(s) with both sides stated")

# --- the third class it finds unprompted: ADR-100's location mismatch ----------------------------------------
loc = flags("location")
t("the auditor also finds ADR-100's class unprompted: pile rows naming two locations for one quantity",
  len(loc) >= 10, f"{len(loc)} rows")
t("and says why two locations cannot be compared — what lies between them",
  all("between" in x.says.lower() for _, _, fl in loc for x in fl))

# --- THE CONTROL: a like-for-like row must raise NOTHING ------------------------------------------------------
clean = A.Row(item="Girder ULS sagging moment M* (kNm)", reference="15,089",
              source="report table 4-29 (42-S1-05)", platform="15,826",
              where="42-S1-05 ULS-B-0087", difference="+4.9 %",
              note="same girder, same limit state, same combination basis",
              preamble="Run runS1; platform values are INDICATIVE.")
t("CONTROL: a row whose two sides name the same member and nothing else differs raises NO flag",
  A.audit_row(clean) == [], f"{[f.kind for f in A.audit_row(clean)]}")
t("the control matters: without it an auditor that flagged every row would pass both halves above",
  A.audit_row(clean) == [] and len([1 for _, _, f in ALL if f]) < len(ALL),
  f"{len([1 for _, _, f in ALL if f])} of {len(ALL)} real rows flagged")

# --- THE NEGATIVE: scope is not a function of gap size --------------------------------------------------------
small_gap = A.Row(item="Pile SLS N max, abutment A (kN)", reference="4,686",
                  source="0201 table 1 (design max for the abutment)", platform="4,650",
                  where="A-03 SLS-S-0091", difference="-0.8 %",
                  note="worst pile envelope across the abutment")
fl = A.audit_row(small_gap)
t("NEGATIVE: a row whose sides differ in scope is flagged even where the difference is under 1 %",
  any(f.kind == "aggregation" for f in fl), f"difference -0.8 %, flags {[f.kind for f in fl]}")

# --- the role's own contract ----------------------------------------------------------------------------------


def _try(f):
    try:
        f()
        return False
    except Exception:
        return True


t("a flag with no record text behind it cannot be constructed — an opinion is not a finding",
  _try(lambda: A.Flag(kind="member", says="x", evidence="")))
t("a flag outside the five named classes cannot be constructed",
  _try(lambda: A.Flag(kind="vibes", says="x", evidence="y")))

t("the auditor role exists in the harness and may not call the Checker or build a model",
  "pdf2bim.agents.checker.check" not in H.AUDITOR.tools
  and not any("model" in x or "girder_checks" in x for x in H.AUDITOR.tools),
  f"{sorted(H.AUDITOR.tools)}")
t("acceptance is unreachable to it, as to every role — refused at construction",
  all(x not in H.AUDITOR.tools for x in H.FORBIDDEN_EVERYWHERE))
t("and 'engineering number of its own' is in its forbidden-output contract",
  "engineering number of its own" in H.AUDITOR.forbids)

# Nothing the auditor writes may introduce a figure that is not already in the record. Two checks, because the
# role's forbidden-output contract says "engineering number of its own" and that has to mean something.
import re as _re

t("no sentence the auditor writes contains a figure of its own — its prose states scope, never a quantity",
  not [x.says for _, _, fl in ALL for x in fl if _re.search(r"\d{3,}", x.says)],
  "; ".join(x.says[:40] for _, _, fl in ALL for x in fl if _re.search(r"\d{3,}", x.says))[:90] or "none")

md = A.report_markdown(AUDITED[REPORTS[0]], project(REPORTS[0]))
# Fields joined WITH separators: concatenated bare, 'table 4-10' and '1,873' run together into '101873' and a
# sourced figure then looks unsourced.
rowtext = " ".join(" ".join((r.item, r.reference, r.source, r.platform, r.where, r.difference, r.note,
                             r.preamble)) for r, _ in AUDITED[REPORTS[0]])
# The auditor's own boilerplate names the decisions and the project it is auditing; those are not figures.
BOILERPLATE = {"113", "092", "094", "100", project(REPORTS[0]).lstrip("B")}


def _digits(text):
    """Digit runs with thousands separators removed, so '15,588' and '15588' are the same figure. Whitespace is
    KEPT: stripping it merges digits across field boundaries ('table 4-6' + '15,588' -> '615588') and the check
    would then miss figures that are in fact sourced."""
    return set(_re.findall(r"\d{3,}", _re.sub(r"(?<=\d),(?=\d)", "", text)))


unsourced = sorted(_digits(md) - _digits(rowtext) - BOILERPLATE)
t("every figure in the written audit traces to the row it came from",
  not unsourced, ", ".join(unsourced[:6]) if unsourced else "none")

# --- T25: the record's own resolutions, and the record's own exceptions -------------------------------------
# 39 flagged rows nobody can act on is not a worklist, so two refinements, each of which must be checkable:
#   1. a row whose note already states what was done about its mismatch is classified RESOLVED, never suppressed;
#   2. a preamble clause carrying its own EXCEPTION does not flag a row that satisfies the exception.
# Both are places where an auditor could quietly become a rubber stamp, so each has a negative beside it.

OPEN = [(p, r, [f for f in fl if f.open]) for p, r, fl in ALL if any(f.open for f in fl)]
DONE = [(p, r, [f for f in fl if not f.open]) for p, r, fl in ALL if any(not f.open for f in fl)]
t("the audit now separates open mismatches from ones the record itself resolves",
  OPEN and DONE, f"{sum(len(f) for _, _, f in OPEN)} open, {sum(len(f) for _, _, f in DONE)} resolved")
t("a resolved flag is CLASSIFIED, not dropped — it is still in the audit, with its resolution attached",
  all(f.resolved_by for _, _, fl in DONE for f in fl)
  and all(f.evidence for _, _, fl in DONE for f in fl))
t("and every resolution names the decision that made it, by number",
  all(_re2.search(r'ADR-\d{3}', f.resolved_by) for _, _, fl in DONE for f in fl),
  next((f.resolved_by for _, _, fl in DONE for f in fl), ""))

# The bar is two-part: a word of resolution AND a decision cited. Each half alone must NOT resolve anything.
base = dict(item="Pile SLS N max, abutment A (kN)", reference="4,686",
            source="0201 table 1 (design max for the abutment)", platform="2,868",
            where="A-03 SLS-S-0091", difference="-38.8 %", preamble="Run runS1.")
word_only = A.Row(note="withdrawn as a gap; the platform's envelope is an upper bound", **base)
adr_only = A.Row(note="see ADR-094 for the basis of this envelope; upper bound for traffic", **base)
both = A.Row(note="NOT A GAP (ADR-094): the benchmark is a shared pier-line value; upper bound envelope", **base)
t("a resolution WORD with no decision cited does not resolve the flag",
  all(f.open for f in A.audit_row(word_only)), f"{[f.resolved_by for f in A.audit_row(word_only)]}")
t("a decision cited with no word of resolution does not resolve it either",
  all(f.open for f in A.audit_row(adr_only)))
t("both together do", all(not f.open for f in A.audit_row(both)) and A.audit_row(both),
  A.audit_row(both)[0].resolved_by if A.audit_row(both) else "")
t("'the designer has been asked' is NOT a resolution — being asked is not being answered",
  all(f.open for f in A.audit_row(A.Row(note="raised with the designer as Q1 (ADR-094); upper bound envelope",
                                        **base))))

# The exception. SB02's preamble carries one — "unless marked per abutment" — and the SIX pile rows that are so
# marked satisfy it, so none of those flags.
#
# CORRECTED 2026-12-30 (T30, ADR-122). This assertion read `not sb02_piles` — zero SB02 pile rows flagged — and
# it passed for the wrong reason: SB02's preamble clause names no subject of its own ("report values are …"), so
# before ADR-122 it reached no row of that report at all and zero was trivially true. It asserted the exception
# was being honoured while in fact nothing was being tested. With the clause now reaching every row, the
# exception is tested for real, and the record says the expected count is ONE, not zero:
#
#   * six rows are marked per abutment ("Pile SLS N max, abutment A2", … ) AND cite drawing 0201 table 1 — the
#     exception covers them and they correctly do not flag;
#   * `Pile SLS moment (kNm)` names no abutment and its Source is **report table 4-14**, not the drawing. By the
#     preamble's own words it is therefore a report value and so "the critical element over the three bridges",
#     and the exception does not reach it. Flagging it is correct, and it is a finding on the live record: that
#     row's -29.3 % is set against a set-wide critical value and nothing in the record said so.
#
# The assertion below is tightened rather than loosened: it names which rows must not flag and which must.
sb02_piles = [r.item for p, r, f in ALL
              if project(p) == "B12453" and "Pile" in r.item and any(x.kind == "population" for x in f)]
t("the exception covers every SB02 pile row that is marked per abutment — none of those flags",
  not [i for i in sb02_piles if "abutment" in i.lower()],
  f"flagged: {sb02_piles}")
t("and it does NOT reach the one pile row that is not so marked and cites a report table instead",
  sb02_piles == ["Pile SLS moment (kNm)"], f"{sb02_piles}")

exc_pre = ("Report girder values are the critical element over the three bridges unless marked per abutment.")
t("the exception is honoured for a row it covers",
  not [f for f in A.audit_row(A.Row(item="Pile SLS N max, abutment A2 (kN)", reference="2,713",
                                    source="0201 table 1", platform="2,335", where="A-01 SLS-S-0089",
                                    difference="-13.9 %", note="", preamble=exc_pre))
       if f.kind == "population"])
t("and NOT honoured for a row it does not cover — the girder rows still flag on the same preamble",
  [f for f in A.audit_row(A.Row(item="Girder ULS sagging moment M* (kNm)", reference="15,924",
                                source="report table 4-6", platform="15,588", where="G01-01 ULS-B-0156",
                                difference="-2.1 %", note="", preamble=exc_pre))
   if f.kind == "population"])
t("a vague exception cancels nothing — it must share a word with the row's own item",
  [f for f in A.audit_row(A.Row(item="Girder ULS sagging moment M* (kNm)", reference="15,924",
                                source="report table 4-6", platform="15,588", where="G01-01 ULS-B-0156",
                                difference="-2.1 %", note="",
                                preamble="Report girder values are the critical element over the three "
                                         "bridges unless stated otherwise."))
   if f.kind == "population"])

print(f"\n{sum(res)}/{len(res)} passed")
sys.exit(0 if all(res) else 1)
