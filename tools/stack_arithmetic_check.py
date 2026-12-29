#!/usr/bin/env python3
"""T28 — re-do the arithmetic of every pier-stack weight the comparison reports state (ADR-121).

    python3 tools/stack_arithmetic_check.py
    python3 tools/stack_arithmetic_check.py --write

Why this and not the bearings. T20's sweep reaches the recorded pile reading differences and T24's the girder
capacities. What is left in the comparison reports is almost all **envelopes** — `Bearing SLS N max`, girder
`M*` / `V*`, pier pile `N` — and an envelope cannot be reached without building a model, which the 600 s ceiling
deliberately will not admit (ADR-113). Checking the bearings was the plan; the bearings turned out to be three
rows, all envelopes, so the plan was wrong and this is the reachable thing instead.

What IS reachable is the **pier stack weight**, because the reports write its derivation out in full:

    P1 blade wall 1.650 x 10.700 x 5.178 m  ->  2,286 kN  ->  762 kN per pile (3 piles)

Volume x density, then a division. Every input is printed and the answer is printed beside it, and **nothing has
ever re-done that arithmetic**. A12 is the action it belongs to: the pier stack was added to every pier pile row
and moved every one of them FURTHER from drawing 0201, so a slip in it would have been read as an engineering
finding rather than a mistake.

**This is NOT an independent route and it is not reported as one.** The dimensions come from the row itself, so
it is arithmetic on the record: it catches a transcription slip, a wrong density, a bad division or a wrong pile
count, and nothing else. The one input taken from outside the row is the **concrete density**, read from the
description's own concrete schedule, so a row stating a density the description does not carry is caught too.

Adopts nothing, writes no description, changes no comparison row.
"""
import argparse
import datetime as _dt
import glob
import json
import math
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)

# "P1 blade wall 1.650 × 10.700 × 5.178 m" / "P3 headstock 1.650 × 1.200 × 13.220 + 2 × Ø1.200 columns 5.072 m"
RE_BOX = re.compile(r"([\d.]+)\s*[×x]\s*([\d.]+)\s*[×x]\s*([\d.]+)")
RE_COLS = re.compile(r"(\d+)\s*[×x]\s*[ØO]([\d.]+)\s*columns?\s*([\d.]+)")
RE_KN = re.compile(r"([\d,]+(?:\.\d+)?)\s*kN")
RE_PILES = re.compile(r"\(\s*(\d+)\s*piles?\s*\)")


def _num(s):
    return float(str(s).replace(",", "").strip())


def density(doc, want=("pier", "sill", "headstock", "wall", "pile", "substructure")):
    """Concrete density from the description's own schedule, and which element row it came from."""
    rows = ((doc.get("concrete") if "concrete" in doc else (doc.get("materials") or {}).get("concrete")) or {})
    rows = rows.get("rows") if isinstance(rows, dict) else rows
    best = None
    for r in rows or []:
        c = r.get("cells") or r
        el = str(c.get("element") or "").strip().lower()
        d = c.get("density")
        if d is None:
            continue
        for w in want:
            if el.startswith(w) or w in el:
                return float(d), el
        if best is None:
            best = (float(d), el)
    return best if best else (None, None)


def harvest(report_path):
    """Every pier-stack weight derivation stated in one report. Nothing is computed here."""
    out = []
    for n, line in enumerate(open(report_path), 1):
        if not line.startswith("|"):
            continue
        c = [x.strip() for x in line.split("|")[1:-1]]
        if len(c) < 3 or not re.match(r"^P\d\b", c[0]):
            continue
        box = RE_BOX.search(c[0])
        if not box:
            continue
        kn = RE_KN.search(c[1])
        if not kn:
            continue
        cols = RE_COLS.search(c[0])
        piles = RE_PILES.search(c[2]) if len(c) > 2 else None
        per = RE_KN.search(c[2]) if len(c) > 2 else None
        out.append({
            "report": os.path.relpath(report_path, ROOT).replace(os.sep, "/"), "line": n,
            "pier": c[0].split()[0], "item": c[0],
            "box_m": tuple(_num(x) for x in box.groups()),
            "columns": (int(cols.group(1)), _num(cols.group(2)), _num(cols.group(3))) if cols else None,
            "stated_total_kN": _num(kn.group(1)),
            "stated_per_pile_kN": _num(per.group(1)) if per else None,
            "stated_piles": int(piles.group(1)) if piles else None,
        })
    return out


def check(rec, gamma):
    """Re-do the stated arithmetic. Volume from the row's own dimensions, density from the description."""
    a, b, c = rec["box_m"]
    v_box = a * b * c
    v_cols = 0.0
    if rec["columns"]:
        n, dia, h = rec["columns"]
        v_cols = n * math.pi / 4.0 * dia ** 2 * h
    v = v_box + v_cols
    w = v * gamma if gamma is not None else None
    out = dict(rec)
    out.update({"volume_m3": v, "volume_box_m3": v_box, "volume_columns_m3": v_cols,
                "density_kNm3": gamma, "computed_total_kN": w})
    if w is None:
        out["total_check"] = "no concrete density in the description — nothing is substituted"
        return out
    d = w - rec["stated_total_kN"]
    out["total_difference_kN"] = d
    out["total_difference_pct"] = 100.0 * d / rec["stated_total_kN"] if rec["stated_total_kN"] else None
    out["total_check"] = "consistent" if abs(d) <= 1.0 else f"INCONSISTENT by {d:+,.1f} kN"
    if rec["stated_per_pile_kN"] and rec["stated_piles"]:
        per = rec["stated_total_kN"] / rec["stated_piles"]
        dp = per - rec["stated_per_pile_kN"]
        out["computed_per_pile_kN"] = per
        out["per_pile_difference_kN"] = dp
        out["per_pile_check"] = ("consistent" if abs(dp) <= 1.0
                                 else f"INCONSISTENT by {dp:+,.1f} kN — the stated total divided by the stated "
                                      f"pile count is not the stated per-pile figure")
    else:
        out["per_pile_check"] = "the row states no per-pile figure or no pile count"
    return out


def describe_for(report_path):
    """A description belonging to the report's project, for the concrete density."""
    project = os.path.basename(os.path.dirname(os.path.dirname(report_path)))
    cands = sorted(glob.glob(os.path.join(ROOT, "projects", project + "*", "*.bridge.0.2.json")))
    return cands[0] if cands else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()

    reports = sorted(glob.glob(os.path.join(ROOT, "projects", "*", "model", "COMPARISON_REPORT*.md")))
    rows = []
    for p in reports:
        recs = harvest(p)
        if not recs:
            continue
        dp = describe_for(p)
        gamma, el = (density(json.load(open(dp))) if dp else (None, None))
        for r in recs:
            r["description"] = os.path.relpath(dp, ROOT) if dp else None
            r["density_from"] = el
            rows.append(check(r, gamma))

    if not rows:
        raise SystemExit("no pier-stack weight derivations found in the comparison reports")

    print(f"\nPIER STACK WEIGHT — the arithmetic the reports state, re-done ({len(rows)} rows)\n")
    print("   THIS IS NOT AN INDEPENDENT ROUTE. The dimensions come from the row itself, so this is arithmetic on")
    print("   the record: it catches a transcription slip, a wrong density, a bad division or a wrong pile count,")
    print("   and nothing else. Only the density comes from outside the row — the description's own schedule.\n")
    print("   pier  dimensions                                   volume      gamma    stated   computed   check")
    for r in rows:
        box = " x ".join(f"{x:.3f}" for x in r["box_m"]) + (" + columns" if r["columns"] else "")
        print(f"   {r['pier']:<5} {box:<42} {r['volume_m3']:8.3f} m3  "
              f"{(r['density_kNm3'] or 0):5.1f}  {r['stated_total_kN']:8,.0f}  "
              f"{(r['computed_total_kN'] or 0):9,.1f}   {r['total_check']}")
    for r in rows:
        if r.get("computed_per_pile_kN") is not None:
            print(f"   {r['pier']:<5} per pile: {r['stated_total_kN']:,.0f} / {r['stated_piles']} = "
                  f"{r['computed_per_pile_kN']:,.1f} against the stated {r['stated_per_pile_kN']:,.0f} kN"
                  f"   -> {r['per_pile_check']}")
    bad = [r for r in rows if str(r["total_check"]).startswith("INCONSISTENT")
           or str(r.get("per_pile_check", "")).startswith("INCONSISTENT")]
    print(f"\n   {len(rows) - len(bad)} of {len(rows)} rows are arithmetically consistent, {len(bad)} are not.")
    for r in bad:
        print(f"      {r['pier']} ({r['report']} line {r['line']}): {r['total_check']} | {r['per_pile_check']}")
    print("\n   Nothing adopted, no description written, no comparison row touched.")

    if a.write:
        project = os.path.basename(os.path.dirname(os.path.dirname(rows[0]["report"])))
        p = os.path.join(ROOT, "projects", project, "check",
                         f"{_dt.date.today().isoformat()}_pier_stack_arithmetic.md")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        L = [f"# Pier stack weight — the stated arithmetic re-done ({project}, {_dt.date.today().isoformat()})",
             "", f"**{len(rows) - len(bad)} of {len(rows)} rows arithmetically consistent.**", "",
             "**This is not an independent route.** The dimensions come from the row itself, so it is arithmetic "
             "on the record: it catches a transcription slip, a wrong density, a bad division or a wrong pile "
             "count, and nothing else. Only the concrete density comes from outside the row — the description's "
             "own schedule. Nothing is adopted and no comparison row is changed.", "",
             "| pier | dimensions | volume | density | stated | re-done | check | per pile |",
             "|---|---|---|---|---|---|---|---|"]
        for r in rows:
            box = " × ".join(f"{x:.3f}" for x in r["box_m"]) + (" + columns" if r["columns"] else "")
            L.append(f"| {r['pier']} | {box} | {r['volume_m3']:.3f} m³ | {r['density_kNm3']} kN/m³ | "
                     f"{r['stated_total_kN']:,.0f} kN | {(r['computed_total_kN'] or 0):,.1f} kN | "
                     f"{r['total_check']} | {r.get('per_pile_check', '—')} |")
        open(p, "w").write("\n".join(L) + "\n")
        print(f"   written: {os.path.relpath(p, ROOT)}")
    sys.exit(2 if bad else 0)


if __name__ == "__main__":
    main()
