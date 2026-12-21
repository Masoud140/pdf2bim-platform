#!/usr/bin/env python3
"""A04 / A20: the FULL ULS envelope re-run with the haunch and barrier switches on.

    python3 tools/switches_envelope.py projects/B12461-S1/B12461-S1.bridge.0.2.json 42-S1-05

Why this exists. ADR-089 and ADR-099 both carry the same caveat: the measured effect of moving the haunch (and
then the barriers) to the dead-load factor was taken from a SINGLE combination row, on the assumption that the
governing ULS row does not change when a permanent factor drops. That assumption is reasonable for a load present
in every combination, but it had never been confirmed, and the confirmation is a full envelope re-run - tens of
minutes per bridge - which is why it was left undone.

This tool does it. It runs the complete `combined_actions` TWICE from the same code state:

  BASE      the description exactly as it is (both switches off - every project's state today)
  SWITCHED  the same description with `analysis.haunch_as_dead_load` and `analysis.barrier_as_dead_load` both
            true, set IN MEMORY only

and then, for the named girder, reports the governing row and the envelope value at the response each run governs
at. Three things are checked, and the third is the point:

  1. how much the switches move M* and V* over the whole envelope, not one row;
  2. whether the GOVERNING ROW changes - if it does, the single-row ladder was measuring the wrong row;
  3. whether the response that governs moves to a different element end.

Nothing is written. The description on disk is not touched, no switch is turned on in any project, and no
platform result is replaced: this measures whether a recorded caveat matters. Standards entries remain
code-extracted-unverified.
"""
import argparse
import copy
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)


def run_case(doc, girder, std, label):
    from pdf2bim.geometry.bridge import build_geometry
    from pdf2bim.sections.girder import build_sections
    from pdf2bim.model.substructure import build_integrated
    from pdf2bim.model.combinations import combined_actions
    from pdf2bim.design.girder_design import _element_ends
    geo = build_geometry(doc, allow_proposed=True)
    S = build_sections(doc, geo, allow_proposed=True)
    mdl = build_integrated(doc, geo, S, std, allow_proposed=True)
    CA = combined_actions(doc, geo, S, mdl, std, allow_proposed=True)
    names = CA["names"]
    ix = {n: i for i, n in enumerate(names)}
    E = CA["envelopes"]["ULS"]
    ends = _element_ends(CA, mdl, geo, girder)
    out = {}
    for kind in ("M", "V"):
        best = None
        for ch, _i, el, end in ends:
            i = ix.get(("G", el, f"{'M' if kind == 'M' else 'V'}{end}"))
            if i is None:
                continue
            v = float(E["max"][i]) if kind == "M" else max(abs(float(E["max"][i])), abs(float(E["min"][i])))
            if best is None or v > best["v"]:
                best = {"v": v, "i": i, "ch": ch, "name": ("G", el, f"{'M' if kind == 'M' else 'V'}{end}"),
                        "row": E["gmax"][i] if kind == "M" else
                               (E["gmax"][i] if abs(float(E["max"][i])) >= abs(float(E["min"][i])) else E["gmin"][i])}
        out[kind] = best
    out["_E"], out["_ix"] = E, ix
    print(f"  {label}: done ({len(names)} responses)")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("description")
    ap.add_argument("girder")
    a = ap.parse_args()
    from standards.accessor import Standards
    std = Standards()
    p_ = a.description if os.path.isabs(a.description) else os.path.join(ROOT, a.description)
    doc = json.load(open(p_))

    doc_on = copy.deepcopy(doc)
    an = doc_on.setdefault("analysis", {})
    for k in ("haunch_as_dead_load", "barrier_as_dead_load"):
        an[k] = {"value": True, "tag": "Model", "status": "accepted",
                 "note": "what-if only, in memory: A04 / A20 full-envelope confirmation run"}

    print(f"description : {a.description}\ngirder      : {a.girder}\n")
    base = run_case(doc, a.girder, std, "BASE (switches off)")
    sw = run_case(doc_on, a.girder, std, "SWITCHED (haunch and barriers at the dead-load factor)")

    print("\nFULL ULS ENVELOPE, GOVERNING VALUE ON THE GIRDER")
    for kind, unit in (("M", "kNm"), ("V", "kN")):
        b, s = base[kind], sw[kind]
        print(f"\n  {'SAGGING M*' if kind == 'M' else 'LARGEST |V|'} ({unit})")
        print(f"    base      {b['v']:10,.1f}   at {b['ch']:7.3f} m, response {b['name'][2]} of element "
              f"{b['name'][1][1]}, governing row {b['row']}")
        print(f"    switched  {s['v']:10,.1f}   at {s['ch']:7.3f} m, response {s['name'][2]} of element "
              f"{s['name'][1][1]}, governing row {s['row']}")
        print(f"    -> the switches move it {s['v'] - b['v']:+,.1f} {unit} ({100 * (s['v'] / b['v'] - 1):+.2f} %)")
        same_resp = b["name"] == s["name"]
        same_row = b["row"] == s["row"]
        print(f"    -> governing RESPONSE {'unchanged' if same_resp else 'CHANGED'}; "
              f"governing ROW {'unchanged' if same_row else 'CHANGED'}")
        if not same_row:
            print(f"       the single-row ladder assumed the row does not change: on {kind} it DOES, so the "
                  f"ladder's figure for this quantity is not the envelope's")
        # what the switched run gives AT THE RESPONSE THE BASE RUN GOVERNS AT, which is what the ladder measured
        v_at_base = (float(sw["_E"]["max"][b["i"]]) if kind == "M"
                     else max(abs(float(sw["_E"]["max"][b["i"]])), abs(float(sw["_E"]["min"][b["i"]]))))
        print(f"    -> at the base run's own response, the switched envelope gives {v_at_base:,.1f} {unit} "
              f"({100 * (v_at_base / b['v'] - 1):+.2f} % on base) - this is the quantity the ladder measured")

    print("\nNothing was written: the description on disk is untouched, no switch is on in any project, and no "
          "platform result is replaced. This measures whether the recorded single-row caveat matters. Standards "
          "entries remain code-extracted-unverified.")


if __name__ == "__main__":
    main()
