#!/usr/bin/env python3
"""P8.3 — sweep the design engine over one girder and print the feasible set. ADR-125.

    python3 tools/design_engine.py projects/B12452/B12452.bridge.0.2.json --girder G01-01 --allow-proposed

Tier 1 without --actions (transfer, debonding, development, cover) and tier 2 with it. A TIER-1 SWEEP IS NOT A
DESIGN: every check it evaluates improves as prestress is removed, so the cheapest feasible candidate is the
least-prestressed one the checks admit (ADR-125 finding 1). The acceptance test refuses to run on tier 1 and
this tool says so rather than printing a verdict.
"""
import argparse, json, os, pickle, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("description"); ap.add_argument("--girder", required=True)
    ap.add_argument("--actions"); ap.add_argument("--sections"); ap.add_argument("--step", type=int, default=2)
    ap.add_argument("--allow-proposed", action="store_true")
    a = ap.parse_args()
    from pdf2bim.geometry.bridge import build_geometry
    from pdf2bim.sections.girder import build_sections
    from pdf2bim.model.substructure import build_integrated
    from pdf2bim.design import engine
    from standards.accessor import Standards
    std = Standards()
    doc = json.load(open(a.description))
    geo = build_geometry(doc, allow_proposed=a.allow_proposed)
    if a.sections and os.path.exists(a.sections):
        S = pickle.load(open(a.sections, "rb"))
    else:
        S = build_sections(doc, geo, allow_proposed=a.allow_proposed)
        if a.sections:
            pickle.dump(S, open(a.sections, "wb"))
    actions = pickle.load(open(a.actions, "rb")) if a.actions else None
    mdl = build_integrated(doc, geo, S, std, allow_proposed=a.allow_proposed) if actions is not None else None
    res = engine.feasible_set(doc, geo, S, std, a.girder, actions=actions, mdl=mdl,
                             allow_proposed=a.allow_proposed, step=a.step)
    print(f"tier {res['tier']}: {res['tier_note']}")
    print(f"{'n':>4} {'feasible':<9} {'governing':<26} {'u':>8}  failed")
    for r in res["candidates"]:
        u = r["governing_u"]
        print(f"{r['candidate']['n_strands']:>4} {str(r['feasible']):<9} {(r['governing_check'] or '-'):<26} "
              f"{('%.3f' % u) if u is not None else '-':>8}  {','.join(r['failed'])}")
    e = res["engineer"]
    print(f"\nas-drawn ({e['candidate']['n_strands']} strands): feasible={e['feasible']} "
          f"failed={e['failed']} governing={e['governing_check']}")
    print("feasible counts:", res["feasible"])
    if not res["selection_is_a_design"]:
        print("\nNOT A DESIGN:", res["selection_caveat"])
    nm = [k for k, ok in (res["monotone_in"] or {}).items() if ok is False]
    if nm:
        print("search order NOT monotone in:", ", ".join(nm))
    v = engine.conservatism(res)
    print(f"\nacceptance ({res['adr']}): {'PASS' if v['pass'] else 'FAIL'} ({v['why']})")
    for r in v["rows"]:
        print("   %-26s platform %.3f  engineer %.3f  margin %+.3f  %s"
              % (r["check"], r["platform"], r["engineer"], r["margin"],
                 "" if r["no_less_conservative"] else "LESS CONSERVATIVE"))
    if v.get("detail"):
        print("  ", v["detail"])
    print("not compared:", ", ".join(v["not_compared"]) or "-")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
