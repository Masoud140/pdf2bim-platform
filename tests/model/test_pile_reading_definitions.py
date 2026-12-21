#!/usr/bin/env python3
"""Two readings of "pile axial force" exist in the platform, and they must never be compared with each other.

Found 2026-12-22 while running A10 (ADR-100). Drawing 0201 table 1's values are AT THE PILE HEAD — the owner
stated this on 2026-12-21 (ADR-094). But the two places the platform produces a pile axial force do not agree:

  * `pdf2bim.model.combinations.schedule` summarises `piles[<id>][ls]["N"]["max"]` as the maximum over EVERY
    response row of the pile — every element, both ends. Under gravity that maximum is at the TOE, because the
    toe carries the pile's own weight over the whole shaft as well as what the superstructure delivers.
  * `tools/pier_pile_breakdown.pile_head_axial` and `tools/abutment_pile_group.py` read the topmost element only,
    which is the quantity the benchmark is stated at.

Every `Pile ... N max` row in the COMPARISON_REPORT.md files was produced by the first, and compared against a
benchmark that is the second. On SB42 abutment A the gap between them was measured exactly:

    A-03 SLS, whole-pile maximum (reports) 3,175 kN
    A-03 SLS, pile head (A10 run)          2,868 kN
    difference                               307 kN
    pile self weight, 900 mm dia, RL 2.1 to -17.2 = 19.3 m, at 25 kN/m3
                                           = pi x 0.45^2 x 19.3 x 25 = 307 kN   <- to the kilonewton

So the difference is not a discrepancy to investigate: it is the pile self weight, and the definitions are both
correct for their own purpose. What was wrong was comparing one against a benchmark stated on the other.

This test pins the distinction at unit level, on a synthetic three-element pile, so neither reading can drift into
the other. It needs no bridge build, which is deliberate: the real runs take about ten minutes each.
"""
import math
import os
import sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)
sys.path.insert(0, os.path.join(R, "tools"))

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


class FakeModel:
    """Three stacked pile elements: head at the top, toe at the bottom."""
    def __init__(self):
        self.nodes = {0: (0.0, 0.0, 2.1), 1: (0.0, 0.0, -4.3), 2: (0.0, 0.0, -10.7), 3: (0.0, 0.0, -17.2)}
        self.beams = {10: {"n1": 0, "n2": 1},   # head element
                      11: {"n1": 1, "n2": 2},
                      12: {"n1": 2, "n2": 3}}   # toe element


class FakeRS:
    def __init__(self, names):
        self.names = names


# N1 at each element of pile A-03: the force grows downwards as the shaft's own weight accumulates.
NAMES = [("P", ("A-03", 10), "N1"), ("P", ("A-03", 11), "N1"), ("P", ("A-03", 12), "N1")]
HEAD, MID, TOE = 2868.0, 3010.0, 3175.0
VEC = [HEAD, MID, TOE]

mdl = {"model": FakeModel()}
RS = FakeRS(NAMES)

from pier_pile_breakdown import pile_head_axial

got = pile_head_axial(RS, mdl, VEC, "A-03")
t("pile_head_axial reads the TOPMOST element, not the largest value", got == HEAD,
  f"got {got:,.0f}, head {HEAD:,.0f}, largest along the shaft {TOE:,.0f}")

t("the head reading is NOT the whole-pile maximum", got != max(VEC),
  f"head {got:,.0f} vs whole-pile max {max(VEC):,.0f}")

# the schedule()-style summary: maximum over every row of the pile
whole = max(VEC)
t("the whole-pile summary reads the TOE under gravity", whole == TOE, f"{whole:,.0f} at the toe element")

# the difference between the two readings is the shaft's own weight, and that is the whole point
W = math.pi * (0.900 / 2) ** 2 * (2.1 - (-17.2)) * 25.0
t("difference between the readings = pile self weight (SB42 A-03 datum)",
  abs((TOE - HEAD) - W) < 1.0, f"{TOE - HEAD:,.0f} kN measured, {W:,.0f} kN computed")

# ordering must hold whichever way the numbers are fed in, so a sign or sort change is caught
for order in ([2, 1, 0], [1, 0, 2]):
    RS2 = FakeRS([NAMES[i] for i in order])
    V2 = [VEC[i] for i in order]
    t(f"head reading is independent of row order {order}",
      pile_head_axial(RS2, mdl, V2, "A-03") == HEAD)

# and a pile absent from the model must raise rather than return something plausible
try:
    pile_head_axial(RS, mdl, VEC, "A-99")
    t("an absent pile raises rather than returning a number", False, "returned instead of raising")
except SystemExit:
    t("an absent pile raises rather than returning a number", True)

print(f"\n{sum(res)}/{len(res)} passed")
sys.exit(0 if all(res) else 1)
