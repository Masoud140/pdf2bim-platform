#!/usr/bin/env python3
"""A10 / ADR-100: re-issue a comparison report's pile axial rows on the PILE HEAD reading.

    python3 tools/pile_head_reissue.py projects/B12461-S1/B12461-S1.bridge.0.2.json
    python3 tools/pile_head_reissue.py --json out.json projects/B12459-S1/B12459-S1.bridge.0.2.json

Why. ADR-100 found the platform carries TWO readings of a pile's axial force and that every `Pile ... N max` row
in every COMPARISON_REPORT.md was produced by the wrong one for the benchmark it is set against:

  * `pdf2bim.model.combinations.schedule` takes the maximum over EVERY element of the pile. Under gravity that is
    the TOE, which carries the whole shaft's own weight as well as what the superstructure delivers.
  * Drawing 0201 table 1 is stated at the pile HEAD (the owner, 2026-12-21, ADR-094).

This tool prints BOTH readings for every pile of a description, their difference, and the shaft self weight
computed from the description's own Direct values (diameter, rl_top, rl_toe) and the concrete density, so each
re-issued row carries its own check: the difference between the two readings should be the self weight of the
shaft, and where it is not, that is a finding rather than a rounding.

It adopts nothing and writes no description. The head reading is the same `N1`-at-the-topmost-element rule as
tools/abutment_pile_group.py and tools/pier_pile_breakdown.py, pinned by tests/model/test_pile_head_axial.py and
tests/model/test_pile_reading_definitions.py.
"""
import argparse
import copy
import json
import math
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)


def drop_field(doc, dotted):
    """A copy of `doc` with one field removed, named by a dotted path (e.g. `loads.hlp_positions`).

    This is a what-if, for one question only: did adding this field cause a recorded figure to change? A
    comparison report is written from a run, so a report row and today's code can disagree simply because a
    description field was added after the report was written - and the way to settle that is to take the field
    back out and see whether the recorded figure returns. Nothing is adopted and the description on disk is not
    touched; the removal is printed in the report header so no output of this mode can be mistaken for a
    current result.
    """
    d = copy.deepcopy(doc)
    parts = dotted.split(".")
    node = d
    for k in parts[:-1]:
        if not isinstance(node, dict) or k not in node:
            raise SystemExit(f"--drop {dotted}: the description has no {k!r}, so nothing would have been removed "
                             "and the run would have silently been an ordinary one")
        node = node[k]
    last = parts[-1]
    if not isinstance(node, dict) or last not in node:
        raise SystemExit(f"--drop {dotted}: the description has no {last!r}, so nothing would have been removed "
                         "and the run would have silently been an ordinary one")
    node.pop(last)
    return d


def _v(x):
    """Value of a description field, which may be a tagged object or a bare number."""
    if isinstance(x, dict):
        return x.get("value")
    return x


def pile_rows(RS_names, pile_id):
    """Every (index, element id) carrying N1 for `pile_id`."""
    return [(i, n[1][1]) for i, n in enumerate(RS_names)
            if n[0] == "P" and isinstance(n[1], tuple) and n[1][0] == pile_id and n[2] == "N1"]


def head_element(m, rows):
    """The (index, element) of `rows` whose topmost node sits highest: the pile head."""
    best, best_z = None, None
    for i, eid in rows:
        bm = m.beams[eid]
        z = max(float(m.nodes[bm["n1"]][2]), float(m.nodes[bm["n2"]][2]))
        if best_z is None or z > best_z:
            best, best_z = (i, eid), z
    return best


def shaft_self_weight(m, pile, density):
    """pi/4 x D^2 x L x density for the shaft AS MODELLED: D and the head / toe node levels come from the built
    model, so this is the weight the run itself applied rather than a second reading of the description. None if
    any part is absent. The pile is solid concrete where `wall_thickness` is absent (pdf2bim.model.substructure.
    _pile_section), which is the case on every example bridge; a concrete-filled tube would need the steel part
    added here and the function returns None rather than guessing."""
    D = pile.get("D")
    head, toe = pile.get("head"), pile.get("toe")
    if D is None or head is None or toe is None or density is None:
        return None
    if pile.get("t") or pile.get("wall_thickness"):
        return None
    z_head = float(m.nodes[head][2])
    z_toe = float(m.nodes[toe][2])
    return math.pi / 4.0 * float(D) ** 2 * (z_head - z_toe) * float(density)


def concrete_density(doc):
    """The PILE concrete density in kN/m3, read through the same lookup the model builder itself uses
    (`pdf2bim.model.substructure._material(rd, doc, "pile")`), so the self-weight check below is against the
    density the run actually applied rather than a second reading of the same table."""
    from pdf2bim.model.substructure import _material
    from pdf2bim.description import Reader
    try:
        rd = Reader(doc, True)
    except Exception:
        rd = None
    try:
        row = _material(rd, doc, "pile")
        return float(row["density"])
    except Exception:
        return None


def analyse(path, density_override=None, continuous_with=(), drop=None):
    """One description, or several joined continuous over their shared supports (ADR-082) when
    `continuous_with` is given — the same join `tools/combined_actions.py` makes for a continuous run, so a
    continuous comparison report's rows can be re-issued on the model they were actually produced on."""
    from pdf2bim.geometry.bridge import build_geometry
    from pdf2bim.sections.girder import build_sections
    from pdf2bim.model.substructure import build_integrated
    from pdf2bim.model.combinations import combined_actions, schedule
    from standards.accessor import Standards

    paths = [path, *continuous_with]
    std = Standards()
    spans = []
    for q in paths:
        qp = q if os.path.isabs(q) else os.path.join(ROOT, q)
        d_ = json.load(open(qp))
        if drop:
            d_ = drop_field(d_, drop)
        g_ = build_geometry(d_, allow_proposed=True)
        S_ = build_sections(d_, g_, allow_proposed=True)
        spans.append((d_, g_, S_, build_integrated(d_, g_, S_, std, allow_proposed=True)))

    p = path if os.path.isabs(path) else os.path.join(ROOT, path)
    pid = os.path.basename(os.path.dirname(p))
    doc, geo, S, mdl = spans[0]
    if len(spans) == 1:
        CA = combined_actions(doc, geo, S, mdl, std, allow_proposed=True)
    else:
        from pdf2bim.model import continuous as _cont
        pid = pid + "-cont"
        joined = _cont.join([x[3] for x in spans])
        CA = _cont.combined_actions([x[:4] for x in spans], joined, std, allow_proposed=True)
        mdl = joined
    sch = schedule(CA)
    m = mdl["model"]
    names = CA["names"]
    density = density_override if density_override is not None else concrete_density(doc)

    out = {"project": pid, "description": path, "continuous_with": list(continuous_with),
           "dropped_field": drop, "density_kN_m3": density, "piles": {}}
    for sid, s in mdl["supports"].items():
        for pile in (s.get("piles") or []):
            pile_id = pile["id"]
            rows = pile_rows(names, pile_id)
            if not rows:
                continue
            he = head_element(m, rows)
            rec = {"support": sid, "elements": len(rows), "head_element": he[1],
                   "self_weight_kN": shaft_self_weight(m, pile, density),
                   "diameter_m": pile.get("D"),
                   "rl_head": None if pile.get("head") is None else float(m.nodes[pile["head"]][2]),
                   "rl_toe": None if pile.get("toe") is None else float(m.nodes[pile["toe"]][2])}
            for ls in ("SLS", "ULS"):
                E = CA["envelopes"].get(ls)
                if E is None:
                    continue
                hmax = float(E["max"][he[0]])
                hmin = float(E["min"][he[0]])
                whole = sch["piles"].get(pile_id, {}).get(ls, {}).get("N")
                rec[ls] = {"head_max": hmax, "head_min": hmin,
                           "whole_max": None if whole is None else float(whole["max"]),
                           "whole_min": None if whole is None else float(whole["min"]),
                           "gov_head": E["gmax"][he[0]],
                           "gov_whole": None if whole is None else whole["gmax"]}
                if whole is not None:
                    rec[ls]["difference"] = float(whole["max"]) - hmax
            out["piles"][pile_id] = rec
    return out


def report(out):
    print(f"\nPILE AXIAL FORCE, TWO READINGS — {out['project']}  ({out['description']})")
    if out.get("dropped_field"):
        print(f"   *** WHAT-IF: `{out['dropped_field']}` REMOVED from the description for this run. These are "
              f"NOT current platform figures. ***")
    dens = out["density_kN_m3"]
    print(f"   concrete density used for the shaft self weight: "
          + (f"{dens} kN/m3" if dens is not None else "NOT IN THE DESCRIPTION — self weight not computed"))
    for ls in ("SLS", "ULS"):
        piles = [(k, v) for k, v in out["piles"].items() if ls in v]
        if not piles:
            continue
        print(f"\n   {ls}")
        print(f"   {'pile':10s} {'HEAD N max':>11s} {'whole-pile':>11s} {'difference':>11s} "
              f"{'self weight':>11s} {'check':>9s}")
        for pid, v in piles:
            d = v[ls]
            sw = v["self_weight_kN"]
            diff = d.get("difference")
            if sw is None or diff is None:
                chk = "-"
            elif ls == "SLS":
                chk = "OK" if abs(diff - sw) <= max(2.0, 0.01 * sw) else f"{diff - sw:+,.0f}"
            else:
                # At ULS the shaft's own weight carries the permanent-load factor, so the difference between the
                # two readings is gamma x self weight. The factor is reported, not assumed: it is the ratio, and
                # 1.2 is what AS 5100.2 gives for concrete self weight where the load reduces safety.
                chk = f"x{diff / sw:.3f}" if sw else "-"
            print(f"   {pid:10s} {d['head_max']:11,.0f} "
                  + (f"{d['whole_max']:11,.0f} " if d["whole_max"] is not None else f"{'-':>11s} ")
                  + (f"{diff:11,.0f} " if diff is not None else f"{'-':>11s} ")
                  + (f"{sw:11,.0f} " if sw is not None else f"{'-':>11s} ")
                  + f"{chk:>9s}")
        top_head = max(piles, key=lambda x: x[1][ls]["head_max"])
        top_whole = max((p for p in piles if p[1][ls]["whole_max"] is not None),
                        key=lambda x: x[1][ls]["whole_max"], default=None)
        print(f"      worst pile on the HEAD reading       : {top_head[0]} {top_head[1][ls]['head_max']:,.0f} kN")
        if top_whole is not None:
            print(f"      worst pile on the whole-pile reading : {top_whole[0]} "
                  f"{top_whole[1][ls]['whole_max']:,.0f} kN"
                  + ("" if top_whole[0] == top_head[0] else "   <- A DIFFERENT PILE GOVERNS"))
    print("\n   Nothing adopted, no description written. Drawing 0201 table 1 is a SOFT benchmark (ADR-094): the "
          "owner states it may not be updated for the latest changes and is only 'close to the actual results'.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("descriptions", nargs="+")
    ap.add_argument("--json", help="also write the figures to this path")
    ap.add_argument("--density", type=float, default=None,
                    help="concrete density kN/m3 if the description does not carry one")
    ap.add_argument("--drop", metavar="dotted.path",
                    help="what-if: remove this description field before running, to test whether adding it is "
                         "what moved a recorded comparison figure. Output is labelled and nothing is adopted")
    ap.add_argument("--continuous", action="store_true",
                    help="join every description given as ONE continuous model (ADR-082) instead of running "
                         "each on its own — the configuration a COMPARISON_REPORT_CONTINUOUS.md was produced on")
    a = ap.parse_args()
    results = []
    if a.continuous:
        if len(a.descriptions) < 2:
            ap.error("--continuous needs at least two descriptions, in span order")
        out = analyse(a.descriptions[0], a.density, continuous_with=a.descriptions[1:], drop=a.drop)
        report(out)
        results.append(out)
    else:
        for d_ in a.descriptions:
            out = analyse(d_, a.density, drop=a.drop)
            report(out)
            results.append(out)
    if a.json:
        json.dump(results, open(a.json, "w"), indent=1)
        print(f"\nwritten: {a.json}")


if __name__ == "__main__":
    main()
