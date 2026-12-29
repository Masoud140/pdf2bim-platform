#!/usr/bin/env python3
"""P9.3 — score a proposed extraction against a bridge already extracted by hand (plan §4 row P9.3; ADR-113).

    python3 tools/extractor.py --project B12459-S1 --proposed run/proposed.json
    python3 tools/extractor.py --project B12459-S1 --proposed run/proposed.json --write

`--proposed` is the output of the existing extraction pipeline — `pdf2bim/extract/reader.py` proposes from one
drawing page and `pdf2bim/extract/verify.py` decides, so by the time a value reaches this tool it has either a
checked quote or a rejection reason. The file is a JSON object:

    {"values":  [{"path": "deck.width", "value": 12.4, "tag": "Direct",
                  "quote": "OVERALL DECK WIDTH 12.4", "page": 7,
                  "unverifiable": ""},            # set by verify.py, never by the proposer
                 ...],
     "queries": ["materials.fc_deck", ...]}        # every field the run could not read, raised rather than dropped

**This tool states no engineering number.** It counts: recall of the hand extraction's Direct values, invented
values (bar zero), silent omissions (bar zero), and — listed separately and never netted off anything —
disagreements between two readings of the same drawing, which are the engineer's to settle.

The run goes through the P9.0 harness, so the role's allowlist, its forbidden-output contract and its compute
ceiling apply, and the run is recorded under `projects/<project>/agent_runs/` whether it passes or fails.
"""
import argparse
import datetime as _dt
import glob
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)

from pdf2bim.agents import extractor as E  # noqa: E402
from pdf2bim.agents import harness as H    # noqa: E402


def _description(project):
    """The hand-extracted description of one project. Nothing is guessed about the layout: it is globbed."""
    for pat in (os.path.join(ROOT, "projects", project, f"{project}.bridge.0.2.json"),
                os.path.join(ROOT, "projects", project, "*.bridge.0.2.json")):
        hit = sorted(glob.glob(pat))
        if hit:
            return hit[0]
    raise SystemExit(f"no hand-extracted description found for project {project!r} under projects/{project}/")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", required=True, help="e.g. B12459-S1")
    ap.add_argument("--proposed", required=True, help="JSON from the extraction pipeline (see the docstring)")
    ap.add_argument("--write", action="store_true", help="write the artefact under projects/<project>/check/")
    ap.add_argument("--ceiling", type=float, default=H.DEFAULT_CEILING_S)
    a = ap.parse_args()

    desc = _description(a.project)
    raw = json.load(open(a.proposed))
    if not isinstance(raw, dict) or "values" not in raw:
        raise SystemExit(f"{a.proposed}: expected a JSON object with a 'values' list — see the docstring")

    proposed = [E.Proposed(path=v["path"], value=v.get("value"), tag=str(v.get("tag", "")),
                           quote=v.get("quote", "") or "", expression=v.get("expression", "") or "",
                           page=v.get("page"), unverifiable=v.get("unverifiable", "") or "")
                for v in raw["values"]]
    queries = tuple(raw.get("queries") or ())

    run = H.Run(role=H.EXTRACTOR, project=a.project, ceiling_s=a.ceiling, root=ROOT)
    run.note_input(desc).note_input(a.proposed)

    hand = run.call("pdf2bim.agents.extractor.flatten_description",
                    E.flatten_description, json.load(open(desc)))
    score = run.call("pdf2bim.agents.extractor.score_extraction",
                     E.score_extraction, proposed, hand, queries, a.project)
    md = run.call("pdf2bim.agents.extractor.report_markdown", E.report_markdown, score)

    out = None
    if a.write:
        d = os.path.join(ROOT, "projects", a.project, "check")
        os.makedirs(d, exist_ok=True)
        out = os.path.join(d, f"{_dt.datetime.now(_dt.timezone.utc):%Y-%m-%d}_extraction_score.md")
        open(out, "w").write(md)
        run.note_artefact(out)
    else:
        # The harness requires the artefact the role is contracted to produce. Without --write it is still
        # produced, to a path the run records, so a dry run is a run and not an exception to the contract.
        run.note_artefact(H.EXTRACTOR.artefact)

    print(md)
    r = score.recall
    print(f"ACCEPTANCE (plan §4 row P9.3): {'PASS' if score.passed else 'FAIL'} — "
          f"invented {len(score.invented)} (bar 0), silent omissions {len(score.silent_omissions)} (bar 0); "
          f"recall {score.direct_recalled}/{score.direct_in_hand}"
          + (f" ({r:.1%})" if r is not None else "") + ", reported not as a pass condition")
    if score.disagreements:
        print(f"   {len(score.disagreements)} disagreement(s) between two readings of the same drawing — "
              f"listed for the engineer, netted off nothing")
    try:
        rec = run.finish().write_record()
        print(f"   run recorded: {os.path.relpath(rec, ROOT)}")
    except Exception as exc:                                    # a recording failure must not be silent
        print(f"   run NOT recorded: {type(exc).__name__}: {exc}", file=sys.stderr)
    if out:
        print(f"   artefact: {os.path.relpath(out, ROOT)}")
    return 0 if score.passed else 1


if __name__ == "__main__":
    sys.exit(main())
