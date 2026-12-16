#!/usr/bin/env python3
"""A09: how much of the prestress-loss difference is our assumed inputs? A band, not a new number.

    python3 tools/loss_sensitivity.py projects/B12452/B12452.bridge.0.2.json G01-02 --engineer 1011

A09 was raised as "replace the generic losses with the jacking force and ages printed on the drawings". Checking
the descriptions first shows that only part of it can be done at all:

  - the JACKING FORCE is already in, and is not generic: `jacking_ratio` = 209 / 279 = 0.7491, Calculated from the
    force after release of the jack and the strand MBL, both printed in the 0600 prestressing notes. Likewise the
    curing regime (Tcur 70 C, hcur 8 h) and the transfer and 28-day strengths are Direct from the drawings;
  - the AGES are not printed anywhere. A drawing states a transfer STRENGTH (f'cp), not a transfer day, so
    `age_at_transfer`, `age_deck_cast` and `age_at_erection` are Missing-Flagged with D-1 Assumed values (1 and
    100 days), and so are the environment and model parameters (k4, chi, Tav, ...), whose own D-1 reason reads
    "not on the drawings";

so the honest result is not a replacement value but a BAND: this tool re-runs the loss analysis over defensible
ranges of the inputs that are genuinely unknown and reports the mean effective strand stress at mid-span for each,
beside the engineer's own figure. That says how much of the SLS difference our assumptions could account for, and
how much must be the SLS definition (Q3) instead.

Every value stays tagged as it is in the description: nothing here is adopted, and no description is written. The
ranges are declared below, with their reason; the standards entries they touch remain code-extracted-unverified.
"""
import argparse
import copy
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)

# What is varied, and why that range. These are SENSITIVITY BRACKETS, not extracted values and not proposals:
# they exist to bound the effect of an input the drawings do not give.
RANGES = {
    "age_at_transfer": ([1, 2, 3],
                        "steam curing at 70 C for 8 h (Direct, 0600) means transfer the next day at the earliest; "
                        "3 days brackets a slower line"),
    "age_deck_cast": ([28, 60, 100, 180],
                      "girder storage before the deck pour: 28 days is a fast programme, 180 a slow one"),
    "k4": ([0.5, 0.6, 0.65, 0.7],
           "AS 5100.5 environment coefficient; the D-1 value is 0.6. Varied across the tabulated spread only to "
           "measure sensitivity - the standards entry is code-extracted-unverified"),
    "Tav": ([15.0, 20.0, 25.0], "average ambient temperature; D-1 uses 20 C"),
    "chi": ([0.7, 0.8, 0.9], "creep/shrinkage reduction factor; D-1 uses 0.8"),
}


def _patch(doc, key, value):
    """A copy of the description with one input changed AT SOURCE, so the whole input chain sees it.

    The loss parameters are read by `hog_inputs`, and some of them (Tav) are consumed there to build other inputs
    (k8, the relaxation), so patching the dictionary `hog_inputs` returns would silently miss them. The ages live
    on the Super-T type, the rest in design.prestress_losses."""
    d = copy.deepcopy(doc)
    if key in ("age_at_transfer", "age_deck_cast", "age_at_erection"):
        for T in d["superstructure"].get("supert_types") or []:
            cell = T.get(key)
            if isinstance(cell, dict):
                cell["value"] = float(value)
                cell["tag"] = "Model"            # a what-if value, never Direct or Calculated
                cell["status"] = "accepted"
                cell["note"] = "sensitivity what-if (tools/loss_sensitivity.py); not adopted"
                cell.pop("overrides", None)
            else:
                T[key] = float(value)
        return d
    rows = ((d.get("design") or {}).get("prestress_losses") or {}).get("rows") or []
    hit = False
    for r in rows:
        c = r.get("cells", r)
        item = c.get("item")
        item = item.get("value") if isinstance(item, dict) else item
        if item != key:
            continue
        hit = True
        # These rows are Missing-Flagged: the value the Reader actually uses is the latest D-1 override, which
        # SUPERSEDES anything in `cells`. So the what-if goes into that override, not into the cell.
        ovs = r.get("overrides") or []
        if ovs:
            ov = ovs[-1]
            v = ov.get("value")
            if isinstance(v, dict):
                v["value"] = float(value)
            else:
                ov["value"] = {"item": key, "value": float(value)}
            ov["reason"] = f"sensitivity what-if (tools/loss_sensitivity.py): {key} = {value}; not adopted"
        else:
            cell = c.get("value")
            if isinstance(cell, dict):
                cell["value"] = float(value)
                cell["tag"] = "Model"
                cell["status"] = "accepted"
            else:
                c["value"] = float(value)
                r["tag"] = "Model"
    if not hit:
        raise SystemExit(f"design.prestress_losses has no row for {key!r}: nothing was varied, so the result would "
                         "have been a false zero")
    return d


def mean_sigma(doc, geo, S, girder, std, overrides=None):
    """Mean effective strand stress at mid-span (MPa) at the last reported time, for one set of input overrides."""
    from pdf2bim.design.prestress_inputs import hog_inputs
    from pdf2bim.design.prestress import run, effective_prestrain
    d = doc
    for k, v in (overrides or {}).items():
        d = _patch(d, k, v)
    H = hog_inputs(d, geo, S, girder, std, allow_proposed=True)
    p = dict(H["p"])
    if p.get("pour", 1) <= 0:
        return None, p
    r = run(p, std)
    t, epe = effective_prestrain(r, p)
    return sum(epe) / len(epe) * p["Ep"], p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("description")
    ap.add_argument("girder")
    ap.add_argument("--engineer", type=float, default=None, help="his effective strand stress at mid-span (MPa)")
    a = ap.parse_args()

    from pdf2bim.geometry.bridge import build_geometry
    from pdf2bim.sections.girder import build_sections
    from standards.accessor import Standards

    std = Standards()
    p_ = a.description if os.path.isabs(a.description) else os.path.join(ROOT, a.description)
    doc = json.load(open(p_))
    geo = build_geometry(doc, allow_proposed=True)
    S = build_sections(doc, geo, allow_proposed=True)

    base, pb = mean_sigma(doc, geo, S, a.girder, std)
    print(f"description : {a.description}")
    print(f"girder      : {a.girder}")
    print(f"baseline    : {base:,.1f} MPa mean effective strand stress at mid-span "
          f"(tau {pb['tau']:.0f} d, pour +{pb['pour']:.0f} d, k4 {pb.get('k4')}, Tav {pb.get('Tav')}, chi {pb.get('chi')})")
    print(f"jacking     : ji {pb['ji']:.4f} x MBL {pb['mbl']:.0f} kN -> {pb['ji'] * pb['mbl'] / pb['Ap'] * 1e3:,.0f} MPa at the jack "
          f"(Calculated from the 0600 notes, not assumed)")
    if a.engineer:
        print(f"engineer    : {a.engineer:,.1f} MPa  -> baseline is {100 * (base - a.engineer) / a.engineer:+.1f} %")
    print()

    lo = hi = base
    lo_at = hi_at = "baseline"
    for key, (vals, why) in RANGES.items():
        print(f"{key}  ({why})")
        for v in vals:
            s, _ = mean_sigma(doc, geo, S, a.girder, std, {key: v})
            if s is None:
                print(f"   {str(v):>6s} : not a valid combination (deck cast before transfer)")
                continue
            d = 100 * (s - base) / base
            tag = ""
            if s < lo:
                lo, lo_at = s, f"{key} = {v}"
            if s > hi:
                hi, hi_at = s, f"{key} = {v}"
            if a.engineer:
                tag = f"   vs engineer {100 * (s - a.engineer) / a.engineer:+5.1f} %"
            print(f"   {str(v):>6s} : {s:8,.1f} MPa   {d:+5.1f} % on the baseline{tag}")
        print()

    print(f"BAND        : {lo:,.1f} to {hi:,.1f} MPa "
          f"({100 * (hi - lo) / base:.1f} % of the baseline), one input at a time")
    print(f"   lowest at {lo_at}, highest at {hi_at}")
    if a.engineer:
        inside = lo <= a.engineer <= hi
        print(f"   the engineer's {a.engineer:,.0f} MPa is {'INSIDE' if inside else 'OUTSIDE'} that band")
        if not inside:
            print("   -> the assumed loss inputs alone do NOT explain the difference; look to the SLS definition "
                  "(Q3) and the loss method itself")
    print("\nOne input varied at a time, so the band is not a worst-case envelope. Nothing is adopted and no "
          "description is written: the D-1 inputs stay Missing-Flagged. Standards entries remain unverified.")


if __name__ == "__main__":
    main()
