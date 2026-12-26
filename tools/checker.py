#!/usr/bin/env python3
"""P9.1 — run the Checker against one recorded result (ADR-111).

    python3 tools/checker.py --route shaft_self_weight_arithmetic \
        --subject A01-11 --recorded 407 --unit kN \
        --source "docs/A10_SHARED_ABUTMENT_GROUP.md, ADR-103" \
        projects/B12452/B12452.bridge.0.2.json

    python3 tools/checker.py --list

The Checker is given a description and ONE recorded figure, reaches the same quantity by an independent route, and
reports agreement or disagreement with both figures attached. It is handed the description only — the route cannot
see the recorded figure — and it writes nothing but its own report. See `pdf2bim/agents/checker.py` for the
contract and `docs/P9_AGENT_IMPLEMENTATION_PLAN.md` §3 for why this role is built before the design engine.

`--write` puts the report at `projects/<id>/check/<date>_<quantity>.md`. Without it the report goes to stdout and
nothing is written at all.
"""
import argparse
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)

from pdf2bim.agents import checker as C  # noqa: E402
from pdf2bim.agents import harness as H  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("description", nargs="?")
    ap.add_argument("--route")
    ap.add_argument("--subject", default="", help="what the claim is about, e.g. a pile id")
    ap.add_argument("--recorded", type=float, default=None, help="the recorded figure under test")
    ap.add_argument("--unit", default="kN")
    ap.add_argument("--source", default="", help="where the recorded figure came from")
    ap.add_argument("--tolerance", type=float, default=1.0, help="agreement tolerance, per cent (default 1.0)")
    ap.add_argument("--write", action="store_true", help="write the report under projects/<id>/check/")
    ap.add_argument("--list", action="store_true", help="list the registered independent routes")
    ap.add_argument("--ceiling", type=float, default=None,
                    help=f"per-run compute ceiling in seconds (P9.0 default {H.DEFAULT_CEILING_S:g})")
    a = ap.parse_args()
    if a.ceiling is None:
        a.ceiling = H.DEFAULT_CEILING_S

    if a.list:
        print("\nRegistered independent routes\n")
        for name, r in sorted(C.ROUTES.items()):
            print(f"  {name}\n      quantity: {r.quantity}\n      {r.describes}\n")
        return
    if not a.description or not a.route:
        ap.error("give a description and --route (or --list)")
    if a.route not in C.ROUTES:
        ap.error(f"unknown route {a.route!r}; --list shows the registered ones")

    rt = C.ROUTES[a.route]
    path = a.description if os.path.isabs(a.description) else os.path.join(ROOT, a.description)
    doc = json.load(open(path))
    project = os.path.basename(os.path.dirname(path))
    claim = C.Claim(quantity=rt.quantity, recorded=a.recorded, unit=a.unit,
                    source=a.source or "not stated", subject=a.subject, tolerance_pct=a.tolerance)

    # Every Checker run goes through the P9.0 harness (ADR-113), so the allowlist, the compute ceiling and the
    # run record apply by construction rather than by remembering to ask for them.
    run = H.Run(role=H.CHECKER, project=project, ceiling_s=a.ceiling, root=ROOT).note_input(path)
    out = run.call("pdf2bim.agents.checker.check", C.check, claim, rt, doc)
    md = run.call("pdf2bim.agents.checker.report_markdown", C.report_markdown, out, project)
    print(md)
    if a.write:
        p = C.report_path(project, f"{rt.quantity} {a.subject}".strip(), root=ROOT)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w").write(md)
        run.note_artefact(p).finish()
        rp = run.write_record(root=ROOT)
        print(f"written: {os.path.relpath(p, ROOT)}")
        print(f"run record: {os.path.relpath(rp, ROOT)}")
    else:
        run.finish(require_artefact=False)
    sys.exit(0 if out["verdict"] != C.DISAGREE else 2)


if __name__ == "__main__":
    main()
