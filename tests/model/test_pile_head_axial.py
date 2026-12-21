#!/usr/bin/env python3
"""A23 / T5: the pile axial force is read AT THE PILE HEAD, as the designer stated.

Owner, 2026-12-21, on drawing 0201 table 1: "These load as mentioned in the table are at the top of the piles."

That makes the reading location a stated requirement of the comparison, not just an implementation choice, so it
is pinned here. `tools.pier_pile_breakdown.pile_head_axial` must return end-1 N of the pile's TOPMOST element,
chosen by node level, and in particular must not return:

  * the largest |N| along the pile - under gravity that is the toe, which also carries the pile's own weight
    below the head and would overstate what the superstructure delivers;
  * the value from any lower element, however much larger;
  * a value from a different pile.

Hand-built model so the right answers are known by construction: one pier with two piles of three elements each,
node levels deliberately out of element order so that picking "the first element" or "the largest value" gives a
different, wrong answer from picking the topmost.
"""
import os, sys

import numpy as np

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)
sys.path.insert(0, os.path.join(R, "tools"))
from pier_pile_breakdown import pile_head_axial   # noqa: E402

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


class _Model:
    def __init__(self, nodes, beams):
        self.nodes, self.beams = nodes, beams


class _RS:
    def __init__(self, names):
        self.names = names


# levels: head at z = 5.0, then 2.0, then -1.0 (the toe). Element ids are deliberately NOT in level order.
NODES = {1: np.array([0.0, 0.0, 5.0]), 2: np.array([0.0, 0.0, 2.0]), 3: np.array([0.0, 0.0, -1.0]),
         4: np.array([0.0, 0.0, -4.0]),
         11: np.array([3.0, 0.0, 5.0]), 12: np.array([3.0, 0.0, 2.0]), 13: np.array([3.0, 0.0, -1.0]),
         14: np.array([3.0, 0.0, -4.0])}
BEAMS = {907: {"n1": 3, "n2": 4},     # P2-04 lowest  (listed FIRST, to catch "take the first")
         903: {"n1": 1, "n2": 2},     # P2-04 TOPMOST
         905: {"n1": 2, "n2": 3},     # P2-04 middle
         913: {"n1": 11, "n2": 12},   # P2-05 topmost
         915: {"n1": 12, "n2": 13},
         917: {"n1": 13, "n2": 14}}
NAMES, VALS = [], []


def put(name, v):
    NAMES.append(name); VALS.append(v)


put(("P", ("P2-04", 907), "N1"), 1800.0)     # toe: the LARGEST, must not be picked
put(("P", ("P2-04", 903), "N1"), 1200.0)     # head: the right answer
put(("P", ("P2-04", 905), "N1"), 1500.0)     # middle
put(("P", ("P2-04", 903), "N2"), 9999.0)     # end 2 of the top element: must not be picked (N1 only)
put(("P", ("P2-04", 907), "My1"), 7777.0)    # another quantity on the same pile
put(("P", ("P2-05", 913), "N1"), 600.0)
put(("P", ("P2-05", 915), "N1"), 650.0)
put(("P", ("P2-05", 917), "N1"), 700.0)
put(("G", ("41B-S1-01", 66), "M1"), 50000.0)  # not a pile at all

MDL = {"model": _Model(NODES, BEAMS)}
RS = _RS(NAMES)
VEC = np.array(VALS)

got = pile_head_axial(RS, MDL, VEC, "P2-04")
t("the HEAD value is returned, not the toe's larger one", abs(got - 1200.0) < 1e-9,
  f"got {got:,.1f} (head 1,200; toe 1,800; middle 1,500)")
t("it is not the largest |N| along the pile", got < max(1800.0, 1500.0),
  "the toe carries the pile's own weight below the head and would overstate the superstructure's share")
t("element ordering does not decide it (the lowest element is listed first)", abs(got - 1200.0) < 1e-9)
t("end 2 of the top element is not used", abs(got - 9999.0) > 1.0)
t("another quantity on the same pile is not used", abs(got - 7777.0) > 1.0)

got5 = pile_head_axial(RS, MDL, VEC, "P2-05")
t("piles are kept apart: P2-05 returns its own head value", abs(got5 - 600.0) < 1e-9, f"got {got5:,.1f}")
t("a girder response is never picked up", abs(got5 - 50000.0) > 1.0 and abs(got - 50000.0) > 1.0)

# the head stays the head whichever way round the topmost element's nodes are given
BEAMS_FLIP = dict(BEAMS); BEAMS_FLIP[903] = {"n1": 2, "n2": 1}
t("the topmost element is found whichever way round its nodes are given",
  abs(pile_head_axial(RS, {"model": _Model(NODES, BEAMS_FLIP)}, VEC, "P2-04") - 1200.0) < 1e-9)

# a pile not in the model is an error, not a silent zero
try:
    pile_head_axial(RS, MDL, VEC, "P9-99")
    ok = False
except SystemExit:
    ok = True
t("a pile that is not in the model raises rather than returning a silent zero", ok)

print(f"\n{sum(res)} passed, {len(res) - sum(res)} failed")
sys.exit(0 if all(res) else 1)
