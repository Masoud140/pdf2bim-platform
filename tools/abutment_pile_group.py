#!/usr/bin/env python3
"""A10: an abutment pile group that spans TWO bridge models, compared as one group.

    python3 tools/abutment_pile_group.py --group A-09,A-10,A-11,A-12,A-13 --sls 3702 --uls 4931 \
        projects/B12459-S1/B12459-S1.bridge.0.2.json projects/B12460-S1/B12460-S1.bridge.0.2.json

Why. Abutment A of the Sydney Gateway set is ONE structure whose piles are numbered A-01 to A-13 continuously
across three bridges - SB42 carries A-01..A-04, SB41 WB A-05..A-10, SB41 EB A-11..A-13 (confirmed from the
models' own pile coordinates: the thirteen heads lie on one line, and no pile belongs to more than one model).
Drawing 0201 table 1 then gives its design values per PILE RANGE, and those ranges do not respect the bridge
boundaries: the row the SB41 EB comparison uses is "A-09 .. A-13", which takes A-09 and A-10 from the SB41 WB
model and A-11 to A-13 from the SB41 EB model.

The platform has been comparing ONE model's worst pile against a value that covers the group, which is not like
for like and reads low by construction. This tool runs each description given, reads every named pile's head
axial force from the SLS and ULS envelopes, and reports the group maximum across all the models together.

Reading location: the pile HEAD, which is what the owner confirmed on 2026-12-21 the drawing's values are at
("these load as mentioned in the table are at the top of the piles"); the same `pile_head_axial` rule as
tools/pier_pile_breakdown.py, pinned by tests/model/test_pile_head_axial.py.

Caveat carried on every comparison this tool prints: the owner also said the table "may not be updated based on
latest changes but it should be close to the actual results", so drawing 0201 table 1 is a SOFT benchmark
(ADR-094). A few per cent against it means nothing; a third does.

Nothing is adopted and no description is written. Standards entries remain code-extracted-unverified.
"""
import argparse
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)


def head_index(RS_names, m, pile_id):
    """Response index of N1 at the HEAD of `pile_id` (topmost element by node level), or None."""
    rows = [(i, n) for i, n in enumerate(RS_names)
            if n[0] == "P" and isinstance(n[1], tuple) and n[1][0] == pile_id and n[2] == "N1"]
    best, best_z = None, None
    for i, n in rows:
        bm = m.beams[n[1][1]]
        z = max(float(m.nodes[bm["n1"]][2]), float(m.nodes[bm["n2"]][2]))
        if best_z is None or z > best_z:
            best, best_z = i, z
    return best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("descriptions", nargs="+")
    ap.add_argument("--group", required=True, help="comma-separated pile ids making up the drawing's range")
    ap.add_argument("--sls", type=float, default=None, help="drawing 0201 table 1 SLS value for the group (kN)")
    ap.add_argument("--uls", type=float, default=None, help="drawing 0201 table 1 ULS value for the group (kN)")
    a = ap.parse_args()
    want = [x.strip() for x in a.group.split(",") if x.strip()]

    from pdf2bim.geometry.bridge import build_geometry
    from pdf2bim.sections.girder import build_sections
    from pdf2bim.model.substructure import build_integrated
    from pdf2bim.model.combinations import combined_actions
    from standards.accessor import Standards

    std = Standards()
    found = {}
    for d_ in a.descriptions:
        p_ = d_ if os.path.isabs(d_) else os.path.join(ROOT, d_)
        pid = os.path.basename(os.path.dirname(p_))
        doc = json.load(open(p_))
        geo = build_geometry(doc, allow_proposed=True)
        S = build_sections(doc, geo, allow_proposed=True)
        mdl = build_integrated(doc, geo, S, std, allow_proposed=True)
        CA = combined_actions(doc, geo, S, mdl, std, allow_proposed=True)
        m = mdl["model"]
        names = CA["names"]
        for sid, s in mdl["supports"].items():
            for p in s.get("piles") or []:
                if p["id"] not in want:
                    continue
                i = head_index(names, m, p["id"])
                if i is None:
                    continue
                q = {}
                for ls in ("SLS", "ULS"):
                    E = CA["envelopes"].get(ls)
                    if E is None:
                        continue
                    q[ls] = max(abs(float(E["max"][i])), abs(float(E["min"][i])))
                found[p["id"]] = {"project": pid, "support": sid, **q}
        print(f"{pid}: done")

    missing = [g for g in want if g not in found]
    print(f"\nPILE HEAD AXIAL FORCE, GROUP {', '.join(want)}")
    print(f"   {'pile':8s} {'model':12s} {'SLS (kN)':>10s} {'ULS (kN)':>10s}")
    for g in want:
        if g in found:
            f_ = found[g]
            print(f"   {g:8s} {f_['project']:12s} {f_.get('SLS', 0):10,.0f} {f_.get('ULS', 0):10,.0f}")
        else:
            print(f"   {g:8s} {'NOT FOUND':12s}  - not in any description given")
    if missing:
        print(f"   WARNING: {len(missing)} pile(s) of the group are not in the models given, so the group maximum "
              f"below is a LOWER bound: {', '.join(missing)}")

    for ls, drawing in (("SLS", a.sls), ("ULS", a.uls)):
        vals = [(g, found[g][ls]) for g in want if g in found and ls in found[g]]
        if not vals:
            continue
        top = max(vals, key=lambda x: x[1])
        print(f"\n{ls}: group maximum {top[1]:,.0f} kN at {top[0]} ({found[top[0]]['project']})")
        bym = {}
        for g, v in vals:
            bym.setdefault(found[g]["project"], []).append((g, v))
        for pid in sorted(bym):
            b = max(bym[pid], key=lambda x: x[1])
            print(f"   {pid:12s} worst pile in this model alone: {b[0]} {b[1]:,.0f} kN"
                  + ("   <- the group maximum" if b[0] == top[0] else
                     f"   ({100 * (b[1] / top[1] - 1):+.1f}% of the group maximum)"))
        if drawing:
            print(f"   against drawing 0201 table 1's {drawing:,.0f} kN for this range:")
            print(f"      GROUP maximum across both models : {top[1]:10,.0f}   {100 * (top[1] / drawing - 1):+7.1f}%"
                  f"   <- the like-for-like comparison")
            for pid in sorted(bym):
                b = max(bym[pid], key=lambda x: x[1])
                print(f"      {pid} alone ({b[0]})".ljust(42) + f"{b[1]:10,.0f}   "
                      f"{100 * (b[1] / drawing - 1):+7.1f}%")

    print("\nSOFT BENCHMARK (ADR-094): the owner states drawing 0201 table 1 may not be updated for the latest "
          "changes and is only 'close to the actual results', so a few per cent against it is not a finding. "
          "Nothing is adopted and no description is written.")


if __name__ == "__main__":
    main()
