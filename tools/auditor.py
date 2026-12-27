#!/usr/bin/env python3
"""P9.2 — the like-for-like auditor over the comparison reports (plan §4 row P9.2; harness ADR-113).

    python3 tools/auditor.py                                   # audit every comparison report, print the roll-up
    python3 tools/auditor.py --project B12452 --write          # one project, write the audit under check/

One question of every comparison row: are the two sides the same quantity, on the same member, at the same
location, over the same scope? Evidence row 3 of `docs/P9_AGENT_IMPLEMENTATION_PLAN.md` is that most apparent
gaps on this project turned out to be SCOPE rather than accuracy, and each time the platform's number and the
benchmark were both right while the comparison was not.

**It states no engineering number of its own.** Every flag it raises carries the verbatim text from the record
that produced it. It accepts nothing, writes no description, changes no comparison row, and never says whether a
difference is acceptable — that is the engineer's, and a flag only says the comparison does not yet mean what it
appears to mean.
"""
import argparse
import datetime as _dt
import glob
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)

from pdf2bim.agents import auditor as A  # noqa: E402
from pdf2bim.agents import harness as H  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default=None)
    ap.add_argument("--write", action="store_true", help="write the audit under projects/<id>/check/")
    ap.add_argument("--ceiling", type=float, default=H.DEFAULT_CEILING_S)
    ap.add_argument("--json", default=None)
    a = ap.parse_args()

    paths = sorted(glob.glob(os.path.join(ROOT, "projects", "*", "model", "COMPARISON_REPORT*.md")))
    if a.project:
        paths = [p for p in paths if os.path.basename(os.path.dirname(os.path.dirname(p))) == a.project]
    if not paths:
        raise SystemExit("no comparison reports found to audit")

    allrows, raw = 0, []
    print(f"\nLIKE-FOR-LIKE AUDIT — {len(paths)} comparison reports\n")
    for path in paths:
        project = os.path.basename(os.path.dirname(os.path.dirname(path)))
        run = H.Run(role=H.AUDITOR, project=project, ceiling_s=a.ceiling, root=ROOT).note_input(path)
        audited = run.call("pdf2bim.agents.auditor.audit_report", A.audit_report, path)
        md = run.call("pdf2bim.agents.auditor.report_markdown", A.report_markdown, audited, project)
        flagged = [(r, f) for r, f in audited if f]
        openrows = [(r, [f for f in fl if f.open]) for r, fl in audited if any(f.open for f in fl)]
        allrows += len(audited)
        print(f"   {project:<10} {os.path.basename(path):<32} {len(openrows):>2} OPEN of {len(audited):>2} rows "
              f"({len(flagged) - len(openrows)} resolved in the record)")
        for r, fl in openrows:
            print(f"        {r.item[:52]:<52} {', '.join(f.kind for f in fl)}")
            raw.append({"project": project, "report": os.path.relpath(path, ROOT), "line": r.line,
                        "item": r.item, "reference": r.reference, "platform": r.platform, "where": r.where,
                        "difference": r.difference,
                        "flags": [{"kind": f.kind, "side": f.side, "says": f.says, "evidence": f.evidence,
                                   "resolved_by": f.resolved_by} for f in fl]})
        if a.write and flagged:
            # A project can hold more than one comparison report (B12459 has the span one and the continuous
            # one), so the report's own name goes in the filename: otherwise the second audit silently
            # overwrites the first and only one of the two is ever read.
            stem = os.path.splitext(os.path.basename(path))[0].lower().replace("comparison_report", "").strip("_")
            out = os.path.join(ROOT, "projects", project, "check",
                               f"{_dt.date.today().isoformat()}_like_for_like_audit"
                               + (f"_{stem}" if stem else "") + ".md")
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, "w").write(md)
            run.note_artefact(out).finish()
            rec = run.write_record(root=ROOT)
            print(f"        written: {os.path.relpath(out, ROOT)}   run record: {os.path.relpath(rec, ROOT)}")
        else:
            run.finish(require_artefact=False)

    kinds = {}
    for r in raw:
        for f in r["flags"]:
            kinds[f["kind"]] = kinds.get(f["kind"], 0) + 1
    openflags = sum(1 for r in raw for f in r["flags"] if f["resolved_by"] is None)
    donefl = sum(1 for r in raw for f in r["flags"] if f["resolved_by"] is not None)
    print(f"\n   {len(raw)} of {allrows} rows carry a scope flag: {openflags} OPEN, {donefl} resolved in the "
          f"record" + (f"   ({', '.join(f'{k} {v}' for k, v in sorted(kinds.items()))})" if kinds else ""))
    print("   Only the OPEN ones are a worklist. A resolved one is classified, not dropped: its note states what "
          "was done\n   and cites the decision, so the resolution can be checked.")
    print("\n   A flag is NOT a statement that the platform is right or that the gap is not real. It says the\n"
          "   comparison does not yet mean what it appears to mean. No number here is the auditor's own, nothing\n"
          "   is adopted, and whether a difference is acceptable remains the engineer's.")
    if a.json:
        json.dump(raw, open(a.json, "w"), indent=1)
        print(f"   raw: {a.json}")


if __name__ == "__main__":
    main()
