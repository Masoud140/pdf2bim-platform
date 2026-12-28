#!/usr/bin/env python3
"""T26 — what the proposed `edge_flange_setback` is worth to an EDGE girder's composite section (ADR-120).

    python3 tools/edge_flange_sensitivity.py projects/B12461-S1/B12461-S1.bridge.0.2.json --girder 42-S1-05
    python3 tools/edge_flange_sensitivity.py --setbacks 0 40 100 DESCRIPTION

Why. `superstructure.edge_flange_setback` is **Missing-Flagged on every benchmarked bridge** and each description
carries a **proposed, AI-authored, unapproved D-1 override of 40 mm** (tag Assumed). The geometry cannot be built
without it at all: with `allow_proposed=False` `build_geometry` raises
`superstructure.edge_flange_setback: value missing`. So every benchmarked run necessarily used the 40 mm, and an
edge girder's outer flange — hence its composite section and its φMu — rests on it.

That matters because **four of the six benchmarked girder capacity rows are the edge girder of their bridge**
(41B-S1-09, 41A-S3-04, 42-S1-05 and SB02's G02-02 by position). This tool measures how much the assumption is
worth, as a BAND, on the pattern of A09 and A14: each value is varied at source, nothing is adopted, and the
description on disk is never touched.

It reports, per setback, the edge girder's mid-span outer deck half-width and the composite section properties the
capacity depends on. **It changes no description, adopts no value and states no capacity** — a band is evidence
about an assumption, not a replacement for the missing dimension, which only the drawings can give.
"""
import argparse
import copy
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)

from pdf2bim.geometry.bridge import build_geometry  # noqa: E402
from pdf2bim.sections.girder import build_sections  # noqa: E402


def with_setback(doc, mm):
    """A copy of `doc` whose edge_flange_setback proposal is `mm`. The file on disk is never touched."""
    d = copy.deepcopy(doc)
    rec = (d.get("superstructure") or {}).get("edge_flange_setback")
    if rec is None:
        raise SystemExit("this description has no superstructure.edge_flange_setback record at all")
    ovs = rec.get("overrides") or []
    prop = [o for o in ovs if o.get("approval", {}).get("status") == "proposed"]
    if not prop:
        raise SystemExit("this description carries no PROPOSED override for edge_flange_setback, so there is "
                         "nothing to vary — check whether the value is Direct, in which case this tool does not "
                         "apply")
    prop[-1]["value"] = mm
    return d


def midspan(entry):
    st = entry.get("stations") or []
    return min(st, key=lambda r: abs(float(r["t"]) - 0.5)) if st else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("description")
    ap.add_argument("--girder", default=None, help="the edge girder to report; default the last in the line-up")
    ap.add_argument("--setbacks", type=float, nargs="+", default=[0.0, 40.0, 100.0],
                    help="setbacks to vary over, mm (default 0 / 40 / 100 around the proposed 40)")
    a = ap.parse_args()

    path = a.description if os.path.isabs(a.description) else os.path.join(ROOT, a.description)
    doc = json.load(open(path))
    proposed = None
    for o in ((doc.get("superstructure") or {}).get("edge_flange_setback") or {}).get("overrides") or []:
        if o.get("approval", {}).get("status") == "proposed":
            proposed = o

    print(f"\nEDGE FLANGE SETBACK — what the proposal is worth   ({os.path.relpath(path, ROOT)})\n")
    if proposed:
        print(f"   the description's record : tag "
              f"{((doc['superstructure']['edge_flange_setback']).get('tag'))}, value "
              f"{((doc['superstructure']['edge_flange_setback']).get('value'))}")
        print(f"   the proposed override    : {proposed['value']} mm, tag {proposed.get('tag')}, decision "
              f"{proposed.get('decision')}, author {proposed.get('author')}, "
              f"approval {proposed.get('approval', {}).get('status')}")
        print(f"   its stated reason        : {proposed.get('reason', '')[:140]}")
    print("\n   The geometry CANNOT be built without it: with allow_proposed=False build_geometry raises on this\n"
          "   field, so every benchmarked run used the proposed value. Nothing below is adopted.\n")

    rows = []
    for mm in a.setbacks:
        d = with_setback(doc, mm)
        geo = build_geometry(d, allow_proposed=True)
        S = build_sections(d, geo, allow_proposed=True)
        gs = S.get("girders") or {}
        gid = a.girder or (list(gs)[-1] if gs else None)
        if gid not in gs:
            raise SystemExit(f"girder {gid!r} is not in the built sections ({', '.join(gs)})")
        m = midspan(gs[gid])
        if m is None:
            raise SystemExit(f"girder {gid!r} has no stations in the built sections")
        comp = m.get("composite") or {}
        # Zb is not stored: it is Ix / yc, the soffit section modulus the SLS stress reads. Computed here from
        # the two properties that ARE stored, so no property is invented.
        Ix, yc = comp.get("Ix"), comp.get("yc")
        rows.append({"setback_mm": mm, "girder": gid, "t": m.get("t"),
                     "w_left": m.get("w_left"), "w_right": m.get("w_right"),
                     "A": comp.get("A_transformed"), "I": Ix, "yb": yc,
                     "Zb": (Ix / yc if (Ix is not None and yc) else None)})

    keys = [("w_left", "w_left mm"), ("w_right", "w_right mm"), ("A", "A_tr mm2"), ("I", "Ix mm4"),
            ("yb", "yc mm"), ("Zb", "Zb = Ix/yc mm3")]
    print(f"   girder {rows[0]['girder']}, mid-span (t = {rows[0]['t']})\n")
    print("   setback  " + "".join(f"{lab:>18}" for _, lab in keys))
    for r in rows:
        print(f"   {r['setback_mm']:6.0f}   " + "".join(
            f"{(f'{r[k]:,.0f}' if isinstance(r[k], (int, float)) else '—'):>18}" for k, _ in keys))

    base = next((r for r in rows if abs(r["setback_mm"] - (proposed["value"] if proposed else 40)) < 1e-9), rows[0])
    print(f"\n   against the proposed {base['setback_mm']:.0f} mm:\n")
    print("   setback  " + "".join(f"{lab:>18}" for _, lab in keys))
    for r in rows:
        cells = []
        for k, _ in keys:
            if isinstance(r[k], (int, float)) and isinstance(base[k], (int, float)) and base[k]:
                cells.append(f"{100.0 * (r[k] - base[k]) / base[k]:+.3f} %")
            else:
                cells.append("—")
        print(f"   {r['setback_mm']:6.0f}   " + "".join(f"{c:>18}" for c in cells))

    print("\n   NOTHING IS ADOPTED and no description is written. A band is evidence about an assumption, not a\n"
          "   replacement for the missing dimension — only the girder drawings can give that. Zb is the property\n"
          "   the SLS soffit stress reads and the composite flange width is what the ULS compression block uses,\n"
          "   so those two columns are the ones a capacity or stress row would move with.")


if __name__ == "__main__":
    main()
