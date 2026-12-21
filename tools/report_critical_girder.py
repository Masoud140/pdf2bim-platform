#!/usr/bin/env python3
"""T3 / A05: compare the report's own critical girder, not a bridge-wide or set-wide envelope.

    python3 tools/report_critical_girder.py --report-M 15924 --report-table "4-6 (SB01/SB02/SB03)" \
        projects/B12452/B12452.bridge.0.2.json projects/B12453/B12453.bridge.0.2.json

Why. Several report tables give ONE value for a whole SET of bridges - RPT-000001 table 4-6 is "the critical
element over SB01 / SB02 / SB03" - and the platform has been comparing each modelled bridge's own girder against
it. That is not like for like in two separate ways:

  * ACROSS bridges: if the report's critical girder is on SB01, then SB02's own girder is simply a smaller member
    and reads low against it. The difference is scope, not accuracy, and it should not be carried as a gap.
  * WITHIN a bridge: the platform's "largest of the bridge" can be an edge girder with modelling geometry the
    report's critical girder does not have - on SB41 WB the south edge girder 41B-S1-01 carries a 3.9 m overhang
    that does not exist, which is why that comparison reads +22.4 % where the report's own 41B-S1-09 reads -2.2 %.

So this tool prints the ULS sagging M* and the largest |V| for EVERY girder of every description given, says which
girder is critical in each bridge and which bridge is critical across the set, and sets the report's single value
against the set maximum rather than against each bridge. It names the girder, so the comparison can be re-stated
against a named member instead of an envelope.

What it does NOT do. It cannot read the report. Which girder the report's number is for is the report's to say,
and where the report names one (SB42 42-S1-05, SB41 EB 41A-S3-04, SB41 WB 41B-S1-09) that name is already in the
comparison file and should be passed with --girder. Where it names none, this tool says which member the platform
would put there and how far apart the candidates are, which is evidence about the scope question, not an answer to
it. Nothing is adopted and no description is written. Standards entries remain code-extracted-unverified.
"""
import argparse
import json
import os
import sys

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)


def girder_demands(doc, geo, S, mdl, CA, names):
    """{girder id: {"M": largest sagging M*, "M_at": chainage, "V": largest |V|, "V_at": chainage}}."""
    from pdf2bim.design.girder_design import _element_ends
    E = CA["envelopes"]["ULS"]
    ix = {n: i for i, n in enumerate(names)}
    out = {}
    for g in geo["girders"]:
        gid = g["id"]
        try:
            ends = _element_ends(CA, mdl, geo, gid)
        except Exception:
            continue
        best_m = best_v = None
        for ch, _i, el, end in ends:
            im = ix.get(("G", el, f"M{end}"))
            if im is not None:
                v = float(E["max"][im])
                if best_m is None or v > best_m[0]:
                    best_m = (v, ch, E["gmax"][im])
            iv = ix.get(("G", el, f"V{end}"))
            if iv is not None:
                v = max(abs(float(E["max"][iv])), abs(float(E["min"][iv])))
                if best_v is None or v > best_v[0]:
                    best_v = (v, ch)
        if best_m:
            out[gid] = {"M": best_m[0], "M_at": best_m[1], "row": best_m[2],
                        "V": (best_v or (None, None))[0], "V_at": (best_v or (None, None))[1]}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("descriptions", nargs="+")
    ap.add_argument("--report-M", type=float, default=None, help="the report's single tabulated girder ULS M* (kNm)")
    ap.add_argument("--report-table", default="", help="which table it comes from, for the printout")
    ap.add_argument("--girder", action="append", default=[],
                    help="the report's OWN critical girder where the report names one, as id or project:id; "
                         "repeatable")
    a = ap.parse_args()

    from pdf2bim.geometry.bridge import build_geometry
    from pdf2bim.sections.girder import build_sections
    from pdf2bim.model.substructure import build_integrated
    from pdf2bim.model.combinations import combined_actions
    from standards.accessor import Standards

    std = Standards()
    named = {}
    for s_ in a.girder:
        k, _, v = s_.rpartition(":")
        named.setdefault(k or None, []).append(v)

    all_rows = []
    for d_ in a.descriptions:
        p_ = d_ if os.path.isabs(d_) else os.path.join(ROOT, d_)
        pid = os.path.basename(os.path.dirname(p_))
        doc = json.load(open(p_))
        geo = build_geometry(doc, allow_proposed=True)
        S = build_sections(doc, geo, allow_proposed=True)
        mdl = build_integrated(doc, geo, S, std, allow_proposed=True)
        CA = combined_actions(doc, geo, S, mdl, std, allow_proposed=True)
        D = girder_demands(doc, geo, S, mdl, CA, CA["names"])
        for gid, q in D.items():
            all_rows.append({"project": pid, "girder": gid, **q})
        print(f"{pid}: {len(D)} girders")

    if not all_rows:
        raise SystemExit("no girder demands found")

    print()
    byp = {}
    for r in all_rows:
        byp.setdefault(r["project"], []).append(r)

    print("GIRDER BY GIRDER, ULS SAGGING M* AND LARGEST |V| (platform, this run)")
    for pid in sorted(byp):
        rows = sorted(byp[pid], key=lambda r: -r["M"])
        crit = rows[0]
        print(f"\n   {pid} - critical girder by M*: {crit['girder']} ({crit['M']:,.0f} kNm "
              f"at chainage {crit['M_at']:.2f})")
        print(f"      {'girder':16s} {'M* (kNm)':>10s} {'at':>8s} {'|V| (kN)':>10s} {'vs this bridge':>15s}")
        for r in rows:
            print(f"      {r['girder']:16s} {r['M']:10,.0f} {r['M_at']:8.2f} "
                  f"{(r['V'] or 0):10,.0f} {100 * (r['M'] / crit['M'] - 1):+14.1f}%")
        spread = 100 * (rows[0]["M"] / rows[-1]["M"] - 1) if rows[-1]["M"] else float("inf")
        print(f"      spread across the bridge's girders: {spread:+.1f} % "
              f"({rows[-1]['girder']} to {rows[0]['girder']})")

    top = max(all_rows, key=lambda r: r["M"])
    print(f"\nACROSS THE SET: the platform's largest girder M* is {top['girder']} on {top['project']} "
          f"({top['M']:,.0f} kNm)")
    for pid in sorted(byp):
        c = max(byp[pid], key=lambda r: r["M"])
        mark = "  <- set critical" if pid == top["project"] else ""
        print(f"   {pid:10s} critical {c['girder']:16s} {c['M']:10,.0f} kNm   "
              f"{100 * (c['M'] / top['M'] - 1):+7.1f}% of the set maximum{mark}")

    if a.report_M:
        print(f"\nAGAINST THE REPORT'S SINGLE VALUE {a.report_M:,.0f} kNm"
              + (f"  (table {a.report_table})" if a.report_table else ""))
        print(f"   {'comparison':52s} {'platform':>10s} {'vs report':>10s}")
        print(f"   {'SET maximum (like for like with a set-wide value)':52s} {top['M']:10,.0f} "
              f"{100 * (top['M'] / a.report_M - 1):+9.1f}%   <- the comparison to carry")
        for pid in sorted(byp):
            c = max(byp[pid], key=lambda r: r["M"])
            print(f"   {('this bridge alone: ' + pid + ' ' + c['girder']):52s} {c['M']:10,.0f} "
                  f"{100 * (c['M'] / a.report_M - 1):+9.1f}%"
                  + ("" if pid == top["project"] else "   (not the set's critical bridge)"))
        for pid, gids in named.items():
            for gid in gids:
                r = next((x for x in all_rows if x["girder"] == gid and (pid is None or x["project"] == pid)), None)
                if r:
                    print(f"   {('the report NAMES this girder: ' + r['girder']):52s} {r['M']:10,.0f} "
                          f"{100 * (r['M'] / a.report_M - 1):+9.1f}%   <- use this where the report names one")

    print("\nWhich girder the report's number is for is the report's to say; where it names one, pass --girder and "
          "that line is the comparison. Where it names none, the set maximum is the only like-for-like reading of "
          "a set-wide value, and a single bridge's own girder is not. Nothing is adopted and no description is "
          "written. Standards entries remain code-extracted-unverified.")


if __name__ == "__main__":
    main()
