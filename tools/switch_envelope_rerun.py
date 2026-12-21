#!/usr/bin/env python3
"""A20 caveat: the FULL envelope re-run with the A04 / A20 switches on.

    python3 tools/switch_envelope_rerun.py projects/B12461-S1/B12461-S1.bridge.0.2.json 42-S1-05 \
            --report-M 15089 --report-V 1923.8

Why this exists. ADR-091 measured the engineer's load basis by evaluating ONE combination row per step on the
platform's own primitives, and recorded a caveat: the ladder asks what his basis gives at the response the
PLATFORM's envelope governs, and under his factors a DIFFERENT row could govern. ADR-089 carries the same caveat
for the haunch switch. That caveat is what this tool removes, by doing the thing the ladder could not: generating
and evaluating the whole combination set twice, once with both switches off and once with both on.

What it changes, and what it does not. The two switches are set IN MEMORY on a copy of the description -
`analysis.haunch_as_dead_load` and `analysis.barrier_as_dead_load` - so no project file is touched and no switch
is turned on anywhere. Everything else is the platform as it stands: the same generator, the same primitives, the
same envelope. It does NOT make the platform agree with the engineer; the switches only move two permanent items
to the dead-load factor, which is part of his basis, not all of it (his HLP400-alone live model is not a switch
and is not applied here).

What it reports: the governing ULS row and the value at the girder's critical M and V responses, switches off and
on, and whether the GOVERNING ROW CHANGED. A changed row is the thing the caveat warned about; an unchanged row
means the ladder's arithmetic stands as the full-envelope answer.

Nothing is adopted, no description is written, no platform result moves. Standards entries stay
code-extracted-unverified.
"""
import argparse
import copy
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)


def run_one(doc, std, label):
    from pdf2bim.geometry.bridge import build_geometry
    from pdf2bim.sections.girder import build_sections
    from pdf2bim.model.substructure import build_integrated
    from pdf2bim.model.combinations import combined_actions
    geo = build_geometry(doc, allow_proposed=True)
    S = build_sections(doc, geo, allow_proposed=True)
    mdl = build_integrated(doc, geo, S, std, allow_proposed=True)
    CA = combined_actions(doc, geo, S, mdl, std, allow_proposed=True)
    print(f"   {label}: {CA['envelopes']['ULS']['n']} ULS rows evaluated", flush=True)
    return geo, S, mdl, CA


def at_girder(CA, mdl, geo, girder):
    """(M, its chainage and governing row), (|V|, its chainage and governing row) for the girder."""
    from pdf2bim.design.girder_design import _element_ends
    E = CA["envelopes"]["ULS"]
    ix = {n: i for i, n in enumerate(CA["names"])}
    bm = bv = None
    for ch, _i, el, end in _element_ends(CA, mdl, geo, girder):
        im = ix.get(("G", el, f"M{end}"))
        if im is not None:
            v = float(E["max"][im])
            if bm is None or v > bm[0]:
                bm = (v, ch, E["gmax"][im])
        iv = ix.get(("G", el, f"V{end}"))
        if iv is not None:
            hi, lo = float(E["max"][iv]), float(E["min"][iv])
            v, row = (hi, E["gmax"][iv]) if abs(hi) >= abs(lo) else (lo, E["gmin"][iv])
            if bv is None or abs(v) > abs(bv[0]):
                bv = (v, ch, row)
    return bm, bv


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("description")
    ap.add_argument("girder")
    ap.add_argument("--report-M", type=float, default=None)
    ap.add_argument("--report-V", type=float, default=None)
    a = ap.parse_args()
    from standards.accessor import Standards
    std = Standards()
    p_ = a.description if os.path.isabs(a.description) else os.path.join(ROOT, a.description)
    base = json.load(open(p_))

    on = copy.deepcopy(base)
    an = on.setdefault("analysis", {})
    for k in ("haunch_as_dead_load", "barrier_as_dead_load"):
        an[k] = {"value": True, "tag": "Model", "status": "accepted",
                 "note": "A20 full-envelope what-if, in memory only; not written to any project"}

    print(f"description : {a.description}\ngirder      : {a.girder}")
    print("running the full combination set twice (this is the slow part)", flush=True)
    g0, S0, m0, C0 = run_one(base, std, "switches OFF")
    g1, S1, m1, C1 = run_one(on, std, "switches ON ")

    M0, V0 = at_girder(C0, m0, g0, a.girder)
    M1, V1 = at_girder(C1, m1, g1, a.girder)

    print()
    for lab, q0, q1, rep, unit in (("SAGGING M*", M0, M1, a.report_M, "kNm"),
                                   ("SHEAR V*", V0, V1, a.report_V, "kN")):
        print(f"{lab} on {a.girder}")
        print(f"   {'':14s} {'value':>12s} {'at (m)':>8s}   governing row")
        print(f"   {'switches OFF':14s} {q0[0]:12,.1f} {q0[1]:8.2f}   {q0[2]}")
        print(f"   {'switches ON':14s} {q1[0]:12,.1f} {q1[1]:8.2f}   {q1[2]}")
        print(f"   change: {q1[0] - q0[0]:+,.1f} {unit} ({100 * (abs(q1[0]) / abs(q0[0]) - 1):+.2f} %)")
        same = q0[2] == q1[2]
        print(f"   GOVERNING ROW {'UNCHANGED' if same else 'CHANGED'}"
              + ("" if same else "  <- this is what the ADR-091 caveat warned about"))
        if rep:
            print(f"   vs his {rep:,.1f} {unit}: off {100 * (abs(q0[0]) / abs(rep) - 1):+.1f} %, "
                  f"on {100 * (abs(q1[0]) / abs(rep) - 1):+.1f} %")
        print()

    rows_same = M0[2] == M1[2] and V0[2] == V1[2]
    print("VERDICT: " + ("the governing rows are unchanged with both switches on, so the ADR-091 ladder's "
                         "arithmetic stands as the full-envelope answer and that caveat is discharged."
                         if rows_same else
                         "at least one governing row CHANGES with the switches on, so the ladder's single-row "
                         "arithmetic is NOT the full-envelope answer; the figures above supersede it."))
    print("\nBoth switches were set in memory on a copy of the description. No project file is touched, no switch "
          "is on anywhere, and no platform result moves. The switches carry only two permanent items to the "
          "dead-load factor - they are part of the engineer's basis, not all of it, and his HLP400-alone live "
          "model is not applied here. Standards entries remain code-extracted-unverified.")


if __name__ == "__main__":
    main()
