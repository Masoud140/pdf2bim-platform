#!/usr/bin/env python3
"""T28 — `tools/stack_arithmetic_check.py`: the pier-stack arithmetic the reports state (ADR-121).

The pier stack was added to every pier pile row (A12) and moved every one of them FURTHER from drawing 0201, so
a slip in its arithmetic would have been read as an engineering finding rather than a mistake. Nothing had ever
re-done it.

What is pinned, with no bridge built:

  1. The box volume, and the column volume where a row states columns — a row with columns whose columns were
     ignored would read low, which is the flattering direction against an over-reading benchmark.
  2. The division: the stated total over the stated pile count against the stated per-pile figure.
  3. **It catches a planted slip.** A wrong density, a wrong division and a wrong pile count are each seeded and
     each must be reported as INCONSISTENT — a checker that only ever says "consistent" is worth nothing.
  4. It refuses rather than assuming where the description carries no concrete density.

Real figures: the three SB41 EB piers in `projects/B12460/model/COMPARISON_REPORT.md`.
"""
import math
import os
import sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)
sys.path.insert(0, os.path.join(R, "tools"))

from stack_arithmetic_check import check, density, harvest

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


def rec(total=2286.0, per=762.0, piles=3, box=(1.650, 10.700, 5.178), columns=None):
    return {"report": "x", "line": 1, "pier": "P1", "item": "P1 blade wall", "box_m": box,
            "columns": columns, "stated_total_kN": total, "stated_per_pile_kN": per, "stated_piles": piles}


# 1 — the real SB41 EB P1 blade wall.
o = check(rec(), 25.0)
t("the box volume is the row's own three dimensions multiplied",
  abs(o["volume_m3"] - 1.650 * 10.700 * 5.178) < 1e-9, f"{o['volume_m3']:.3f} m3")
t("P1's stated 2,286 kN is reproduced from its own dimensions and the description's density",
  o["total_check"] == "consistent", f"{o['computed_total_kN']:,.1f} kN against 2,286")
t("and the division is reproduced too: 2,286 / 3 against the stated 762",
  o["per_pile_check"] == "consistent", f"{o['computed_per_pile_kN']:,.1f}")

# 2 — P3's columns must be counted. Ignoring them reads LOW, the flattering direction.
p3 = check(rec(total=941.0, per=314.0, piles=3, box=(1.650, 1.200, 13.220), columns=(2, 1.200, 5.072)), 25.0)
t("a row stating columns has them counted, and P3's stated 941 kN is reproduced",
  p3["total_check"] == "consistent", f"{p3['computed_total_kN']:,.1f} kN against 941")
t("the column volume is 2 x pi/4 D^2 h and is a real part of the total",
  abs(p3["volume_columns_m3"] - 2 * math.pi / 4 * 1.2 ** 2 * 5.072) < 1e-9
  and p3["volume_columns_m3"] > 0.25 * p3["volume_box_m3"], f"{p3['volume_columns_m3']:.3f} m3")
t("ignoring the columns would read LOW — the direction that flatters a row already over-reading its benchmark",
  check(rec(total=941.0, per=314.0, box=(1.650, 1.200, 13.220)), 25.0)["computed_total_kN"] < 941.0)

# 3 — THE SEEDED SLIPS. A check that only ever agrees is worth nothing.
t("a WRONG DENSITY is caught", check(rec(), 24.0)["total_check"].startswith("INCONSISTENT"),
  check(rec(), 24.0)["total_check"])
t("a WRONG DIVISION is caught — the stated per-pile figure not matching the stated total over the count",
  check(rec(per=800.0), 25.0)["per_pile_check"].startswith("INCONSISTENT"))
t("a WRONG PILE COUNT is caught by the same division",
  check(rec(piles=4), 25.0)["per_pile_check"].startswith("INCONSISTENT"))
t("a transcribed total that is out by more than a kilonewton is caught",
  check(rec(total=2300.0), 25.0)["total_check"].startswith("INCONSISTENT"))
t("and rounding of under a kilonewton is NOT called a finding",
  check(rec(total=2285.0), 25.0)["total_check"] == "consistent")

# 4 — no density, no figure.
t("with no concrete density the check refuses rather than assuming one",
  check(rec(), None)["computed_total_kN"] is None
  and "nothing is substituted" in check(rec(), None)["total_check"])

# 5 — the density really is read from the description's own schedule.
doc = {"materials": {"concrete": {"rows": [{"cells": {"element": "deck", "density": 24.0}},
                                           {"cells": {"element": "piers", "density": 25.0}}]}}}
g, el = density(doc)
t("the density is taken from the substructure row of the schedule, not the first row",
  g == 25.0 and "pier" in el, f"{g} from {el!r}")
t("a schedule with no density at all gives none", density({"materials": {"concrete": {"rows": []}}})[0] is None)

# 6 — the real report parses.
real = os.path.join(R, "projects", "B12460", "model", "COMPARISON_REPORT.md")
if os.path.exists(real):
    h = harvest(real)
    t("the three SB41 EB pier rows are harvested from the committed report", len(h) == 3, f"{len(h)} rows")
    t("and every one of them carries a stated total, a per-pile figure and a pile count",
      all(r["stated_total_kN"] and r["stated_per_pile_kN"] and r["stated_piles"] for r in h))

print(f"\n{sum(res)}/{len(res)} passed")
sys.exit(0 if all(res) else 1)
