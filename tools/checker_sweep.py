#!/usr/bin/env python3
"""T20 — put the platform's OWN recorded pile figures to the Checker in bulk (P9.1, ADR-111; harness ADR-113).

    python3 tools/checker_sweep.py                      # sweep, print the roll-up, write nothing
    python3 tools/checker_sweep.py --write              # also write one report per project under check/
    python3 tools/checker_sweep.py --project B12461     # one project only

Why this exists, and it is the whole point of the run. P9.1's acceptance test is met for a claim PUT TO the
Checker: three known results were reproduced from outside the producing tool and a seeded defect was caught
(ADR-112). What that does NOT cover is a wrong figure nobody puts to it. The Checker does not sweep the
repository; which claims get checked has been a human's choice every time, and `docs/NEXT_SESSION.md` carries
that as the residual risk. This tool is the sweep: it harvests recorded figures from the committed record and
runs every one of them through the Checker without anyone choosing which.

What it harvests. Every re-issued pile row in every `projects/*/model/COMPARISON_REPORT*.md` carries three
figures of its own: the head reading in the Platform column, the superseded whole-pile maximum, and the
difference between them, stated in the note as the shaft's own weight. Those are comparison rows — the platform's
published answers against a drawing — and they are exactly the figures nothing has ever checked in bulk.

Two different kinds of check are run on each row, and they are reported separately because they prove different
things:

  * **An independent route (the Checker).** The stated difference is put to
    `pile_reading_difference_arithmetic`, which reaches what that difference MUST be from the pile's own Direct
    diameter and levels, the pile concrete density and the limit state's DLc factor from the standards registry.
    It builds no model and imports nothing from the model layer, so it cannot inherit the reading rule it checks.
  * **A record-consistency check.** Whether the row's own three numbers add up: whole-pile - head = difference.
    This is arithmetic on the record, NOT an independent route, and it is labelled as such everywhere it appears.
    It catches a row edited by hand into disagreeing with itself, which a route cannot see.

**The girder capacity rows (T24, added 2026-12-28).** Every recorded `phiMu at mid-span` row is swept too, by
`phimu_approximate_method` — AS 5100.5 Cl 8.1.8's approximate method against the platform's strain-compatibility
figure. Two things differ from the pile rows and both are reported rather than smoothed over:

  * **The verdict is WITHHELD on these rows.** Two different methods legitimately differ by more than an
    arithmetic reproduction does, and what counts as agreement between them is an engineering judgement. The
    claim therefore carries no agreement band: the difference is computed and printed, and no AGREE or DISAGREE
    is stated. Choosing a band so that a check passes is the same defect as changing a number to suit a report.
  * **Most of these rows cannot be reached at all**, and the refusals are the finding. The approximate method
    needs an effective deck width, no description in this set records one (`top_flange_width` is
    Missing-Flagged), and an edge girder would need the deck overhang (`edge_flange_setback`, also
    Missing-Flagged). The route refuses rather than supplying either.

The sweep adopts nothing, writes no description, changes no comparison row and accepts no value. A disagreement
it finds is a finding for the Query Register and for a person, exactly as a single check's is.
"""
import argparse
import datetime as _dt
import glob
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)

from pdf2bim.agents import checker as C  # noqa: E402
from pdf2bim.agents import harness as H  # noqa: E402

# "... the whole-pile maximum this row used to carry was 3,175 kN at the toe, 307 kN higher, which is the shaft's
# own weight". Both figures are recorded, and the second is the one an independent route can reach.
RE_DIFF = re.compile(r"whole-pile maximum this row used to carry was ([\d,]+) kN at the toe,\s*"
                     r"([\d,]+) kN higher")
RE_LS = re.compile(r"Pile (SLS|ULS) N max")
# The Where column names the governing pile and the load case: "A-03 SLS-S-0091".
# The Where column names the governing pile or girder, sometimes with a load case after it ("A-03
# SLS-S-0091") and sometimes alone ("G01-02"), so the separator must be whitespace OR the end of the cell.
RE_WHERE = re.compile(r"^\s*([A-Za-z0-9][\w\-]*)(?:\s|$)")


def _num(s):
    return float(str(s).replace(",", "").strip())


def _cells(line):
    parts = line.split("|")
    return [p.strip() for p in parts[1:-1]] if len(parts) > 2 else []


def harvest(report_path):
    """Every re-issued pile row of one comparison report, as recorded claims. Nothing is computed here."""
    out = []
    for n, line in enumerate(open(report_path), 1):
        if not line.startswith("| Pile ") or "N max" in line is None:
            continue
        if "N max" not in line:
            continue
        m, ls = RE_DIFF.search(line), RE_LS.search(line)
        if not (m and ls):
            continue
        c = _cells(line)
        if len(c) < 5:
            continue
        w = RE_WHERE.match(c[4])
        if not w:
            continue
        try:
            head = _num(c[3])
        except ValueError:
            head = None
        out.append({
            "report": os.path.relpath(report_path, ROOT).replace(os.sep, "/"),
            "line": n,
            "item": c[0],
            "limit_state": ls.group(1),
            "pile": w.group(1),
            "head_recorded": head,
            "whole_pile_recorded": _num(m.group(1)),
            "difference_recorded": _num(m.group(2)),
        })
    return out


# "| Girder ULS capacity phiMu at midspan (kNm) | 17,057 | report table 4-6 | 14,486 | G01-02 | -15.1 % |" and
# "| 42-S1-05 phiMu at mid-span (kNm) | 15,726 | ... | 13,484 | t = 0.50, ... |". The PLATFORM figure is the
# claim — the platform's own recorded result — not the report's, exactly as for the pile rows.
RE_PHIMU = re.compile("(?:\u03c6Mu|phiMu)\\s*(?:at\\s*)?mid-?span", re.I)


def harvest_girders(report_path):
    """Every recorded girder mid-span capacity row of one report. Nothing is computed here."""
    out = []
    for n, line in enumerate(open(report_path), 1):
        if not line.startswith("|") or not RE_PHIMU.search(line):
            continue
        c = _cells(line)
        if len(c) < 5:
            continue
        try:
            platform = _num(c[3])
        except ValueError:
            continue                                    # an em dash: the row records no platform figure
        # The girder is named either in the Where column (G01-02) or at the start of the Item (42-S1-05 phiMu...).
        g = RE_WHERE.match(c[4])
        gid = g.group(1) if g and not c[4].lstrip().startswith("t =") else None
        if gid is None:
            m = re.match(r"\s*([A-Za-z0-9][\w\-]*)(?:\s|$)", c[0])
            gid = m.group(1) if m else None
        if gid is None or gid.lower() in ("girder", "run"):
            continue
        out.append({
            "report": os.path.relpath(report_path, ROOT).replace(os.sep, "/"),
            "line": n, "item": c[0], "kind": "girder_phimu", "girder": gid,
            "platform_recorded": platform,
            "reference": c[1],
        })
    return out


def descriptions():
    """Every description in the repository, and which pile ids it holds. Built by reading, not by a naming rule,
    because a report's project (B12459) and the description that holds its piles (B12459-S1) are not the same
    folder and a guess would quietly sweep the wrong model."""
    out = {}
    for p in sorted(glob.glob(os.path.join(ROOT, "projects", "*", "*.bridge.0.2.json"))):
        try:
            doc = json.load(open(p))
        except Exception:
            continue
        ids = set()
        sup = doc.get("supports")
        for s in (sup.get("rows") if isinstance(sup, dict) else sup) or []:
            pr = s.get("piles") or {}
            for q in (pr.get("rows") if isinstance(pr, dict) else pr) or []:
                i = q.get("id")
                ids.add(i.get("value") if isinstance(i, dict) else i)
        if ids:
            out[p] = ids
    return out


def locate(pile, project, docs):
    """The description(s) holding `pile`, preferring one whose folder starts with the report's project."""
    hits = [p for p, ids in docs.items() if pile in ids]
    near = [p for p in hits if os.path.basename(os.path.dirname(p)).startswith(project)]
    return near or hits


def sweep(claims, docs, ceiling, write, root=ROOT):
    """One harness run per project. Every Checker call goes through the harness, so the allowlist, the ceiling
    and the run record apply by construction rather than by remembering to ask for them."""
    by_project = {}
    for c in claims:
        by_project.setdefault(c["report"].split("/")[1], []).append(c)

    results, runs = [], []
    for project, rows in sorted(by_project.items()):
        run = H.Run(role=H.CHECKER, project=project, ceiling_s=ceiling, root=root)
        lines = []
        for c in rows:
            rec = dict(c)
            rec["project"] = project
            paths = locate(c["pile"], project, docs) if "pile" in c else []

            if c.get("kind") == "girder_phimu":
                results.append(_sweep_girder(run, c, project, root))
                lines.append(results[-1])
                continue

            # (a) the record-consistency check — arithmetic on the row's own numbers, NOT an independent route.
            if c["head_recorded"] is None:
                rec["record_check"] = "no head figure in the Platform column"
            else:
                d = c["whole_pile_recorded"] - c["head_recorded"]
                rec["record_difference"] = d
                rec["record_check"] = ("consistent" if abs(d - c["difference_recorded"]) <= 1.0
                                       else f"INCONSISTENT by {d - c['difference_recorded']:+,.0f} kN")

            # (b) the independent route.
            if not paths:
                rec["verdict"] = C.CANNOT_EVALUATE
                rec["reason"] = (f"pile {c['pile']!r} is in no description in this repository, so no independent "
                                 f"route can reach it")
                results.append(rec)
                continue
            if len(paths) > 1:
                rec["note"] = ("the pile id appears in more than one description: "
                               + ", ".join(os.path.relpath(p, root) for p in paths))
            path = paths[0]
            run.note_input(path)
            doc = json.load(open(path))
            claim = C.Claim(quantity="pile whole-pile minus head axial difference",
                            recorded=c["difference_recorded"], unit="kN",
                            source=f"{c['report']} line {c['line']}, the re-issued row's own note (ADR-103)",
                            subject=f"{c['pile']}@{c['limit_state']}", tolerance_pct=1.0)
            rt = C.ROUTES["pile_reading_difference_arithmetic"]
            out = run.call("pdf2bim.agents.checker.check", C.check, claim, rt, doc)
            rec["verdict"] = out["verdict"]
            rec["route_value"] = out["finding"].value
            rec["difference_pct"] = out["difference_pct"]
            rec["reason"] = out["reason"] or out["finding"].refused
            rec["description"] = os.path.relpath(path, root).replace(os.sep, "/")
            results.append(rec)
            lines.append(rec)

        if write and lines:
            p = os.path.join(root, "projects", project, "check",
                             f"{_dt.date.today().isoformat()}_sweep_pile_reading_difference.md")
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, "w").write(project_report(project, lines))
            run.note_artefact(p).finish()
            runs.append((project, p, run.write_record(root=root)))
        else:
            run.finish(require_artefact=False)
            runs.append((project, None, None))
    return results, runs


def _girder_descriptions(girder_id, project, docs_dir=None):
    """Descriptions holding this girder line, found by reading the members, not by a naming rule."""
    out = []
    for p in sorted(glob.glob(os.path.join(ROOT, "projects", "*", "*.bridge.0.2.json"))):
        try:
            doc = json.load(open(p))
        except Exception:
            continue
        mem = (doc.get("superstructure") or {}).get("members") or {}
        for r in (mem.get("rows") if isinstance(mem, dict) else mem) or []:
            i = r.get("id")
            if (i.get("value") if isinstance(i, dict) else i) == girder_id:
                out.append(p)
                break
    near = [p for p in out if os.path.basename(os.path.dirname(p)).startswith(project)]
    return near or out


def _sweep_girder(run, c, project, root):
    """One recorded girder mid-span capacity, put to the approximate method. THE VERDICT IS WITHHELD: the claim
    carries no agreement band, because what counts as agreement between two different METHODS is an engineering
    judgement and not the Checker's to make."""
    rec = dict(c)
    rec["project"] = project
    paths = _girder_descriptions(c["girder"], project)
    if not paths:
        rec["verdict"] = C.CANNOT_EVALUATE
        rec["reason"] = (f"girder {c['girder']!r} is in no description in this repository, so no independent "
                         f"route can reach it")
        return rec
    path = paths[0]
    run.note_input(path)
    doc = json.load(open(path))
    claim = C.Claim(quantity="girder phiMu at mid-span", recorded=c["platform_recorded"], unit="kNm",
                    source=f"{c['report']} line {c['line']}, the row's own Platform column",
                    subject=c["girder"], tolerance_pct=None)
    rt = C.ROUTES["phimu_approximate_method"]
    out = run.call("pdf2bim.agents.checker.check", C.check, claim, rt, doc)
    rec["verdict"] = out["verdict"]
    rec["route_value"] = out["finding"].value
    rec["difference_pct"] = out["difference_pct"]
    rec["reason"] = out["finding"].refused or out["reason"]
    rec["description"] = os.path.relpath(path, root).replace(os.sep, "/")
    rec["band"] = "none set"
    return rec


def project_report(project, allrows):
    rows = [r for r in allrows if r.get("kind") != "girder_phimu"]
    agree = sum(1 for r in rows if r["verdict"] == C.AGREE)
    dis = sum(1 for r in rows if r["verdict"] == C.DISAGREE)
    cant = sum(1 for r in rows if r["verdict"] == C.CANNOT_EVALUATE)
    L = [f"# Sweep — recorded pile reading differences ({project}, {_dt.date.today().isoformat()})", "",
         f"**{agree} agree, {dis} disagree, {cant} cannot be evaluated**, of {len(rows)} recorded rows.", "",
         "Produced by the Checker (P9.1, ADR-111) through the P9.0 harness (ADR-113), swept by "
         "`tools/checker_sweep.py` (T20). Each row's recorded difference was put to "
         "`pile_reading_difference_arithmetic`, which reaches what that difference must be from the pile's own "
         "Direct diameter and levels, the pile concrete density and the limit state's DLc factor from the "
         "standards registry. No model was built, nothing was imported from the model layer, and nobody chose "
         "which rows to check: every re-issued row in this project's comparison reports is here.", "",
         "Nothing is adopted. No description is written, no comparison row is touched and no value is accepted.",
         "",
         "| row | pile | LS | recorded difference | this check | diff | verdict | the row's own numbers |",
         "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        rv = "—" if r.get("route_value") is None else f"{r['route_value']:,.1f}"
        dp = "—" if r.get("difference_pct") is None else f"{r['difference_pct']:+.2f} %"
        L.append(f"| {r['item']} | {r['pile']} | {r['limit_state']} | {r['difference_recorded']:,.0f} kN | "
                 f"{rv} kN | {dp} | **{r['verdict']}** | {r.get('record_check', '—')} |")
    g = [r for r in allrows if r.get("kind") == "girder_phimu"]
    if g:
        L += ["## Girder mid-span capacity — the verdict is WITHHELD on every row", "",
              "AS 5100.5 Cl 8.1.8's approximate method against the platform's strain-compatibility figure. **Two "
              "different methods are being compared, not one quantity reproduced**, so the claim carries no "
              "agreement band: the difference is computed and printed and no verdict is stated. What counts as "
              "agreement between the two methods is an engineering judgement (ADR-005; "
              "`VERIFICATION_STRATEGY.md` §4 — a tolerance is a gate only once a person has reviewed it). "
              "Choosing a band so that a check passes is the same defect as changing a number to suit a report.",
              "",
              "| girder | platform, recorded | approximate method | difference | |",
              "|---|---|---|---|---|"]
        for r in g:
            rv = "refused" if r.get("route_value") is None else f"{r['route_value']:,.0f} kNm"
            dp = "—" if r.get("difference_pct") is None else f"{r['difference_pct']:+.2f} %"
            L.append(f"| {r['girder']} | {r['platform_recorded']:,.0f} kNm | {rv} | {dp} | "
                     f"{'no band set — verdict withheld' if r.get('route_value') is not None else 'not reachable'} |")
        L.append("")
        for r in g:
            if r.get("route_value") is None and r.get("reason"):
                L += [f"**{r['girder']} — not reachable.** {r['reason']}", ""]

    L += ["", "**The last column is not an independent check.** It is arithmetic on the row's own three figures — "
              "whole-pile minus head against the difference the note states — so it catches a row that disagrees "
              "with itself and nothing more. Only the verdict column is the Checker's own route.", "",
          "**Agreement is evidence about these recorded figures, not a guarantee.** Both the route and the "
          "figures it checks rest on the same Direct dimensions, and the ULS factor comes from a standards entry "
          "whose status is `code-extracted-unverified` while gate 1 is open.", ""]
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default=None, help="sweep one report project only")
    ap.add_argument("--write", action="store_true", help="write one report per project under projects/<id>/check/")
    ap.add_argument("--ceiling", type=float, default=H.DEFAULT_CEILING_S)
    ap.add_argument("--json", default=None, help="also write the raw results here")
    a = ap.parse_args()

    reports = sorted(glob.glob(os.path.join(ROOT, "projects", "*", "model", "COMPARISON_REPORT*.md")))
    claims = [c for p in reports for c in harvest(p)] + [c for p in reports for c in harvest_girders(p)]
    if a.project:
        claims = [c for c in claims if c["report"].split("/")[1] == a.project]
    if not claims:
        raise SystemExit("no recorded pile rows found to sweep")

    docs = descriptions()
    results, runs = sweep(claims, docs, a.ceiling, a.write)

    piles = [r for r in results if r.get("kind") != "girder_phimu"]
    girders = [r for r in results if r.get("kind") == "girder_phimu"]

    print(f"\nSWEEP — {len(results)} recorded rows from {len({r['report'] for r in results})} comparison "
          f"reports: {len(piles)} pile reading differences, {len(girders)} girder mid-span capacities\n")
    print("   PILE READING DIFFERENCES — an independent route, with an agreement band\n")
    print("   project      row pile / LS     recorded   this check      diff   verdict          row's own numbers")
    for r in piles:
        rv = "   refused" if r.get("route_value") is None else f"{r['route_value']:9,.1f}"
        dp = "       —" if r.get("difference_pct") is None else f"{r['difference_pct']:+7.2f}%"
        print(f"   {r['project']:<12} {r['pile']:>7} {r['limit_state']:<4} {r['difference_recorded']:9,.0f}  "
              f"{rv}  {dp}   {r['verdict']:<16} {r.get('record_check', '-')}")
    ag = sum(1 for r in piles if r["verdict"] == C.AGREE)
    di = sum(1 for r in piles if r["verdict"] == C.DISAGREE)
    ce = sum(1 for r in piles if r["verdict"] == C.CANNOT_EVALUATE)
    bad = [r for r in piles if str(r.get("record_check", "")).startswith("INCONSISTENT")]
    print(f"\n   {ag} AGREE, {di} DISAGREE, {ce} CANNOT EVALUATE"
          f"   |   record consistency: {len(piles) - len(bad)} consistent, {len(bad)} not")
    for r in piles:
        if r["verdict"] != C.AGREE and r.get("reason"):
            print(f"      {r['pile']}@{r['limit_state']}: {r['reason']}")

    if girders:
        print("\n   GIRDER MID-SPAN CAPACITY — AS 5100.5 Cl 8.1.8 approximate method against the platform's")
        print("   strain-compatibility figure. THE VERDICT IS WITHHELD ON EVERY ROW: two different methods")
        print("   legitimately differ, and what counts as agreement between them is an engineering judgement.\n")
        print("   project      girder        platform   this check      diff   verdict")
        for r in girders:
            rv = "   refused" if r.get("route_value") is None else f"{r['route_value']:9,.0f}"
            dp = "       —" if r.get("difference_pct") is None else f"{r['difference_pct']:+7.2f}%"
            print(f"   {r['project']:<12} {r['girder']:<12} {r['platform_recorded']:9,.0f}  {rv}  {dp}   "
                  f"{r['verdict']}")
        reach = [r for r in girders if r.get("route_value") is not None]
        print(f"\n   {len(reach)} of {len(girders)} reachable by an independent route at all; "
              f"{len(girders) - len(reach)} refused. THE REFUSALS ARE THE FINDING:")
        for r in girders:
            if r.get("route_value") is None and r.get("reason"):
                print(f"      {r['girder']}: {r['reason']}")
        for r in reach:
            print(f"      {r['girder']}: platform {r['platform_recorded']:,.0f}, approximate method "
                  f"{r['route_value']:,.0f} kNm, {r['difference_pct']:+.2f} % — NO BAND SET, so no verdict. What "
                  f"band counts as agreement between the two methods is the engineer's to state.")
    print("\n   Nothing adopted, no description written, no comparison row touched. A disagreement is a finding "
          "for the\n   Query Register and for a person, not a correction this tool is allowed to make.")
    for project, art, rec in runs:
        if art:
            print(f"   written: {os.path.relpath(art, ROOT)}   run record: {os.path.relpath(rec, ROOT)}")
    if a.json:
        json.dump(results, open(a.json, "w"), indent=1, default=str)
        print(f"   raw: {a.json}")
    sys.exit(2 if di else 0)


if __name__ == "__main__":
    main()
