#!/usr/bin/env python3
"""A23: which traffic model, and how many loaded lanes, drive a pier pile's axial force?

    python3 tools/pier_pile_traffic.py projects/B12459-S1/B12459-S1.bridge.0.2.json P2-04

A11 showed the pier pile difference against drawing 0201 table 1 is entirely in the live-load part: at SB41 WB
P2-04 the permanent load is 18 % BELOW the drawing's SLS value while the platform's SLS envelope is about 50 %
above it. This tool says what the live part is made of, so the remaining difference can be put to the designer as
one precise question instead of a range.

For the named pile it reports, at the pile HEAD (characteristic, DLA and lane factors in, no load factor):

  - the envelope of each traffic model switched on in the description (M1600, S1600, HLP400 …);
  - for the lane models, the build-up lane by lane: the effect of the worst single lane, then the worst two with the
    accompanying factor on the second, and so on to the full number of lanes the platform takes. That is the number
    to put beside "how many lanes does your model load here".

Every factor comes from the standards data, which is still code-extracted-unverified. Nothing is tuned and no
platform number changes.
"""
import argparse
import json
import os
import sys

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)


def head_row(RS, mdl, pile_id):
    """Index in RS.names of the axial force at the HEAD of `pile_id` (topmost element, end 1)."""
    m = mdl["model"]
    best, best_z = None, None
    for i, n in enumerate(RS.names):
        if n[0] != "P" or not isinstance(n[1], tuple) or n[1][0] != pile_id or n[2] != "N1":
            continue
        bm = m.beams[n[1][1]]
        z = max(float(m.nodes[bm["n1"]][2]), float(m.nodes[bm["n2"]][2]))
        if best_z is None or z > best_z:
            best, best_z = i, z
    if best is None:
        raise SystemExit(f"pile {pile_id} not in this model")
    return best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("description")
    ap.add_argument("pile")
    ap.add_argument("--dc", type=float, default=0.25)
    a = ap.parse_args()

    from pdf2bim.geometry.bridge import build_geometry
    from pdf2bim.sections.girder import build_sections
    from pdf2bim.model.substructure import build_integrated
    from pdf2bim.model.responses import ResponseSet
    from pdf2bim.model.traffic import traffic_envelope, Influence, lane_effect, combine_lanes
    from standards.accessor import Standards

    std = Standards()
    p = a.description if os.path.isabs(a.description) else os.path.join(ROOT, a.description)
    doc = json.load(open(p))
    geo = build_geometry(doc, allow_proposed=True)
    S = build_sections(doc, geo, allow_proposed=True)
    mdl = build_integrated(doc, geo, S, std, allow_proposed=True)
    RS = ResponseSet(mdl)
    row = head_row(RS, mdl, a.pile)

    inf = Influence(mdl, responses=RS)
    T = traffic_envelope(doc, geo, mdl, std, allow_proposed=True, dc=a.dc, inf=inf)

    print(f"description : {a.description}")
    print(f"pile        : {a.pile} (head element, axial, characteristic)")
    print(f"carriageway : {T['carriageways']}, lane width {T['lane_width']}, "
          f"{T['lanes']} design lanes, accompanying factors {T['lane_factors']}")
    print(f"layouts     : {len(T['layouts'])} ({T['layout_mode']})\n")

    print(f"{'traffic model':34s}{'pile head N (kN)':>18s}")
    print("-" * 54)
    for mn, e in T["env"].items():
        print(f"{mn:34s}{float(e['max'][row]):18,.1f}")
    print("-" * 54)

    # lane build-up for the lane models: worst single lane, worst two with the factors, ...
    lf = T["lane_factors"]
    W = T["lane_width"]
    grid = T["grid"]
    lane_models = [mn for mn in T["env"] if mn in T["vehicles"] and not mn.startswith("HLP") and mn != "HLP"]
    for mn in lane_models:
        print(f"\nlane build-up, {mn} (each step adds the next worst lane, with its accompanying factor):")
        best = None
        for Lay in T["layouts"]:
            eff = [lane_effect(inf, grid, a.dc, T["vehicles"][mn], x, W, True, True, False) for x in Lay]
            P = np.sort(np.array([e[0] for e in eff]), axis=0)[::-1]
            vals = []
            for k in range(1, len(eff) + 1):
                fac = np.array([lf[min(i, len(lf) - 1)] for i in range(k)])[:, None]
                vals.append(float((fac * np.where(P[:k] > 0, P[:k], 0)).sum(0)[row]))
            if best is None or vals[-1] > best[-1]:
                best = vals
        for k, v in enumerate(best, 1):
            extra = f"   (+{v - best[k - 2]:,.0f})" if k > 1 else ""
            print(f"   {k} lane{'s' if k > 1 else ' '}: {v:10,.1f} kN{extra}")
        print(f"   the platform reports the {len(best)}-lane value; a model loading 2 lanes would give "
              f"{best[1]:,.0f} kN, {100 * best[1] / best[-1]:.0f} % of it")

    print("\nCharacteristic values: multiply by the SLS / ULS traffic factor for a combination. Lane factors and "
          "vehicle definitions come from the standards data (code-extracted-unverified). No platform number changed.")


if __name__ == "__main__":
    main()
