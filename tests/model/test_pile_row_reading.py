#!/usr/bin/env python3
"""`tools/pile_row_reading.py` — which reading a comparison row may use (ADR-100, T20).

One job: the selection a comparison row makes between the platform's two pile axial readings. It is a separate
module with its own test because the selection is where ADR-100's defect lived, and a selection no test asserts
is exactly the shape of defect the P9.1 seeded-defect run showed the suite does not catch.

  1. The HEAD reading is what a row against drawing 0201 table 1 gets, because that is where the drawing's value
     is stated (ADR-094).
  2. A run with no head reading gets a REFUSAL, not the whole-pile figure. The fallback is larger, reads better
     against the benchmark, and is wrong.
  3. The whole-pile reading is still reachable, explicitly and by name, because it is the right answer to other
     questions — it just may not stand in for the head one.
  4. The worst pile of a group is chosen on the same reading the row will print, so the governing pile and the
     printed figure cannot come from two different definitions.
"""
import os
import sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)
sys.path.insert(0, os.path.join(R, "tools"))

from pile_row_reading import HEAD, NoHeadReading, WHOLE, has_head, pile_row_N, worst_pile

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


def entry(head=2868.0, whole=3175.0, with_head=True):
    N = {"max": whole, "gmax": "SLS-S-0091"}
    if with_head:
        N.update({"head_max": head, "head_gmax": "SLS-S-0229", "head_z": 2.1, "head_element": 10})
    return {"SLS": {"N": N}, "ULS": {"N": dict(N)}}


v, gov = pile_row_N(entry(), "SLS")
t("a row gets the HEAD reading by default", v == 2868.0, f"{v:,.0f} kN")
t("and the governing row that goes with it, not the whole-pile one", gov == "SLS-S-0229")
t("the whole-pile reading is reachable explicitly, by name",
  pile_row_N(entry(), "SLS", WHOLE) == (3175.0, "SLS-S-0091"))
t("the two readings differ by the shaft's own weight on the ADR-100 datum",
  abs((pile_row_N(entry(), "SLS", WHOLE)[0] - pile_row_N(entry(), "SLS", HEAD)[0]) - 307.0) < 1.0)

# The refusal, which is the whole point.
try:
    pile_row_N(entry(with_head=False), "SLS")
    t("a run with no head reading REFUSES rather than falling back", False, "returned a figure instead")
except NoHeadReading as exc:
    t("a run with no head reading REFUSES rather than falling back", True)
    t("and the refusal says what to do about it, not just that it failed",
      "pile_head_reissue" in str(exc) and "head" in str(exc))
t("the whole-pile reading is still available on such a run, asked for by name",
  pile_row_N(entry(with_head=False), "SLS", WHOLE)[0] == 3175.0)
t("has_head reports the state without raising",
  has_head(entry(), "SLS") and not has_head(entry(with_head=False), "SLS"))
t("a head_max of None counts as absent, not as zero",
  not has_head({"SLS": {"N": {"max": 1.0, "head_max": None}}}, "SLS"))

# The group choice must be made on the reading the row prints, or the governing pile and the figure disagree.
group = {"A-01": entry(head=2868.0, whole=3175.0),
         "A-02": entry(head=2837.0, whole=3300.0),      # larger whole-pile, SMALLER head
         "A-03": entry(head=2900.0, whole=3100.0)}      # largest head, smallest whole-pile
t("the worst pile on the HEAD reading is the one with the largest head figure",
  worst_pile(group, "SLS")[0] == "A-03", f"{worst_pile(group, 'SLS')}")
t("and it is NOT the pile with the largest whole-pile figure — the fixture proves the two choices differ",
  worst_pile(group, "SLS", WHOLE)[0] == "A-02")
t("the value returned for the group is the head value of the pile it named",
  abs(worst_pile(group, "SLS")[1] - 2900.0) < 1e-9)

# One pile missing the head reading must not be skipped over into a quietly smaller group maximum.
mixed = dict(group, **{"A-04": entry(head=9999.0, whole=9999.0, with_head=False)})
try:
    worst_pile(mixed, "SLS")
    t("a group where one pile has no head reading refuses rather than reporting the rest", False)
except NoHeadReading:
    t("a group where one pile has no head reading refuses rather than reporting the rest", True)

try:
    pile_row_N(entry(), "SLS", "toe")
    t("an unknown reading name is rejected", False, "returned instead of raising")
except ValueError:
    t("an unknown reading name is rejected", True)

# --- the repository-level guard ----------------------------------------------------------------------------
# ADR-100's defect was not in any function: it was in which reading five report writers SELECTED, and a selection
# nobody asserts is exactly what the P9.1 seeded-defect run showed a green suite does not catch. So the guard is
# on the writers themselves. A writer that reaches into `["N"]["max"]` for a pile row has gone round this module.
import glob

writers = sorted(glob.glob(os.path.join(R, "projects", "*", "compare_report.py")))
t("every comparison-report writer in the repository was found", len(writers) >= 5, f"{len(writers)} writers")
offenders = []
for w in writers:
    src = open(w).read()
    if '["N"]["max"]' in src:
        offenders.append(os.path.relpath(w, R))
t("no comparison-report writer reads the whole-pile maximum directly for a pile row",
  not offenders, ", ".join(offenders) if offenders else "none")
unrouted = [os.path.relpath(w, R) for w in writers
            if "pile_row_reading" not in open(w).read() and '"piles"' in open(w).read()]
t("every writer that reads pile actions goes through the shared, tested selection",
  not unrouted, ", ".join(unrouted) if unrouted else "none")

print(f"\n{sum(res)}/{len(res)} passed")
sys.exit(0 if all(res) else 1)
