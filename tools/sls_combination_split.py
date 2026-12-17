#!/usr/bin/env python3
"""A08: is the SLS difference the COMBINATION, or the stress? The envelope split row group by row group.

    python3 tools/sls_combination_split.py projects/B12461-S1/B12461-S1.bridge.0.2.json 42-S1-05

The owner's software uses **PE + Transient + 0.7 Thermal** for the SLS stresses in the reports. The platform
generates the AS 5100.2 Cl 23.4 family — PE, plus one lead transient group with the others at k1 = 0.7 or
k2 = 0.5 — and reports the ENVELOPE over all of them. Since k1 is already 0.7, his combination is one of the rows
the platform generates: the question is not whether the platform can form it, but how much of the reported
envelope comes from the other rows.

So this re-combines the SAME primitives (one model solve, nothing re-analysed) over subsets of the generated rows
and reports the girder's SLS moment for each:

  - every SLS row (what the platform reports today);
  - lead traffic with thermal at k1 — his combination;
  - PE only, as the floor.

If his subset is close to the full envelope, the combination is not the cause and the remaining SLS difference is
in the stress calculation (prestress losses, section, staging). If it is well below, the envelope is the cause and
the comparison has been unfair to the platform. Either way no platform number changes: this reports what the
existing rows give.
"""
import argparse
import json
import os
import re
import sys

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)


def girder_rows(names, girder):
    """Indices of the girder's element-end moment responses."""
    return [i for i, n in enumerate(names)
            if n[0] == "G" and isinstance(n[1], tuple) and n[1][0] == girder and n[2] in ("M1", "M2")]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("description")
    ap.add_argument("girder")
    a = ap.parse_args()

    from pdf2bim.geometry.bridge import build_geometry
    from pdf2bim.sections.girder import build_sections
    from pdf2bim.model.substructure import build_integrated
    from pdf2bim.model.combinations import primitives, available_actions, Register, generate, combine
    from standards.accessor import Standards

    std = Standards()
    p = a.description if os.path.isabs(a.description) else os.path.join(ROOT, a.description)
    doc = json.load(open(p))
    geo = build_geometry(doc, allow_proposed=True)
    S = build_sections(doc, geo, allow_proposed=True)
    mdl = build_integrated(doc, geo, S, std, allow_proposed=True)

    Pr = primitives(doc, geo, S, mdl, std, allow_proposed=True)
    on = available_actions(Pr["prim"])
    reg = Register(std, on)
    G = generate(reg)
    rows = G["rows"]
    names = Pr["names"]
    gi = girder_rows(names, a.girder)
    if not gi:
        raise SystemExit(f"girder {a.girder} has no moment responses in this model")

    sls = [r for r in rows if r.get("ls") == "SLS"]
    # the generator records the group in "type" (TYP[col][1] + " - " + sub), not in a "label" key
    labels = sorted({r.get("type") or "" for r in sls})
    print(f"description : {a.description}")
    print(f"girder      : {a.girder}, {len(gi)} moment responses")
    print(f"SLS rows    : {len(sls)} in {len(labels)} labelled groups\n")
    for L in labels:
        print(f"   {sum(1 for r in sls if (r.get('type') or '') == L):4d}  {L or '(no type)'}")

    def env(subset, title):
        if not subset:
            print(f"\n{title}: no rows match")
            return None
        C = combine(subset, Pr["prim"])["SLS"]
        mx = float(np.max(C["max"][gi]))
        return mx

    groups = {
        "every SLS row (what the platform reports)": sls,
        "PE only": [r for r in sls if "PE only" in (r.get("type") or "")],
        "lead traffic, thermal at k1 = 0.7 (his combination)":
            [r for r in sls if re.search(r"lead traffic \+ k=0\.7 x thermal$|lead traffic \+ k=0\.7 . thermal$",
                                         (r.get("type") or ""))],
        "lead traffic, any companion": [r for r in sls if "lead traffic" in (r.get("type") or "")],
        "lead traffic alone (no companion)": [r for r in sls if (r.get("type") or "").endswith("lead traffic")],
        # What goes INTO "transient" matters as much as the combination's form: his girder live load is HLP400
        # alone (with a 2.2 kN walkway point load), while the platform envelopes M1600 / S1600 over five lanes.
        "lead traffic, HLP the only traffic action":
            [r for r in sls if "lead traffic" in (r.get("type") or "")
             and any(i == "HLP" for i, _ in r["t"]) and not any(i in ("M1600", "S1600") for i, _ in r["t"])],
        "lead traffic, M1600 / S1600 present":
            [r for r in sls if "lead traffic" in (r.get("type") or "")
             and any(i in ("M1600", "S1600") for i, _ in r["t"])],
        "lead thermal, any companion": [r for r in sls if "lead thermal" in (r.get("type") or "")],
        "lead wind, any companion": [r for r in sls if "lead wind" in (r.get("type") or "")],
    }
    print(f"\n{'row group':56s}{'max girder SLS moment (kNm)':>30s}")
    print("-" * 88)
    full = None
    for title, sub in groups.items():
        v = env(sub, title)
        if v is None:
            continue
        if title.startswith("every"):
            full = v
        share = f"   {100 * v / full:5.1f} % of the full envelope" if full else ""
        print(f"{title:56s}{v:30,.1f}{share}")
    print("-" * 88)
    print("\nSame primitives throughout: one model solve, re-combined over different row subsets. The moment is the "
          "largest element-end SLS moment on this girder, which is what the soffit stress is read from. No platform "
          "number is changed.")


if __name__ == "__main__":
    main()
