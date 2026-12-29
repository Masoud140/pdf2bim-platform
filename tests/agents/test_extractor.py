#!/usr/bin/env python3
"""P9.3 — the Extractor, and §4's acceptance test for it (plan row P9.3).

    Acceptance: recall of Direct values, ZERO invented values, every silence raised as a query.

Built to be failable. The two pass conditions are each seeded here with instances that MUST be caught, and each
is seeded beside a near-miss that must NOT be caught, because a scorer that calls everything invented would pass
the first half of every test below and be worthless:

  * **invented** — one seeded instance per reason in `UNVERIFIABLE_REASONS`, and beside them a quoted value that
    *disagrees with the hand extraction*, which must be classified as a DISAGREEMENT and not as an invention.
    That distinction is the design decision in this module and the one most worth pinning: counting
    disagreements as inventions would make the score reward agreeing with the hand extraction, which is the same
    defect as rewarding agreement with a design report (ADR-090), and on this project the hand side has been
    wrong before (ADR-100, ADR-115, ADR-120).
  * **silence** — a hand-extracted field the proposal drops and does not query must be a SILENT OMISSION; the
    same field dropped and queried must not be.

The role's own contract is pinned too: it may not name acceptance at construction, and `new_description.py` —
the tool that would turn a proposal into a description — is deliberately NOT on its allowlist, so the gap
between proposing and writing is a gap in the allowlist rather than a convention.
"""
import json
import os
import re
import sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)

from pdf2bim.agents import extractor as E
from pdf2bim.agents import harness as H

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


def P(path, value, tag="Direct", **kw):
    return E.Proposed(path=path, value=value, tag=tag, **kw)


# ---------------------------------------------------------------------------------------------------------
# 1. The hand extraction is read from a real description, not a fixture invented for the test
# ---------------------------------------------------------------------------------------------------------
DESC = os.path.join(R, "projects", "B12459-S1", "B12459-S1.bridge.0.2.json")
t("a real hand-extracted bridge description is present to score against", os.path.exists(DESC))

doc = json.load(open(DESC))
hand = E.flatten_description(doc)
t("the description flattens into tagged values", len(hand) > 100, f"{len(hand)} tagged values")
tags = {h.tag for h in hand}
t("and every one carries a tag", all(h.tag for h in hand), f"tags present: {sorted(tags)}")
t("the four tags of the categorization standard are the ones found",
  tags <= {"Direct", "Calculated", "Assumed", "Missing-Flagged", "Model", "Confirmed-Engineer",
           "Standard-verify", "code-extracted-unverified"}, f"{sorted(tags)}")
direct = [h for h in hand if h.tag == "Direct" and h.value is not None]
t("the description has Direct values to recall", len(direct) > 10, f"{len(direct)} Direct values")
t("no duplicate paths come out of the flattener",
  len({h.path for h in hand}) == len(hand), f"{len(hand) - len({h.path for h in hand})} duplicates")

# ---------------------------------------------------------------------------------------------------------
# 2. INVENTED — one seeded instance per reason, and the bar is zero
# ---------------------------------------------------------------------------------------------------------
HAND = [E.Hand("deck.width", 12.4, "Direct"),
        E.Hand("deck.skew", 23.5, "Direct"),
        E.Hand("materials.fc_deck", 40.0, "Direct"),
        E.Hand("supports[A].rl_top", 8.111, "Calculated"),
        E.Hand("project.name", None, "Missing-Flagged")]

seeded_invented = [
    # the classic: a typical value, which has nothing to quote
    (P("deck.width", 12.4, quote=""), "no_quote"),
    # a quote the page does not contain — verify.py's own rejection, restated
    (P("deck.skew", 23.5, quote="SKEW 23.5", unverifiable="quote_not_on_page"), "quote_not_on_page"),
    # a number that is not in the quote offered for it
    (P("materials.fc_deck", 40.0, quote="CONCRETE GRADE S50 DECK"), "number_not_in_quote"),
    # Calculated that does not re-evaluate
    (P("supports[A].rl_top", 8.111, tag="Calculated", expression="9.611 - 1.500",
       unverifiable="expression_does_not_evaluate"), "expression_does_not_evaluate"),
    (P("supports[A].rl_top", 8.111, tag="Calculated", expression="9.611 - 1.500",
       unverifiable="expression_uses_unquoted_numbers"), "expression_uses_unquoted_numbers"),
    # a scanned page can be checked at all
    (P("deck.width", 12.4, quote="DECK WIDTH 12.4", unverifiable="scanned_page"), "scanned_page"),
]
for p, reason in seeded_invented:
    v, detail = E.classify(p, next((h for h in HAND if h.path == p.path), None))
    t(f"seeded invented value caught — {reason}", v == E.INVENTED and detail == E.UNVERIFIABLE_REASONS[reason],
      f"{v}")

t("every reason in UNVERIFIABLE_REASONS has a seeded instance in this test",
  {r for _, r in seeded_invented} == set(E.UNVERIFIABLE_REASONS), f"{sorted(E.UNVERIFIABLE_REASONS)}")

# ---------------------------------------------------------------------------------------------------------
# 3. The near-miss that must NOT be called invented — the design decision of this module
# ---------------------------------------------------------------------------------------------------------
disagree = P("deck.width", 12.9, quote="OVERALL DECK WIDTH 12.9")
v, detail = E.classify(disagree, HAND[0])
t("a QUOTED value that disagrees with the hand extraction is a disagreement, NOT an invention",
  v == E.DISAGREES, f"{v}")
t("and the disagreement says plainly that the record does not state which side is right",
  "does not say which is right" in detail)

agree = P("deck.width", 12.4, quote="OVERALL DECK WIDTH 12.4")
t("a quoted value that agrees is neither", E.classify(agree, HAND[0])[0] == E.AGREES)

t("a Calculated value with an expression and no unverifiable flag is not invented",
  E.classify(P("supports[A].rl_top", 8.111, tag="Calculated", expression="9.611 - 1.500"), HAND[3])[0]
  == E.AGREES)
t("a Missing-Flagged proposal is not invented — an absence has nothing to quote",
  E.classify(P("project.name", None, tag="Missing-Flagged"), HAND[4])[0] != E.INVENTED)

# ---------------------------------------------------------------------------------------------------------
# 4. SILENCE — dropped and unqueried is a silent omission; dropped and queried is not
# ---------------------------------------------------------------------------------------------------------
prop_ok = [P("deck.width", 12.4, quote="OVERALL DECK WIDTH 12.4"),
           P("deck.skew", 23.5, quote="SKEW ANGLE 23.5")]
s_silent = E.score_extraction(prop_ok, HAND, queries=(), project="fixture")
t("a hand-extracted field the proposal drops and does not query is a SILENT OMISSION",
  {p for p, _ in s_silent.silent_omissions} == {"materials.fc_deck", "supports[A].rl_top"},
  f"{s_silent.silent_omissions}")
t("and the acceptance test fails on it", not s_silent.passed)

s_queried = E.score_extraction(prop_ok, HAND, queries=("materials.fc_deck", "supports[A].rl_top"),
                               project="fixture")
t("the same two fields dropped AND raised as queries are not silent omissions",
  not s_queried.silent_omissions and len(s_queried.queried) == 2)
t("and with no invented value the acceptance test passes", s_queried.passed)
t("Missing-Flagged in the hand extraction needs no query — the hand pass raised it already",
  "project.name" not in ({p for p, _ in s_queried.silent_omissions} | {p for p, _ in s_queried.queried}),
  f"omissions {s_queried.silent_omissions}, queried {s_queried.queried}")

# ---------------------------------------------------------------------------------------------------------
# 5. RECALL — a count of coverage, and nothing is netted off it
# ---------------------------------------------------------------------------------------------------------
t("recall counts the Direct values of the hand extraction that were reached Direct and agreeing",
  s_queried.direct_in_hand == 3 and s_queried.direct_recalled == 2,
  f"{s_queried.direct_recalled}/{s_queried.direct_in_hand}")
t("recall is reported as a ratio", abs(s_queried.recall - 2 / 3) < 1e-9, f"{s_queried.recall:.3f}")
t("recall is NOT a pass condition — no threshold for it is invented in this module",
  E.score_extraction([], HAND, queries=tuple(h.path for h in HAND), project="f").passed,
  "zero recall, zero invented, every silence queried -> passes")

s_mixed = E.score_extraction(prop_ok + [P("materials.fc_deck", 40.0, quote="GRADE S50")], HAND,
                             queries=("supports[A].rl_top",), project="fixture")
t("one invented value fails the acceptance test however good the recall",
  not s_mixed.passed and len(s_mixed.invented) == 1, f"{s_mixed.invented}")
t("and a disagreement does not reduce recall or count as invented",
  not E.score_extraction([disagree], HAND, queries=tuple(h.path for h in HAND if h.path != "deck.width"),
                         project="f").invented)

# ---------------------------------------------------------------------------------------------------------
# 6. The role's contract, enforced at construction rather than by good behaviour
# ---------------------------------------------------------------------------------------------------------
def _try(f):
    """True where f raised ValueError — the construction-time refusal, not a runtime one."""
    try:
        f()
        return False
    except ValueError:
        return True


t("the EXTRACTOR role exists on the harness", H.EXTRACTOR.name == "extractor")
t("it cannot name acceptance — refused at construction, so no run can make the attempt",
  _try(lambda: H.Role(name="x", artefact="a", forbids=frozenset(),
                      tools=frozenset({"accept_decision"}))))
t("new_description.py is NOT on the allowlist — proposing is not writing",
  not any("new_description" in x for x in H.EXTRACTOR.tools), f"{sorted(H.EXTRACTOR.tools)}")
t("the forbidden-output contract names P9.3's own two failure modes",
  {"value without provenance on the page", "silence not raised as a query"} <= H.EXTRACTOR.forbids)
run = H.Run(role=H.EXTRACTOR, project="B12459")
try:
    run.call("tools/new_description.py", lambda: None)
except H.ForbiddenTool:
    pass
t("…and the refusal is in the run record, not only raised",
  len(run.refusals) == 1 and run.refusals[0]["tool"] == "tools/new_description.py" and run.state == "refused",
  f"{run.refusals}")

# ---------------------------------------------------------------------------------------------------------
# 7. The artefact states no engineering number, and the score is deterministic
# ---------------------------------------------------------------------------------------------------------
md = E.report_markdown(s_mixed)
body = "\n".join(l for l in md.splitlines() if not l.startswith("Scored "))
t("the artefact reports the acceptance verdict", "**Acceptance (plan §4 row P9.3): FAIL**" in body)
t("it lists the invented value with the reason it has no provenance", "has no provenance" in body)
s_dis = E.score_extraction(prop_ok[1:] + [disagree], HAND,
                           queries=("materials.fc_deck", "supports[A].rl_top"), project="fixture")
t("a score carrying a disagreement renders its own section",
  "## Disagreements" in E.report_markdown(s_dis), f"{s_dis.disagreements}")
t("and it says plainly that disagreements are not netted off anything",
  "not netted off anything" in E.report_markdown(s_dis))
t("that section names BOTH readings and judges neither",
  "Either side may be the wrong one" in E.report_markdown(s_dis)
  and "the engineer's to say" in E.report_markdown(s_dis))
t("no engineering unit appears in the artefact — every figure in it is a count",
  not re.search(r"\d[\d,]*\.?\d*\s*(kN|kNm|MPa)\b", body),
  "kN / kNm / MPa")
t("the score is deterministic — same inputs, same artefact",
  "\n".join(l for l in E.report_markdown(
      E.score_extraction(prop_ok + [P("materials.fc_deck", 40.0, quote="GRADE S50")], HAND,
                         queries=("supports[A].rl_top",), project="fixture")).splitlines()
      if not l.startswith("Scored ")) == body)

print(f"\n{sum(res)}/{len(res)} passed")
sys.exit(0 if all(res) else 1)
