#!/usr/bin/env python3
"""T20 / ADR-100: the combined-action SCHEDULE must carry BOTH readings of a pile's axial force.

Why this test exists, and the sweep that produced it. `tools/checker_sweep.py` put all 28 re-issued pile rows of
all five example bridges to the Checker and every one agreed, so the published figures are right. But the sweep
also looked at what PRODUCED them, and found that `pdf2bim.model.combinations.schedule` recorded only
`piles[<id>][<ls>]["N"]["max"]` — the maximum over every element of the pile, which under gravity sits at the TOE
and carries the whole shaft's own weight. There was no head reading in the schedule at all, so not one of the
five `projects/*/compare_report.py` writers could select one, and every one of them still read `["N"]["max"]`.

The 28 committed rows are correct only because a human re-issued them by hand from a separate tool's output
(`tools/pile_head_reissue.py`, ADR-103). **Re-running any of those five writers would have silently regenerated
the ADR-100 defect** — the whole-pile figure, with the re-issue note still attached to it — and no test would
have failed, because no test runs them and the unit tests on `pile_head_axial` and `head_element` pin functions
those writers never call.

What is pinned here:

  1. The schedule carries `head_max` as well as `max`, so a consumer must CHOOSE between two named readings
     rather than being handed one.
  2. `head_max` is the reading at the TOPMOST element by node level — not the largest value along the shaft, and
     not the first element in row order.
  3. `head_z` records the level it was taken at, so the choice can be audited from the schedule alone.
  4. Where the response set carries no level for a pile element, `head_max` is ABSENT rather than defaulted to
     the maximum. A consumer that cannot tell the two readings apart must refuse the row; silently printing the
     flattering one is the defect itself.

Synthetic throughout: a hand-built schedule input with the answers known by construction, and node levels
deliberately out of element order so that picking "the first element" or "the largest value" gives a different,
wrong answer. No bridge is built — the real runs are about ten minutes each.
"""
import math
import os
import sys

import numpy as np

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)

from pdf2bim.model.combinations import schedule

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


# SB42 abutment A pile A-03, the datum ADR-100 was measured on: head 2,868 kN, whole-pile 3,175 kN at the toe.
HEAD, MID, TOE = 2868.0, 3010.0, 3175.0
Z = {10: (2.1, -4.3), 11: (-4.3, -10.7), 12: (-10.7, -17.2)}     # head element first, toe element last


def CA(order=(10, 11, 12), values=(HEAD, MID, TOE), with_meta=True):
    """A schedule() input for one pile, in a chosen row order. `order` lists element ids; `values` their N1."""
    names = [("P", ("A-03", eid), "N1") for eid in order]
    v = np.array([values[(10, 11, 12).index(eid)] for eid in order], dtype=float)
    env = {"max": v, "gmax": [f"SLS-S-{i:04d}" for i in range(len(v))],
           "min": v * 0.4, "gmin": [f"SLS-S-{i:04d}" for i in range(len(v))]}
    meta = {("P", ("A-03", eid)): {"z": Z[eid]} for eid in order} if with_meta else {}
    return {"names": names, "envelopes": {"ULS": env, "SLS": env},
            "primitives": {"meta": meta}}


N = schedule(CA())["piles"]["A-03"]["SLS"]["N"]

t("the schedule carries BOTH readings, named", "max" in N and "head_max" in N,
  f"max {N['max']:,.0f}, head_max {N.get('head_max', float('nan')):,.0f}")
t("`max` is still the whole-pile maximum, at the toe — the existing reading is unchanged",
  N["max"] == TOE, f"{N['max']:,.0f}")
t("`head_max` is the reading at the topmost element, NOT the largest along the shaft",
  N["head_max"] == HEAD, f"head {N['head_max']:,.0f} vs whole-pile {N['max']:,.0f}")
t("`head_z` records the level the head reading was taken at, so the choice is auditable",
  abs(N["head_z"] - 2.1) < 1e-9, f"RL {N['head_z']:+.3f}")
t("`head_element` names the element, so the row can be traced to it",
  N.get("head_element") == 10)
t("the governing row of the head reading is carried too, not just the value",
  isinstance(N.get("head_gmax"), str) and N["head_gmax"] == "SLS-S-0000")

# The difference between the two readings is the shaft's own weight — the whole point of ADR-100, and the
# quantity tools/checker_sweep.py puts to the Checker on every recorded row.
W = math.pi * (0.900 / 2) ** 2 * (2.1 - (-17.2)) * 25.0
t("difference between the two readings = the shaft's own weight (SB42 A-03 datum, 900 mm, RL 2.1 to -17.2)",
  abs((N["max"] - N["head_max"]) - W) < 1.0,
  f"{N['max'] - N['head_max']:,.0f} kN from the schedule, {W:,.0f} kN by arithmetic")

# Row order must not matter: a sort or a first-element shortcut is caught here.
for order in ((12, 11, 10), (11, 10, 12), (10, 12, 11)):
    M = schedule(CA(order=order))["piles"]["A-03"]["SLS"]["N"]
    t(f"the head reading is independent of row order {order}",
      M["head_max"] == HEAD and M["max"] == TOE, f"head {M['head_max']:,.0f}, max {M['max']:,.0f}")

# A pile whose largest value happens to BE at the head must still report both, and they must then be equal:
# the test must not pass merely because head < max on this fixture.
U = schedule(CA(values=(TOE, MID, HEAD)))["piles"]["A-03"]["SLS"]["N"]
t("with the largest value at the head, both readings are reported and agree",
  U["head_max"] == TOE and U["max"] == TOE)

# And the refusal: no levels, no head reading. Absent, never defaulted to the maximum.
A = schedule(CA(with_meta=False))["piles"]["A-03"]["SLS"]["N"]
t("without element levels the head reading is ABSENT, not defaulted to the whole-pile maximum",
  "head_max" not in A and A["max"] == TOE)
t("and the whole-pile reading is still there, so nothing that used it breaks",
  A["max"] == TOE and A["gmax"] is not None)

print(f"\n{sum(res)}/{len(res)} passed")
sys.exit(0 if all(res) else 1)
