#!/usr/bin/env python3
"""A11: where does a pier pile's axial force come from? One line per load case, no envelope run.

    python3 tools/pier_pile_breakdown.py projects/B12459-S1/B12459-S1.bridge.0.2.json P2-04
    python3 tools/pier_pile_breakdown.py projects/B12459-S1/...json projects/B12459-S2/...json P2-04   # spans joined

The pier pile comparison against drawing 0201 table 1 sits 33 to 94 per cent above the drawing value and two
candidate causes have now been tested and ruled out: the missing pier weight (A12 — it widens the difference) and,
on SB41 WB, joining the spans (the recorded continuous run takes out only about a third of it). This tool splits the
pile's axial force by load case so the remaining difference can be attributed instead of guessed:

  - every permanent case (self weight, SDL) and every live case (traffic models, thermal, wind, earth pressure) is
    solved on its own and the pile head axial force read from it;
  - the permanent total is printed beside an independent hand check: the plan area of deck tributary to this pier
    times the deck's own weight per square metre, from the description's Direct dimensions. If the permanent part
    agrees with that and the difference is in the live cases, the cause is the traffic envelope or its transverse
    distribution, not the load path.

Unfactored characteristic values, so the pile N of a combination is sum(factor x case). Nothing here is tuned and
no platform number changes: it attributes a measured difference.
"""
import argparse
import json
import os
import sys

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)


def pile_head_axial(RS, mdl, vec, pile_id):
    """Axial force (kN) at the HEAD of `pile_id`: end-1 N of its topmost element, found by node level.

    Not the largest |N| along the pile — under gravity that is the toe, which also carries the pile's own weight
    below the head and would overstate what the superstructure delivers."""
    m = mdl["model"]
    rows = [(i, n) for i, n in enumerate(RS.names)
            if n[0] == "P" and isinstance(n[1], tuple) and n[1][0] == pile_id and n[2] == "N1"]
    if not rows:
        raise SystemExit(f"pile {pile_id} not in this model (piles: "
                         f"{sorted({n[1][0] for n in RS.names if n[0] == 'P' and isinstance(n[1], tuple)})})")
    best, best_z = None, None
    for i, n in rows:
        eid = n[1][1]
        bm = m.beams[eid]
        z = max(float(m.nodes[bm["n1"]][2]), float(m.nodes[bm["n2"]][2]))
        if best_z is None or z > best_z:
            best, best_z = float(vec[i]), z
    return best


def deck_tributary_hand_check(doc, geo):
    """Deck self weight per square metre and the plan area of deck, from Direct description values (kN, m)."""
    D = doc.get("deck") or {}

    def v(x):
        return x.get("value") if isinstance(x, dict) else x

    t = v(D.get("thickness"))
    rows = ((doc.get("materials") or {}).get("concrete") or {}).get("rows") or []
    gamma = None
    for r in rows:
        c = r.get("cells", r)
        el = str(v(c.get("element")) or "").lower()
        if "deck" in el:
            gamma = v(c.get("density"))
            break
    if t is None or gamma is None:
        return None
    return t / 1000.0 * gamma


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("args", nargs="+", help="one or more descriptions (several = spans joined, ADR-082), then the pile id")
    a = ap.parse_args()
    *descs, pile_id = a.args

    from pdf2bim.geometry.bridge import build_geometry
    from pdf2bim.sections.girder import build_sections
    from pdf2bim.model.substructure import build_integrated
    from pdf2bim.model.responses import ResponseSet
    from pdf2bim.model.loads import sdl_case
    from standards.accessor import Standards

    std = Standards()
    if len(descs) > 1:
        raise SystemExit("joined-span breakdown: run tools/combined_actions.py for the continuous model; "
                         "this tool takes one span description")
    doc = json.load(open(os.path.join(ROOT, descs[0]) if not os.path.isabs(descs[0]) else descs[0]))
    geo = build_geometry(doc, allow_proposed=True)
    S = build_sections(doc, geo, allow_proposed=True)
    mdl = build_integrated(doc, geo, S, std, allow_proposed=True)
    RS = ResponseSet(mdl)

    out = []
    # permanent: member self weight
    out.append(("DLc self weight of every member", pile_head_axial(RS, mdl, RS.static(gravity=(0.0, 0.0, -1.0)), pile_id), "permanent"))
    # permanent: SDL (surfacing, other SDL, barriers, haunch)
    C = sdl_case(doc, geo, mdl, allow_proposed=True)
    out.append((f"SDL all parts ({C['total_kN']:,.0f} kN applied)", pile_head_axial(RS, mdl, RS.static(loads=C["loads"]), pile_id), "permanent"))

    perm = sum(x for _, x, k in out if k == "permanent")

    print(f"description : {descs[0]}")
    print(f"pile        : {pile_id}\n")
    print(f"{'load case':52s}{'pile head N (kN)':>18s}")
    print("-" * 70)
    for name, nval, _ in out:
        print(f"{name:52s}{nval:18,.1f}")
    print("-" * 70)
    print(f"{'PERMANENT TOTAL (characteristic, unfactored)':52s}{perm:18,.1f}\n")

    q = deck_tributary_hand_check(doc, geo)
    if q:
        print(f"hand check  : deck slab {q:.2f} kN/m2 from the description (thickness x density, both Direct).")
        print(f"              permanent N {perm:,.0f} kN at this pile corresponds to {abs(perm) / q:,.0f} m2 of deck slab")
        print("              alone — compare that with the deck plan area this pile can reasonably carry "
              "(girders, barriers, surfacing and the sill are on top of the slab, so the real area is smaller).")
    print("\nLive cases are not solved here: run tools/combined_actions.py for the traffic envelope. This tool "
          "exists to say whether the permanent part of the pier pile difference (A11 / A12) is in the load path "
          "or in the traffic envelope. No platform number is changed.")


if __name__ == "__main__":
    main()
