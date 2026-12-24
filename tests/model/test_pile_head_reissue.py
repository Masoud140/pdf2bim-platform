#!/usr/bin/env python3
"""`tools/pile_head_reissue.py` — the tool that re-issued the comparison reports' pile axial rows (ADR-103).

Why these tests. The re-issue rests on three claims, and each one is a place where a wrong answer would look
entirely plausible in a report:

  1. The HEAD reading is the topmost element of the shaft, not the largest value along it. Under gravity those
     differ by the shaft's own weight, and the larger number is the one that reads better against a benchmark —
     so a silent fallback to the maximum would be invisible and flattering.
  2. The shaft self weight is computed from the model the run actually built (diameter, head and toe node
     levels), so that the difference between the two readings can be CHECKED rather than asserted. If the
     geometry ever stops reaching this function the check must go absent, not pass.
  3. A concrete-filled steel tube has a self weight this function does not compute, and it must refuse rather
     than return the concrete-only figure.

No bridge is built here: these are unit tests on a synthetic pile, deliberately, because the real runs take
minutes each. The measured figures behind them are from the 2026-12-25 runs recorded in
`docs/A10_SHARED_ABUTMENT_GROUP.md`.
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
    """SB42 A-03 as modelled: head at RL 2.1, toe at RL -17.2, three elements."""
    def __init__(self):
        self.nodes = {0: (0.0, 0.0, 2.1), 1: (0.0, 0.0, -4.3), 2: (0.0, 0.0, -10.7), 3: (0.0, 0.0, -17.2)}
        self.beams = {10: {"n1": 0, "n2": 1}, 11: {"n1": 1, "n2": 2}, 12: {"n1": 2, "n2": 3}}


import pile_head_reissue as T   # noqa: E402

# the head element (10) is deliberately placed in the MIDDLE of this list: if head_element ever degraded to
# "first row" or "last row" the other orderings below would still pass, and this one would not.
NAMES = [("P", ("A-03", 11), "N1"), ("P", ("A-03", 10), "N1"), ("P", ("A-03", 12), "N1"),
         ("P", ("A-04", 10), "N1"), ("G", ("41B-S1-09", 3), "M1")]
m = FakeModel()

# --- 1. the head element ---------------------------------------------------------------------------------
rows = T.pile_rows(NAMES, "A-03")
t("pile_rows finds every N1 row of the pile and nothing else",
  sorted(e for _, e in rows) == [10, 11, 12], f"elements {sorted(e for _, e in rows)}")
t("pile_rows does not pick up another pile or a girder", len(T.pile_rows(NAMES, "A-04")) == 1)

he = T.head_element(m, rows)
t("head_element is the topmost element whatever order the rows arrive in", he[1] == 10, f"element {he[1]}")
t("head_element is not simply the first or the last row",
  he[1] != rows[0][1] and he[1] != rows[-1][1], f"rows in order {[e for _, e in rows]}")

# reversed and rotated row orders must give the same head
for order in ([2, 1, 0], [1, 2, 0], [0, 2, 1]):
    t(f"head_element independent of row order {order}",
      T.head_element(m, [rows[i] for i in order])[1] == 10)

# --- 2. the shaft self weight, and the check it enables --------------------------------------------------
pile = {"id": "A-03", "D": 0.9, "head": 0, "toe": 3}
sw = T.shaft_self_weight(m, pile, 25.0)
hand = math.pi / 4 * 0.9 ** 2 * (2.1 - (-17.2)) * 25.0
t("shaft self weight equals the hand calculation", abs(sw - hand) < 1e-9, f"{sw:,.1f} kN")
t("and it is the 307 kN measured on SB42 A-03 (ADR-100)", abs(sw - 307.0) < 1.0, f"{sw:,.1f} kN")

# the difference between the two readings is that weight: this is the whole basis of the re-issue
HEAD_SLS, WHOLE_SLS = 2868.0, 3175.0
t("SLS: whole-pile reading minus head reading = the shaft self weight",
  abs((WHOLE_SLS - HEAD_SLS) - sw) < 1.0, f"{WHOLE_SLS - HEAD_SLS:,.0f} kN measured, {sw:,.0f} kN computed")

# at ULS the same weight carries the permanent-load factor; 1.2 is standards data and stays unverified here,
# so the test pins the RATIO the runs showed rather than asserting the factor is right
HEAD_ULS, WHOLE_ULS = 4076.0, 4445.0
t("ULS: the difference is the same weight factored, ratio 1.20 on every pile of the 2026-12-25 runs",
  abs((WHOLE_ULS - HEAD_ULS) / sw - 1.2) < 0.005, f"ratio {(WHOLE_ULS - HEAD_ULS) / sw:.3f}")

# --- 3. refusals: absent geometry and a section this function cannot weigh --------------------------------
t("no density -> no self weight (the check goes absent, it does not pass)",
  T.shaft_self_weight(m, pile, None) is None)
t("no toe node -> no self weight", T.shaft_self_weight(m, {"D": 0.9, "head": 0}, 25.0) is None)
t("no diameter -> no self weight", T.shaft_self_weight(m, {"head": 0, "toe": 3}, 25.0) is None)
t("a concrete-filled steel tube is REFUSED, not weighed as concrete alone",
  T.shaft_self_weight(m, dict(pile, t=12.0), 25.0) is None)

# a shorter shaft must weigh less, and strictly in proportion to its length: catches a sign, an absolute value
# or a fixed length slipping in
L_short, L_full = (-4.3) - (-17.2), 2.1 - (-17.2)
short = T.shaft_self_weight(m, {"D": 0.9, "head": 1, "toe": 3}, 25.0)
t("a shorter shaft weighs less, and in proportion to its length",
  short is not None and short < sw and abs(short / sw - L_short / L_full) < 1e-9,
  f"{short:,.1f} kN over {L_short:.1f} m against {sw:,.1f} kN over {L_full:.1f} m")

# --- 4. the --drop what-if (ADR-106) -----------------------------------------------------------------------
# It settled the two flagged SB41 WB rows by reproducing their recorded figures exactly. Its one dangerous
# failure mode is removing nothing and looking identical, so that is what these pin.
import json as _json   # noqa: E402

DOC = {"loads": {"hlp_positions": {"rows": [{"cells": {"name": "left", "offset": -13.319}}]},
                 "other": 1},
       "deck": {"slab_thickness": 180}}

d2 = T.drop_field(DOC, "loads.hlp_positions")
t("drop_field removes the named field", "hlp_positions" not in d2["loads"])
t("and leaves its siblings alone", d2["loads"].get("other") == 1 and d2["deck"]["slab_thickness"] == 180)
t("and does not touch the description it was given",
  "hlp_positions" in DOC["loads"], "the original still has the field")

for bad in ("loads.nonexistent", "nosuch.field", "deck.slab_thickness.deeper"):
    try:
        T.drop_field(DOC, bad)
        t(f"drop_field REFUSES an absent path {bad!r} rather than removing nothing", False,
          "returned a copy instead of raising, so the run would have been an ordinary one in disguise")
    except SystemExit:
        t(f"drop_field REFUSES an absent path {bad!r} rather than removing nothing", True)

print(f"\n{sum(res)}/{len(res)} passed")
sys.exit(0 if all(res) else 1)
