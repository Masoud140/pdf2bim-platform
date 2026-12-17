#!/usr/bin/env python3
"""A04: how much of a girder's ULS sagging moment is the haunch load factor worth?

    python3 tools/haunch_factor_shift.py projects/B12461-S1/B12461-S1.bridge.0.2.json 42-S1-05 --mstar 16270 --report 15089

The platform carries the haunch concrete as permanent SDL, factored 2.0 (ADR-054). The design reports appear to carry
it with the dead load at 1.2. `analysis.haunch_as_dead_load` (default off) switches the platform to the second
reading. The full effect of the switch is one envelope re-run, which takes tens of minutes per bridge; this tool
gives the exact arithmetic for the sagging mid-span station without re-running anything:

    the haunch is a permanent load, present in every ULS combination, so moving it from factor 2.0 to factor 1.2
    changes that girder's M* by exactly -(2.0 - 1.2) x M_haunch, provided the governing combination does not change.

M_haunch is SOLVED here, not estimated: the haunch-only load case (the same `sdl_case` part the switch uses) is put
on the integrated model and the girder's moment read at mid-span. The ULS factors are read from the standards data,
not written in, so a change there flows through.

Prints the shift and, with --mstar / --report, what it does to the comparison. It changes no platform number and
writes nothing: it says how big the definition is worth, for the designer to settle.
"""
import argparse
import json
import os
import sys

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)


def girder_moment_midspan(mdl, geo, RS, vec, girder):
    """Sagging moment (kNm) of `girder` at its mid-chord, interpolated between the element-end responses."""
    gg = next(g for g in geo["girders"] if g["id"] == girder)
    E0 = np.array([gg["end_A"]["E"], gg["end_A"]["N"]])
    u = np.array(gg["unit_t"])
    ix = {n: i for i, n in enumerate(RS.names)}
    m = mdl["model"]
    ends = []
    for x in mdl["members"]:
        if x["role"] != "girder" or x["line"] != girder:
            continue
        for end, nid in ((1, x["n1"]), (2, x["n2"])):
            d = float((np.asarray(m.nodes[nid][:2]) - E0) @ u)
            key = ("G", (girder, x["id"]), f"M{end}")
            if key in ix:
                ends.append((d, ix[key]))
    if not ends:
        raise SystemExit(f"girder {girder} has no girder members in this model")
    ends.sort()
    xm = 0.5 * (ends[0][0] + ends[-1][0])
    lo = max((q for q in ends if q[0] <= xm), key=lambda q: q[0])
    hi = min((q for q in ends if q[0] >= xm), key=lambda q: q[0])
    a, b = float(vec[lo[1]]), float(vec[hi[1]])
    w = 0.0 if hi[0] == lo[0] else (xm - lo[0]) / (hi[0] - lo[0])
    return a + (b - a) * w, xm, ends[-1][0] - ends[0][0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("description")
    ap.add_argument("girder")
    ap.add_argument("--mstar", type=float, default=None, help="the recorded platform ULS sagging M* for this girder (kNm)")
    ap.add_argument("--report", type=float, default=None, help="the design report's M* for this girder (kNm)")
    ap.add_argument("--allow-proposed", action="store_true", default=True)
    a = ap.parse_args()

    from pdf2bim.geometry.bridge import build_geometry
    from pdf2bim.sections.girder import build_sections
    from pdf2bim.model.substructure import build_integrated
    from pdf2bim.model.responses import ResponseSet
    from pdf2bim.model.loads import sdl_case, HAUNCH_DEAD_PART
    from pdf2bim.model.combinations import Register
    from standards.accessor import Standards

    std = Standards()
    doc = json.load(open(os.path.join(ROOT, a.description) if not os.path.isabs(a.description) else a.description))
    geo = build_geometry(doc, allow_proposed=a.allow_proposed)
    S = build_sections(doc, geo, allow_proposed=a.allow_proposed)
    mdl = build_integrated(doc, geo, S, std, allow_proposed=a.allow_proposed)
    RS = ResponseSet(mdl)

    H = sdl_case(doc, geo, mdl, allow_proposed=a.allow_proposed, part=HAUNCH_DEAD_PART, haunch_part=HAUNCH_DEAD_PART)
    if not H["components"]:
        raise SystemExit("this description carries no haunch_concrete: nothing to move")
    vec = RS.static(loads=H["loads"])
    M_h, xm, L = girder_moment_midspan(mdl, geo, RS, vec, a.girder)

    reg = Register(std, on={"DLc", "SDLp"})
    f_sdl = reg.by["SDLp"]["u"]        # ULS adverse factor, from the standards data (AS5100.2:load_factor:SDLp)
    f_dl = reg.by["DLc"]["u"]          #                                            (AS5100.2:load_factor:DLc)

    print(f"description : {a.description}")
    print(f"girder      : {a.girder}, chord {L:.3f} m, mid-chord at {xm:.3f} m from end A")
    print(f"haunch load : {H['total_kN']:,.1f} kN over {len(H['components'])} girder lines "
          f"({', '.join(c['girder'] for c in H['components'])})")
    print(f"M_haunch    : {M_h:,.1f} kNm at mid-span, from the haunch-only case solved on the integrated model")
    if f_sdl is not None and f_dl is not None:
        d = (f_sdl - f_dl) * M_h
        print(f"factors     : SDLp {f_sdl} (ADR-054) vs DLc {f_dl}, from the standards data")
        print(f"SHIFT       : {-d:+,.1f} kNm if the haunch moves to the dead-load case "
              f"(-({f_sdl} - {f_dl}) x {M_h:,.1f})")
        if a.mstar is not None:
            new = a.mstar - d
            print(f"M*          : {a.mstar:,.0f} -> {new:,.0f} kNm")
            if a.report:
                print(f"vs report   : {100 * (a.mstar - a.report) / a.report:+.1f} % -> {100 * (new - a.report) / a.report:+.1f} % "
                      f"(report {a.report:,.0f})")
    else:
        print("factors     : not read from the standards data — run the full combined actions instead")
    print("\nNo platform number is changed by this tool. Which factor applies is the designer's definition (A04).")


if __name__ == "__main__":
    main()
