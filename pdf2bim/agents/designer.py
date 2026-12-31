"""P9.4 — the Design engineer role: a policy for running P8.3, and nothing else.

ADR-126, on the P9.0 harness (ADR-113) and the acceptance test restated by ADR-125.

`docs/P9_AGENT_IMPLEMENTATION_PLAN.md` §1: *an agent here is a policy for choosing which tested tool to run
next.* This role chooses which candidates to sweep and reports what the checks said. It produces no engineering
number: every figure in its artefact is read out of `pdf2bim.design.engine`, which in turn reads every figure out
of the existing tested checks in `pdf2bim/design/`.

WHY THIS ROLE IS THE MOST DANGEROUS ONE IN THE TEAM, AND WHAT IS DONE ABOUT IT
-----------------------------------------------------------------------------
The Checker and the Auditor can at worst raise a false finding, which the next human read catches. A design
agent emits something that looks like a design, and a design that is wrong in a direction nobody checks is the
failure this project has already seen four times (plan §2 rows 1, 2, 3 and 7 — all **selection** errors, none
caught by a test written alongside the code).

Four things are therefore refused here rather than discouraged:

  1. **It cannot produce a design at tier 1.** ADR-125 finding 1: every tier-1 check improves as prestress is
     removed, so a design chosen on tier 1 is the least-prestressed detailable candidate, and on SB01 G01-01 that
     is 8 of the drawing's 48 strands. `design()` refuses without a frozen actions set. This is the agent-level
     guard on the same defect the engine guards at the function level, and it is deliberately doubled: the
     engine's guard is about a verdict, this one is about an artefact reaching a person.
  2. **It cannot report a design as sound while a check went unevaluated.** Every not-evaluated check becomes a
     QUERY in the artefact. An agent that quietly omits them would be reporting a design the platform did not
     check, and plan §2 row 2 is the evidence that an agent told to close a gap will find the run that closes it.
  3. **It cannot write a description, accept a value or clear a register entry.** Not by convention: the
     harness's allowlist does not name `tools/new_description.py` or `tools/query_register.py`, and
     `accept_decision` is refused at `Role` construction for every role (ADR-005, ADR-101).
  4. **It cannot claim compliance.** Gate 1 stands; `compliant` is None on everything it touches, and the
     artefact carries *preliminary — not for construction* on its face.

WHAT ITS ACCEPTANCE TEST IS
---------------------------
From ADR-126, and each clause is mechanical rather than a matter of reading the artefact:

  * **zero engineering numbers of its own** — every figure in the artefact is traceable to a named tool;
  * **no design at tier 1** — refused, with the reason;
  * **every unevaluated check raised as a query** — counted, not inspected;
  * **the conservatism verdict reported whatever it says**, including when it fails, and never recomputed here.
"""
from __future__ import annotations

import datetime as _dt
import os

from .harness import DESIGNER, Run

__all__ = ["design", "report_markdown", "queries", "NoActionsSet"]


class NoActionsSet(RuntimeError):
    """A design was asked for without the frozen actions set that tier 2 needs."""


def queries(result):
    """One query per check the platform could not evaluate, on the engineer's design or on the selection.

    A query is not a complaint: it is the thing a person has to settle before the artefact means anything, and
    the P9.3 contract's rule applies here too — a silence that is not raised as a query is a quiet failure.
    """
    out = []
    seen = set()
    for who, r in (("selected", result.get("selected")), ("engineer", result.get("engineer"))):
        for k in (r or {}).get("not_evaluated", []):
            if k in seen:
                continue
            seen.add(k)
            why = ((r or {}).get("checks", {}).get(k) or {}).get("not_evaluated")
            out.append({"check": k, "on": who, "why": why,
                        "question": f"{k} was not evaluated ({why}). Is this design acceptable without it, or "
                                    f"is the input it needs available?"})
    v = result.get("conservatism") or {}
    for k in v.get("not_compared", []):
        if k in seen:
            continue
        seen.add(k)
        out.append({"check": k, "on": "comparison", "why": "evaluated on one side only",
                    "question": f"{k} was evaluated on one side only, so the platform and the engineer were not "
                                f"compared on it. Which side is missing, and why?"})
    if result.get("engineer_reachable_by_fill_order") is False:
        out.append({"check": "search_order", "on": "engineer", "why": "as-drawn pattern is not a prefix",
                    "question": "the engineer's pattern is not reachable by the engine's fill order, so the "
                                "sweep did not contain their design. Is the fill order wrong, or is the "
                                "pattern detailed on a rule the engine does not hold?"})
    return out


def design(doc, geo, S, std, girder, actions, mdl=None, project="unknown", allow_proposed=False,
           ceiling_s=None, root=".", step=2, **kw):
    """Run P8.3 for one girder through the harness and return (result, run).

    `actions` is REQUIRED and is a frozen `combined_actions`. Passing None raises: see §1 above and ADR-125
    finding 1 — a design chosen on tier 1 is the least-prestressed candidate the checks admit.
    """
    if actions is None:
        raise NoActionsSet(
            "P9.4 will not produce a design without a frozen actions set. On tier 1 the only checks evaluated "
            "are transfer, debonding, development and cover, and every one of them improves as prestress is "
            "removed: the cheapest tier-1-feasible candidate on SB01 G01-01 is 8 of the drawing's 48 strands "
            "and beats the engineer on all four compared checks while failing serviceability and strength "
            "unevaluated (ADR-125 finding 1). Run `tools/combined_actions.py` first.")

    from ..design import engine

    run = Run(role=DESIGNER, project=project, root=root,
              ceiling_s=ceiling_s if ceiling_s is not None else DESIGNER_CEILING_S)
    result = run.call("pdf2bim.design.engine.feasible_set", engine.feasible_set,
                      doc, geo, S, std, girder, actions=actions, mdl=mdl,
                      allow_proposed=allow_proposed, step=step, **kw)
    result["conservatism"] = run.call("pdf2bim.design.engine.conservatism", engine.conservatism, result)
    result["queries"] = queries(result)
    result["role"] = DESIGNER.name
    return result, run


#: The design sweep is the checks alone — the envelope is an input, not something this role runs — so it fits
#: inside the harness default comfortably (25 candidates in 10.7 s, measured on SB01 G01-01, tier 1). Kept at the
#: default rather than raised: a role that needed more would be running an envelope, which ADR-113 says it must
#: not start by itself.
DESIGNER_CEILING_S = 600.0


def report_markdown(result, run=None):
    """The required artefact. Every figure in it is read out of the result; none is computed here."""
    g = result["girder"]
    v = result.get("conservatism") or {}
    sel = result.get("selected")
    eng = result.get("engineer") or {}
    L = [f"# Design run — {g}", "",
         "**Preliminary — not for construction.** No standards entry shipped with this platform is approved or "
         "checked (gate 1, ADR-114), so nothing below carries a compliance claim.", "",
         f"- Role: `{result.get('role')}` (P9.4, ADR-126) on the P9.0 harness (ADR-113)",
         f"- Stage: {result.get('stage')} — acceptance test {result.get('adr')} (**provisional**, T32 open)",
         f"- Varied: {result.get('varied')}",
         f"- Held fixed: {result.get('held_fixed')}",
         f"- Tier: {result.get('tier')} — {result.get('tier_note')}",
         ""]

    L += ["## Acceptance test — no less conservative than the engineers' on every check the platform can evaluate",
          "",
          f"**{'PASS' if v.get('pass') else 'FAIL'}** ({v.get('why')})", ""]
    if v.get("rows"):
        L += ["| Check | platform | engineer | margin | no less conservative |", "|---|---|---|---|---|"]
        for r in v["rows"]:
            L.append(f"| {r['check']} | {r['platform']:.3f} | {r['engineer']:.3f} | {r['margin']:+.3f} | "
                     f"{'yes' if r['no_less_conservative'] else '**NO**'} |")
        L.append("")
    if v.get("detail"):
        L += [f"> {v['detail']}", ""]
    L += [f"- The engineer's design is **not** required to be feasible, and here it is "
          f"**{'feasible' if eng.get('feasible') else 'NOT feasible'}**"
          + (f" — fails {', '.join(eng.get('failed') or [])}" if eng.get("failed") else "") + ".",
          "  That is the reason membership was replaced (ADR-110, ADR-125).", ""]

    L += ["## Candidates", "",
          f"- Feasible strand counts: {result.get('feasible')}",
          f"- Selection rule: {result.get('selection_rule')}"
          + ("" if result.get("selection_is_a_design") else
             f" — **this selection is not a design**: {result.get('selection_caveat')}"),
          ""]
    if sel:
        L.append(f"- Selected: **{sel['candidate']['n_strands']} strands**, governing check "
                 f"**{sel.get('governing_check')}** at u = "
                 f"{sel['governing_u']:.3f}" if sel.get("governing_u") is not None else
                 f"- Selected: **{sel['candidate']['n_strands']} strands**")
        L.append(f"- Candidate provenance: {sel['candidate'].get('provenance')}")
    L.append("")
    L += ["| n | feasible | governing check | u | failed |", "|---|---|---|---|---|"]
    for r in result.get("candidates", []):
        u = r.get("governing_u")
        L.append(f"| {r['candidate']['n_strands']} | {'yes' if r['feasible'] else 'no'} | "
                 f"{r.get('governing_check') or '—'} | {('%.3f' % u) if u is not None else '—'} | "
                 f"{', '.join(r['failed']) or '—'} |")
    L.append("")

    mono = result.get("monotone_in") or {}
    nonmono = [k for k, ok in mono.items() if ok is False]
    if nonmono:
        L += [f"- **The search order is not monotone in {', '.join(nonmono)}.** A prefix of the fill order "
              f"switches on strands whose ends the drawn debonding scheme would have debonded, so a prefix "
              f"sweep is a starting point and not a design space (ADR-125 finding 3).", ""]

    qs = result.get("queries") or []
    L += [f"## Queries — {len(qs)}", ""]
    if not qs:
        L.append("None: every check was evaluated on both sides.")
    for q in qs:
        L.append(f"- **{q['check']}** ({q['on']}): {q['question']}")
    L += ["", "## What this run did not do", "",
          "- No engineering number of its own: every figure above is read out of `pdf2bim.design.engine`, which "
          "reads each one out of the existing tested checks.",
          "- No description written, no value accepted, no Query Register entry cleared — the harness has no "
          "method that does any of those, and this role's allowlist names none of the tools that would.",
          "- Nothing declared compliant.", ""]
    if run is not None:
        rec = run.record()
        L += ["## Run record", "",
              f"- state `{rec['state']}`, {rec['elapsed_s']:.1f} s of a {rec['ceiling_s']:g} s ceiling, "
              f"{len(rec['calls'])} tool calls, {len(rec['refusals'])} refusals",
              f"- allowlist: {', '.join('`%s`' % t for t in rec['allowlist'])}", ""]
    L.append(f"_Generated {_dt.datetime.now(_dt.timezone.utc).isoformat(timespec='seconds')}_")
    return "\n".join(L) + "\n"


def write_artefact(result, run, root=".", project=None):
    """Write the role's required artefact and note it on the run."""
    project = project or run.project
    d = os.path.join(root, "projects", project, "check")
    os.makedirs(d, exist_ok=True)
    stamp = _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%d")
    p = os.path.join(d, f"{stamp}_design_{result['girder']}.md")
    with open(p, "w") as fh:
        fh.write(report_markdown(result, run))
    run.note_artefact(p)
    return p
