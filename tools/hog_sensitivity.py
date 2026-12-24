#!/usr/bin/env python3
"""A14: the girder hog as a BAND over the inputs the drawings do not give, beside drawing 109201's own figures.

    python3 tools/hog_sensitivity.py projects/B12626/B12626.bridge.0.2.json SG-03 SG-01

A14 is the one remaining large difference on B12626: the platform's long-term hog reads +69 % / +78 % over
drawing 109201 Table 1's 60 mm at 90 days. The drawing's hog is the designer's own calculation for steam-cured
girders, and the difference is in the creep model and the age at loading - neither of which the drawings state.
`tools/loss_sensitivity.py` already brackets these inputs for the STRAND STRESS; this does the same for the HOG,
which is the quantity A14 is about, and adds the one input that test_loss_chi showed matters most to it:

  * the CREEP METHOD itself (`meth`): the example bridges run the detailed step-by-step integration (meth = 1).
    In the simplified one-step method chi acts on the curvature and so on the hog, where in the detailed method
    it cannot - there is no age-adjusted effective modulus to age. So the method is not a detail: it is an input
    in its own right, and the two are not interchangeable.

Each input is varied ALONE from the baseline, at source, through the same `_patch` the loss sensitivity uses, so
the whole input chain sees it. The band is the spread of single-input variations, not a worst-case stack-up of
all of them at once, and it is reported as such.

ONE TRAP, and the tool guards it. Drawing 109201's hog figures are **girder self weight only**. The platform's
90-day hog is girder-only too - but only while the deck has not been cast by then. So a variation that puts
`age_deck_cast` at or before 90 days silently changes the QUANTITY, not the input: the deck load is then already
on the girder and the 90-day hog drops steeply (67 mm against 106 mm) for a reason that has nothing to do with
creep. Those runs are printed, because hiding them would be worse, but they are marked and EXCLUDED from the
band: a number that is not on the drawing's basis cannot narrow a comparison against the drawing.

Nothing is adopted and no description is written: the inputs stay Missing-Flagged with their D-1 values, and the
point of a band is to say how much of a difference the unknowns could account for - not to produce a new number.
Standards entries remain code-extracted-unverified.
"""
import argparse
import itertools
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "tools"))

from loss_sensitivity import RANGES, _patch   # noqa: E402

EXTRA = {"meth": ([1, 0], "the creep model itself: 1 = detailed step-by-step integration (what every example "
                          "bridge runs), 0 = the simplified one-step method. test_loss_chi 8/8 showed the two are "
                          "not interchangeable and that the hog is where the difference lands"),
         "chi": ([0.7, 0.8, 0.9], "ageing coefficient; immaterial under the detailed method, 51 % on the hog "
                                  "under the simplified one, so it is reported under both")}

DRAWING = {"Transfer": 41.0, "28 days": 53.0, "90 days": 60.0}   # 109201 Table 1, girder self weight only

# The drawing's 90-day hog is girder self weight only, so a deck cast by 90 days is a different QUANTITY and not
# a different input. Only ages after 90 days may enter a stacked bound; see the guard in main().
ON_BASIS_DECK_AGES = [v for v in (100, 180)]


def _patch_many(doc, assignment):
    """A copy of the description with EVERY input of `assignment` changed at source, applied one at a time
    through the same `_patch` the single-input band uses (each call returns its own deep copy, so they chain)."""
    d = doc
    for k, v in assignment.items():
        d = _patch(d, k, v)
    return d


def hog_at(doc, geo, S, girder, std):
    """{label: hog (mm)} at the midspan node, and the method actually used."""
    from pdf2bim.design.prestress_inputs import hog_inputs
    from pdf2bim.design.prestress import run
    H = hog_inputs(doc, geo, S, girder, std, allow_proposed=True)
    r = run(H["p"], std)
    mi = r["mi"]
    return {x["label"]: x["hog"][mi] for x in r["res"]}, r.get("method")


def pick(h):
    """The three labels the drawing gives, from whatever the run called them."""
    def near(target):
        best = None
        for k in h:
            if k == "Transfer":
                d = 0 if target == 0 else 1e9
            else:
                try:
                    d = abs(float(str(k).split()[0]) - target)
                except Exception:
                    continue
            if best is None or d < best[0]:
                best = (d, k)
        return best[1] if best else None
    return {"Transfer": h.get("Transfer"), "28 days": h.get(near(27)), "90 days": h.get(near(89))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("description")
    ap.add_argument("girders", nargs="+")
    ap.add_argument("--stack", action="store_true",
                    help="also run the EXHAUSTIVE combined bound: every combination of the unknown inputs at "
                         "once, not one at a time, to settle whether they can together reach the drawing")
    a = ap.parse_args()
    from pdf2bim.geometry.bridge import build_geometry
    from pdf2bim.sections.girder import build_sections
    from standards.accessor import Standards

    std = Standards()
    p_ = a.description if os.path.isabs(a.description) else os.path.join(ROOT, a.description)
    doc = json.load(open(p_))
    geo = build_geometry(doc, allow_proposed=True)
    S = build_sections(doc, geo, allow_proposed=True)

    print(f"description : {a.description}")
    print(f"drawing     : 109201 Table 1 - transfer {DRAWING['Transfer']:.0f}, 28 d {DRAWING['28 days']:.0f}, "
          f"90 d {DRAWING['90 days']:.0f} mm (girder self weight only)\n")

    allr = {}
    for g in a.girders:
        base_h, meth = hog_at(doc, geo, S, g, std)
        b = pick(base_h)
        print(f"{g}  (baseline, {meth} method)")
        print(f"   {'quantity':12s} {'drawing':>9s} {'platform':>10s} {'vs drawing':>11s}")
        for k in ("Transfer", "28 days", "90 days"):
            if b.get(k) is None:
                continue
            print(f"   {k:12s} {DRAWING[k]:9.0f} {b[k]:10.1f} {100 * (b[k] / DRAWING[k] - 1):+10.1f}%")
        print()

        rows = []
        for key, (vals, why) in list(RANGES.items()) + list(EXTRA.items()):
            for v in vals:
                try:
                    h2, m2 = hog_at(_patch(doc, key, v), geo, S, g, std)
                except SystemExit as e:
                    print(f"   {key} = {v}: skipped ({e})")
                    continue
                except Exception as e:
                    print(f"   {key} = {v}: skipped ({type(e).__name__}: {e})")
                    continue
                q = pick(h2).get("90 days")
                if q is not None:
                    # the drawing's 90-day hog is girder self weight only: a deck cast by then is a different
                    # quantity, not a different input
                    on_basis = not (key == "age_deck_cast" and float(v) <= 90.0)
                    rows.append((key, v, q, m2, on_basis))
        if not rows:
            continue
        keep = [r for r in rows if r[4]]
        drop = [r for r in rows if not r[4]]
        lo = min(keep, key=lambda r: r[2]); hi = max(keep, key=lambda r: r[2])
        print(f"   90-DAY HOG, EACH INPUT VARIED ALONE (drawing {DRAWING['90 days']:.0f} mm)")
        print(f"      {'input':20s} {'value':>8s} {'hog (mm)':>10s} {'vs drawing':>11s}  method")
        cur = None
        for key, v, q, m2, ok in rows:
            if key != cur:
                print(f"      -- {key}")
                cur = key
            print(f"      {'':20s} {str(v):>8s} {q:10.1f} {100 * (q / DRAWING['90 days'] - 1):+10.1f}%  {m2:10s}"
                  + ("" if ok else "  NOT ON THE DRAWING'S BASIS (deck cast by 90 d) - excluded"))
        print(f"\n   BAND: {lo[2]:.1f} to {hi[2]:.1f} mm "
              f"({100 * (lo[2] / DRAWING['90 days'] - 1):+.1f} % to {100 * (hi[2] / DRAWING['90 days'] - 1):+.1f} % "
              f"against the drawing's {DRAWING['90 days']:.0f} mm)")
        print(f"      lowest at {lo[0]} = {lo[1]}, highest at {hi[0]} = {hi[1]}")
        print(f"      the drawing's 60 mm is {'INSIDE' if lo[2] <= DRAWING['90 days'] <= hi[2] else 'OUTSIDE'} "
              f"the band\n")
        if drop:
            print(f"      ({len(drop)} run(s) excluded: age_deck_cast at or before 90 d puts the deck on the "
                  f"girder, so the 90-day hog is no longer girder self weight only and is not the drawing's "
                  f"quantity. Lowest of those was {min(d[2] for d in drop):.1f} mm, which would have made the "
                  f"band look far better for the wrong reason.)\n")
        allr[g] = (b, lo, hi)

    if a.stack:
        stack_bound(doc, geo, S, a.girders, std)

    print("Each input was varied ALONE from the baseline, so the band above is the spread of single-input "
          "variations and not a worst-case stack-up of all of them together."
          + ("" if a.stack else " Run again with --stack for the exhaustive combined bound.")
          + " Nothing is adopted, no description is written, and the inputs stay Missing-Flagged with their D-1 "
          "values. Standards entries remain code-extracted-unverified.")


def stack_bound(doc, geo, S, girders, std):
    """The EXHAUSTIVE combined bound: every combination of the unknown inputs, not one at a time.

    Why this and not a greedy stack. The single-input band answers "how much can any one unknown move the hog";
    it does NOT answer "can the unknowns TOGETHER reach the drawing's figure", which is the question A14 actually
    turns on. Picking each input's hog-minimising value from the single-input runs and combining them would
    assume the inputs act independently and monotonically, and the creep integration gives no reason to assume
    either - chi, for one, does nothing under the detailed method and a great deal under the simplified one. So
    every combination is run and the minimum is taken from the runs themselves.

    Only `age_deck_cast` values AFTER 90 days are admitted, for the reason in the module docstring: an earlier
    deck pour changes the quantity rather than the input, and a bound built on a different quantity is not a
    bound at all."""
    grid = {"age_at_transfer": RANGES["age_at_transfer"][0],
            "age_deck_cast": ON_BASIS_DECK_AGES,
            "k4": RANGES["k4"][0],
            "Tav": RANGES["Tav"][0],
            "chi": EXTRA["chi"][0],
            "meth": EXTRA["meth"][0]}
    keys = list(grid)
    combos = list(itertools.product(*(grid[k] for k in keys)))
    print(f"\nEXHAUSTIVE COMBINED BOUND - every combination of the unknowns at once, {len(combos)} runs per "
          f"girder")
    print("   inputs: " + "; ".join(f"{k} {grid[k]}" for k in keys))
    print(f"   age_deck_cast is restricted to {ON_BASIS_DECK_AGES} (after 90 d): an earlier pour puts the deck "
          f"on the girder and the 90-day hog stops being the drawing's girder-self-weight-only quantity")
    for g in girders:
        got = []
        for c in combos:
            asg = dict(zip(keys, c))
            try:
                h2, m2 = hog_at(_patch_many(doc, asg), geo, S, g, std)
            except SystemExit as e:
                print(f"   {g}: combination skipped ({e})")
                continue
            except Exception as e:
                print(f"   {g}: combination skipped ({type(e).__name__}: {e})")
                continue
            q = pick(h2).get("90 days")
            if q is not None:
                got.append((q, asg, m2))
        if not got:
            print(f"   {g}: no combination ran")
            continue
        got.sort(key=lambda x: x[0])
        lo, hi = got[0], got[-1]
        D = DRAWING["90 days"]
        print(f"\n   {g}: {len(got)} combinations ran")
        print(f"      MINIMUM hog {lo[0]:.1f} mm ({100 * (lo[0] / D - 1):+.1f} % vs the drawing's {D:.0f} mm), "
              f"{lo[2]} method, at " + ", ".join(f"{k} = {v}" for k, v in lo[1].items()))
        print(f"      MAXIMUM hog {hi[0]:.1f} mm ({100 * (hi[0] / D - 1):+.1f} %), {hi[2]} method, at "
              + ", ".join(f"{k} = {v}" for k, v in hi[1].items()))
        reach = [x for x in got if x[0] <= D]
        if reach:
            print(f"      *** {len(reach)} combination(s) REACH the drawing's {D:.0f} mm or below. The unknown "
                  f"inputs CAN account for the difference when stacked, and ADR-097's conclusion that they "
                  f"cannot is too strong - it was drawn from single-input variation only. ***")
        else:
            print(f"      NO combination reaches {D:.0f} mm: the closest is {lo[0]:.1f} mm, still "
                  f"{100 * (lo[0] / D - 1):+.1f} %. So the unknown inputs cannot account for the difference "
                  f"even all together and in the most favourable direction at once - which is a stronger "
                  f"statement than the single-input band, and it leaves the creep and shrinkage MODEL as the "
                  f"remaining cause (ADR-097).")
        print(f"      Nothing is adopted: these are what-if runs, the description is unchanged, and every one "
              f"of these inputs stays Missing - Flagged at its D-1 value.")


if __name__ == "__main__":
    main()
