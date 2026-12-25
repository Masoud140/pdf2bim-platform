#!/usr/bin/env python3
"""T10 / A10: is an abutment benchmark row internally consistent with its own other limit state?

    python3 tools/benchmark_ratio_check.py projects/B12452/B12452.bridge.0.2.json
    python3 tools/benchmark_ratio_check.py --json out.json projects/B12452/... projects/B12453/...

Why this exists
---------------
ADR-107 attributed a bounded share of the abutment pile under-read at the six Sydney Gateway abutments to five
to six metres of abutment structure the model does not carry. It explicitly did NOT touch SB01, whose bearing
seats sit 0.53 m BELOW the top of its sill: there is nothing above the sill there, so that explanation cannot
apply, and SB01 keeps an under-read of its own (A1 SLS -25.0 %) with no stack to hold any of it. T10 is that
residue.

Before looking for a cause in the model, this tool asks a question that costs one division and had not been
asked: **does the benchmark agree with itself?** Drawing 0201 table 1 gives, for the same abutment, a design
maximum axial compression at SLS and one at ULS. Those two numbers stand in a ratio, and that ratio is a
property of the load mix and the partial factors - not of the platform. The model's own ratio at the same
abutment is independent of any scale error in it: if the platform were simply light by a third, both of its
numbers would be light by a third and the ratio would be unchanged. So where the benchmark's ratio and the
platform's ratio disagree, the two sides are not describing the same quantity, and the per-cent differences of
the SLS and ULS rows cannot both be like-for-like comparisons.

What it computes
----------------
Per abutment, every figure Direct or from the run:

  * `table 1 ULS/SLS`  - the benchmark's own internal ratio, from `supports[].piles[].design_actions`.
  * `platform ULS/SLS` - the same ratio from the run, at the governing pile head (ADR-103's reading).
  * the **implied SLS**: what the benchmark's SLS value would be if its own ULS value stood in the platform's
    ratio, and what the comparison would then read. This is a DIAGNOSTIC, not a correction: it says how large
    the benchmark's internal inconsistency is in kilonewtons, and no description or comparison row is changed
    by it.
  * every `note` recorded against a `design_actions` row, verbatim. Those notes are where a description records
    a SECOND benchmark for the same quantity (SB01's cites report table 5-5), and a second benchmark that
    disagrees with the drawing is the first thing to look at before attributing a gap to the model.

What it refuses to do
---------------------
  * It does not compare an abutment whose `design_actions` lacks one of the two limit states: a ratio needs both.
  * It adopts nothing, writes no description, and changes no comparison row. Drawing 0201 table 1 remains a SOFT
    benchmark (ADR-094), and the rows stay as they are until the designer settles which value governs.
  * It does not conclude that the platform is right. A benchmark that disagrees with itself tells you the
    comparison is not like for like; it does not tell you which side is wrong.

The pile head reading, the model build and the envelopes are `tools/pile_head_reissue.analyse`, unchanged, so
this tool cannot disagree with the re-issued rows of ADR-103 about what the platform says.
"""
import argparse
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)


def _v(x):
    """The current value of a description field, or the field itself where it is a plain value."""
    if isinstance(x, dict) and "value" in x:
        return x.get("value")
    return x


def _rows(block):
    if block is None:
        return []
    if isinstance(block, dict) and "rows" in block:
        return block["rows"] or []
    if isinstance(block, list):
        return block
    return []


def benchmark(doc):
    """{support id: {"SLS": N, "ULS": N, "M": M, "notes": [...]}} from the descriptions' Direct design_actions.

    Table 1 states one design value per abutment, repeated against every pile of it, so the values are read
    from the piles and checked for agreement: where the piles of one support disagree, that is reported rather
    than silently reduced to one of them.
    """
    out = {}
    for s in _rows(doc.get("supports")) or doc.get("supports") or []:
        sid = _v(s.get("id"))
        seen = {}
        notes = []
        for pile in _rows(s.get("piles")):
            for r in _rows(pile.get("design_actions")):
                cells = r.get("cells") or {}
                ls = cells.get("limit_state")
                if ls is None or cells.get("N") is None:
                    continue
                seen.setdefault(ls, set()).add(float(cells["N"]))
                note = r.get("note")
                if note and note not in notes:
                    notes.append(note)
        rec = {"notes": notes, "disagreement": {}}
        for ls, vals in seen.items():
            rec[ls] = max(vals)
            if len(vals) > 1:
                rec["disagreement"][ls] = sorted(vals)
        if "SLS" in rec or "ULS" in rec:
            out[sid] = rec
    return out


def platform(out_reissue):
    """{support id: {"SLS": (N, pile), "ULS": (N, pile)}} - the governing pile HEAD value per abutment."""
    per = {}
    for pile_id, rec in out_reissue["piles"].items():
        sid = rec["support"]
        for ls in ("SLS", "ULS"):
            if ls not in rec:
                continue
            n = rec[ls]["head_max"]
            cur = per.setdefault(sid, {}).get(ls)
            if cur is None or n > cur[0]:
                per[sid][ls] = (float(n), pile_id)
    return per


def assess(path, density_override=None):
    from tools.pile_head_reissue import analyse
    doc = json.load(open(path if os.path.isabs(path) else os.path.join(ROOT, path)))
    run = analyse(path, density_override)
    bm, pf = benchmark(doc), platform(run)
    rows = []
    for sid in sorted(set(bm) & set(pf)):
        b, p = bm[sid], pf[sid]
        row = {"support": sid, "notes": b["notes"], "disagreement": b["disagreement"],
               "table1": {ls: b.get(ls) for ls in ("SLS", "ULS")},
               "platform": {ls: (p[ls][0] if ls in p else None) for ls in ("SLS", "ULS")},
               "governing_pile": {ls: (p[ls][1] if ls in p else None) for ls in ("SLS", "ULS")}}
        have = all(b.get(ls) for ls in ("SLS", "ULS")) and all(ls in p for ls in ("SLS", "ULS"))
        row["comparable"] = bool(have)
        if have:
            row["table1_ratio"] = b["ULS"] / b["SLS"]
            row["platform_ratio"] = p["ULS"][0] / p["SLS"][0]
            row["ratio_difference_pct"] = 100.0 * (row["table1_ratio"] / row["platform_ratio"] - 1.0)
            row["implied_sls"] = b["ULS"] / row["platform_ratio"]
            row["pct_vs_table1_sls"] = 100.0 * (p["SLS"][0] / b["SLS"] - 1.0)
            row["pct_vs_implied_sls"] = 100.0 * (p["SLS"][0] / row["implied_sls"] - 1.0)
            row["pct_vs_table1_uls"] = 100.0 * (p["ULS"][0] / b["ULS"] - 1.0)
        rows.append(row)
    return {"project": run["project"], "description": path, "abutments": rows}


def report(res):
    print(f"\nBENCHMARK INTERNAL CONSISTENCY — {res['project']}  ({res['description']})")
    print("   table 1's own ULS/SLS ratio against the platform's, at the governing pile HEAD (ADR-103).")
    print("   A ratio that does not match means the two sides are not the same quantity, whatever either is worth.")
    for row in res["abutments"]:
        sid = row["support"]
        if not row["comparable"]:
            print(f"\n   support {sid}: NOT COMPARABLE — design_actions does not carry both limit states "
                  f"(table 1 {row['table1']}, platform {row['platform']}). A ratio needs both; nothing inferred.")
            continue
        t1, pf = row["table1"], row["platform"]
        print(f"\n   support {sid}")
        print(f"      drawing 0201 table 1   SLS {t1['SLS']:>8,.0f}   ULS {t1['ULS']:>8,.0f}   "
              f"ULS/SLS {row['table1_ratio']:.3f}")
        print(f"      platform (pile head)   SLS {pf['SLS']:>8,.0f}   ULS {pf['ULS']:>8,.0f}   "
              f"ULS/SLS {row['platform_ratio']:.3f}"
              f"   (governing {row['governing_pile']['SLS']} / {row['governing_pile']['ULS']})")
        print(f"      ratio difference       {row['ratio_difference_pct']:+.1f} %  "
              f"(the benchmark's internal ratio against the model's)")
        print(f"      comparison as it stands:  SLS {row['pct_vs_table1_sls']:+.1f} %   "
              f"ULS {row['pct_vs_table1_uls']:+.1f} %")
        print(f"      DIAGNOSTIC, nothing adopted: were table 1's own ULS value to stand in the platform's "
              f"ratio, its SLS would be {row['implied_sls']:,.0f} kN")
        print(f"      and the SLS comparison would read {row['pct_vs_implied_sls']:+.1f} % instead of "
              f"{row['pct_vs_table1_sls']:+.1f} %.")
        for ls, vals in (row["disagreement"] or {}).items():
            print(f"      *** the piles of this support carry DIFFERENT table 1 {ls} values: "
                  f"{', '.join(f'{v:,.0f}' for v in vals)} — the largest is used above, and the spread is a "
                  f"finding, not a rounding.")
        for n in row["notes"]:
            print(f"      note recorded against table 1, verbatim: {n}")
    print("\nNothing is adopted, no description is written and no comparison row is changed by this tool. "
          "Drawing 0201 table 1 remains a SOFT benchmark (ADR-094). Where the ratios disagree the comparison is "
          "not like for like, which is a question for the designer and not a licence to move a platform number.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("descriptions", nargs="+")
    ap.add_argument("--json", help="also write the figures to this path")
    ap.add_argument("--density", type=float, default=None,
                    help="concrete density kN/m3 if the description does not carry one")
    a = ap.parse_args()
    results = []
    for d_ in a.descriptions:
        res = assess(d_, a.density)
        report(res)
        results.append(res)
    if a.json:
        json.dump(results, open(a.json, "w"), indent=1)
        print(f"\nwritten: {a.json}")


if __name__ == "__main__":
    main()
