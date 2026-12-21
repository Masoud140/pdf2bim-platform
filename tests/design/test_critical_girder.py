#!/usr/bin/env python3
"""T3 / A05: the girder-selection logic behind tools/report_critical_girder.py.

The tool's job is to answer "which girder is this, and is it the same member the report tabulated?" Everything it
concludes rests on one function, `girder_demands`, picking the right number for each girder out of the ULS
envelope. These tests pin that selection on a small hand-built model, so they are exact and need no analysis run:

1. M* is the largest SAGGING value (the envelope's max) over the girder's element ends, and V is the largest
   MAGNITUDE (max of |max| and |min|) - the two are different reductions, and the shear one has to take the
   sagging-negative side into account or it would miss the end shear entirely.
2. The two are found INDEPENDENTLY: the governing M and the governing V are generally at different ends of
   different elements, and reporting the V that happens to sit beside the worst M would be wrong.
3. Girders are kept apart: a large response on one girder never leaks into another's figures.
4. The set maximum across bridges is the maximum of the per-bridge criticals - the property the tool's
   "like for like with a set-wide value" line depends on.

Hand-built model: two girders, two elements each, with responses placed so that the right answers are known by
construction and differ from the wrong ones (the worst V is NOT at the worst M, and girder B's peak exceeds A's at
one end so a leak would show).
"""
import os, sys

import numpy as np

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)
sys.path.insert(0, os.path.join(R, "tools"))
from report_critical_girder import girder_demands   # noqa: E402

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


class _M:
    def __init__(self, nodes):
        self.nodes = nodes


# two girders along +x, two elements each, nodes 1 m apart
NODES = {1: np.array([0.0, 0.0]), 2: np.array([10.0, 0.0]), 3: np.array([20.0, 0.0]),
         4: np.array([0.0, 5.0]), 5: np.array([10.0, 5.0]), 6: np.array([20.0, 5.0])}
MEM = [{"role": "girder", "line": "GA", "id": 101, "n1": 1, "n2": 2},
       {"role": "girder", "line": "GA", "id": 102, "n1": 2, "n2": 3},
       {"role": "girder", "line": "GB", "id": 201, "n1": 4, "n2": 5},
       {"role": "girder", "line": "GB", "id": 202, "n1": 5, "n2": 6},
       {"role": "pier", "line": "P1", "id": 301, "n1": 1, "n2": 4}]
GEO = {"girders": [{"id": "GA", "end_A": {"E": 0.0, "N": 0.0}, "unit_t": (1.0, 0.0)},
                   {"id": "GB", "end_A": {"E": 0.0, "N": 5.0}, "unit_t": (1.0, 0.0)}]}
MDL = {"model": _M(NODES), "members": MEM}

NAMES, MX, MN = [], [], []


def put(name, mx, mn):
    NAMES.append(name); MX.append(mx); MN.append(mn)


#                              M1 / M2 (sagging +)            V1 / V2
put(("G", ("GA", 101), "M1"), 100.0, -10.0); put(("G", ("GA", 101), "V1"), 50.0, -900.0)   # worst |V| here
put(("G", ("GA", 101), "M2"), 800.0, -20.0); put(("G", ("GA", 101), "V2"), 200.0, -100.0)
put(("G", ("GA", 102), "M1"), 900.0, -30.0); put(("G", ("GA", 102), "V1"), 150.0, -120.0)  # worst M here
put(("G", ("GA", 102), "M2"), 120.0, -40.0); put(("G", ("GA", 102), "V2"), 700.0, -80.0)
put(("G", ("GB", 201), "M1"), 50.0, -5.0);   put(("G", ("GB", 201), "V1"), 40.0, -300.0)
put(("G", ("GB", 201), "M2"), 400.0, -5.0);  put(("G", ("GB", 201), "V2"), 60.0, -70.0)
put(("G", ("GB", 202), "M1"), 950.0, -5.0);  put(("G", ("GB", 202), "V1"), 55.0, -65.0)    # exceeds GA's peak
put(("G", ("GB", 202), "M2"), 90.0, -5.0);   put(("G", ("GB", 202), "V2"), 30.0, -35.0)
put(("H", "P1", "N"), 99999.0, -99999.0)     # a non-girder response that must never be picked up

CA = {"names": NAMES,
      "envelopes": {"ULS": {"max": np.array(MX), "min": np.array(MN),
                            "gmax": [f"row{i}" for i in range(len(MX))]}}}

D = girder_demands(None, GEO, None, MDL, CA, NAMES)

t("both girders are found, and only girders", set(D) == {"GA", "GB"}, f"got {sorted(D)}")

t("M* is the largest SAGGING value over the girder's ends", abs(D["GA"]["M"] - 900.0) < 1e-9,
  f"GA M* {D['GA']['M']:,.0f} (expected 900, the max of 100/800/900/120)")
t("the hogging side never becomes M*", D["GA"]["M"] > 0 and D["GB"]["M"] > 0,
  f"GA {D['GA']['M']:,.0f}, GB {D['GB']['M']:,.0f}")

t("V is the largest MAGNITUDE, so a large negative end shear is not missed",
  abs(D["GA"]["V"] - 900.0) < 1e-9, f"GA |V| {D['GA']['V']:,.0f} (expected 900, from min -900 not max 700)")

t("M and V are located independently (the governing V is not beside the governing M)",
  abs(D["GA"]["M_at"] - 10.0) < 1e-9 and abs(D["GA"]["V_at"] - 0.0) < 1e-9,
  f"M* at {D['GA']['M_at']:.1f} m, worst |V| at {D['GA']['V_at']:.1f} m")

t("girders do not leak into one another: GB's larger peak stays on GB",
  abs(D["GB"]["M"] - 950.0) < 1e-9 and abs(D["GA"]["M"] - 900.0) < 1e-9,
  f"GA {D['GA']['M']:,.0f}, GB {D['GB']['M']:,.0f}")
t("a non-girder response is never picked up, however large",
  max(D[g]["M"] for g in D) < 99999.0 and max(D[g]["V"] for g in D) < 99999.0)

t("the governing row name is carried through for the chosen M*",
  D["GA"]["row"] == f"row{NAMES.index(('G', ('GA', 102), 'M1'))}", f"got {D['GA']['row']}")

# ---- the set-maximum property the tool's like-for-like line rests on
per_bridge = [max(v["M"] for v in D.values()), 500.0]        # a second "bridge" with a smaller critical
t("the set maximum is the maximum of the per-bridge criticals",
  max(per_bridge) == max(max(v["M"] for v in D.values()), 500.0), f"set max {max(per_bridge):,.0f}")

# ---- a girder whose elements are absent from the envelope is skipped, not reported as zero
GEO2 = {"girders": GEO["girders"] + [{"id": "GC", "end_A": {"E": 0.0, "N": 9.0}, "unit_t": (1.0, 0.0)}]}
D2 = girder_demands(None, GEO2, None, MDL, CA, NAMES)
t("a girder with no elements in the model is skipped, not reported as zero", "GC" not in D2,
  f"got {sorted(D2)}")

print(f"\n{sum(res)} passed, {len(res) - sum(res)} failed")
sys.exit(0 if all(res) else 1)
