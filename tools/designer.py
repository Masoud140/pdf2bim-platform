#!/usr/bin/env python3
"""P9.4 — run the Design engineer role on one girder and write its artefact.

    python3 tools/designer.py projects/B12452/B12452.bridge.0.2.json --girder G01-01 \
        --actions projects/B12452/model/B12452.actions.pkl --project B12452 --allow-proposed

The frozen actions set is REQUIRED and is produced by tools/combined_actions.py. Without it the role refuses:
on tier 1 every evaluated check improves as prestress is removed, so the cheapest tier-1-feasible candidate is
the least-prestressed one the checks admit and it beats the engineer on every compared check while failing
serviceability and strength unevaluated (ADR-125 finding 1).

Caches `build_sections` to --sections, because it is 63 s on B12452 and is invariant to the strand pattern.
Writes nothing to any description. Preliminary - not for construction.
"""
import argparse, json, os, pickle, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("description")
    ap.add_argument("--girder", required=True)
    ap.add_argument("--actions", help="pickled combined_actions (tools/combined_actions.py --pickle)")
    ap.add_argument("--sections", help="cache build_sections here (63 s, invariant to the strand pattern)")
    ap.add_argument("--project", default=None)
    ap.add_argument("--step", type=int, default=2)
    ap.add_argument("--allow-proposed", action="store_true")
    ap.add_argument("--out", default=None, help="write the artefact here instead of projects/<p>/check/")
    a = ap.parse_args()

    from pdf2bim.geometry.bridge import build_geometry
    from pdf2bim.sections.girder import build_sections
    from pdf2bim.model.substructure import build_integrated
    from pdf2bim.agents import designer
    from standards.accessor import Standards

    std = Standards()
    doc = json.load(open(a.description))
    project = a.project or os.path.basename(os.path.dirname(os.path.abspath(a.description)))
    geo = build_geometry(doc, allow_proposed=a.allow_proposed)
    if a.sections and os.path.exists(a.sections):
        S = pickle.load(open(a.sections, "rb"))
    else:
        S = build_sections(doc, geo, allow_proposed=a.allow_proposed)
        if a.sections:
            pickle.dump(S, open(a.sections, "wb"))
    actions = pickle.load(open(a.actions, "rb")) if a.actions else None
    mdl = build_integrated(doc, geo, S, std, allow_proposed=a.allow_proposed) if actions is not None else None

    try:
        res, run = designer.design(doc, geo, S, std, a.girder, actions, mdl=mdl, project=project,
                                  allow_proposed=a.allow_proposed, root=ROOT, step=a.step)
    except designer.NoActionsSet as exc:
        print("REFUSED:", exc, file=sys.stderr)
        return 2

    md = designer.report_markdown(res, run)
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)) or ".", exist_ok=True)
        open(a.out, "w").write(md)
        run.note_artefact(a.out)
        out = a.out
    else:
        out = designer.write_artefact(res, run, root=ROOT, project=project)
    run.finish()
    rec = run.write_record(root=ROOT)
    v = res["conservatism"]
    print(f"{a.girder}: acceptance {'PASS' if v['pass'] else 'FAIL'} ({v['why']}), "
          f"feasible {res['feasible']}, queries {len(res['queries'])}")
    print("artefact:", out)
    print("run record:", rec)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
