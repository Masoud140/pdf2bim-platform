#!/usr/bin/env python3
"""P9.0 — `pdf2bim/agents/harness.py`, the agent harness's contract (ADR-113).

§4's acceptance test is one line: **a role attempting a forbidden tool fails, and the attempt is recorded.** Both
halves are pinned here, and so are the three things the harness adds around them:

  1. **The allowlist is a whitelist.** A tool that is not named is refused, so a role gains no reach when a new
     tool lands in the repository. Pinned by refusing a tool that plainly exists.
  2. **Acceptance is unreachable, not merely refused** (§5 item 2). No role may NAME `accept_decision` on its
     allowlist, so there is no run in which the attempt could be made. Pinned at construction, which is the only
     place "impossible" rather than "refused" can be asserted.
  3. **The ceiling stops a run rather than letting it spend** (§7 item 1), on an injected clock so the test costs
     nothing.
  4. **A run without its artefact is incomplete** — "a tool exists" is not "a question answered" (§2 row 6).
  5. **Every run is recorded whatever happens**, including the refusals, because a refusal nobody can see
     afterwards is not evidence.

No bridge is built, no solver runs and nothing is written outside a temporary folder.
"""
import json
import os
import shutil
import sys
import tempfile

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)

from pdf2bim.agents import harness as H

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


def nop(*a, **kw):
    return "ran"


# --- 1. the acceptance test of §4, both halves ---------------------------------------------------------------
run = H.Run(role=H.CHECKER, project="B12452")
raised = None
try:
    run.call("tools/girder_checks.py", nop)
except H.ForbiddenTool as exc:
    raised = exc
t("a role attempting a tool off its allowlist FAILS", isinstance(raised, H.ForbiddenTool))
t("and the attempt is RECORDED, which is the other half of the acceptance test",
  len(run.refusals) == 1 and run.refusals[0]["tool"] == "tools/girder_checks.py",
  json.dumps(run.refusals))
t("the run's state says it was refused, so a reader need not read the call list",
  run.state == "refused")
t("the refusal names the allowlist, so the reader can see what the role may do instead",
  "allowlist" in str(raised) and "tools/checker.py" in str(raised))
t("the refused tool EXISTS in the repository — the allowlist is a whitelist, not a blacklist",
  os.path.exists(os.path.join(R, "tools", "girder_checks.py")))

ok_run = H.Run(role=H.CHECKER, project="B12452")
t("a tool that IS on the allowlist runs", ok_run.call("tools/checker.py", nop) == "ran")
t("and the call is recorded with its wall time",
  len(ok_run.calls) == 1 and ok_run.calls[0]["tool"] == "tools/checker.py" and "s" in ok_run.calls[0])
err_run = H.Run(role=H.CHECKER, project="B12452")
try:
    err_run.call("tools/checker.py", lambda: (_ for _ in ()).throw(ZeroDivisionError("x")))
except ZeroDivisionError:
    pass
t("a tool that raises is recorded as having raised", err_run.calls[-1]["raised"] == "ZeroDivisionError")

# --- 2. acceptance is unreachable, not merely refused (§5 item 2) ----------------------------------------------
for forbidden in ("schema/accept_decision.py", "accept_decision", "decide", "query_register.accept"):
    bad = None
    try:
        H.Role("rogue", frozenset({forbidden}), frozenset(), "x.md")
    except ValueError as exc:
        bad = exc
    t(f"no role may even NAME {forbidden!r} on its allowlist", isinstance(bad, ValueError))
t("the refusal says why, and cites the acceptance policy",
  "ADR-005" in str(bad) and "no run in which the attempt could be made" in str(bad))
t("the Checker role does not name any of them",
  not (H.CHECKER.tools & H.FORBIDDEN_EVERYWHERE))
empty = None
try:
    H.Role("empty", frozenset(), frozenset(), "x.md")
except ValueError as exc:
    empty = exc
t("a role with an empty allowlist is refused, since it could do nothing at all", isinstance(empty, ValueError))

# --- 3. the compute ceiling (§7 item 1) -------------------------------------------------------------------------
clock = {"t": 0.0}
slow = H.Run(role=H.CHECKER, project="B12452", ceiling_s=600.0)
slow._clock = lambda: clock["t"]
slow.started = 0.0
slow.call("tools/checker.py", nop)
clock["t"] = 601.0
stopped = None
try:
    slow.call("tools/checker.py", nop)
except H.ComputeCeiling as exc:
    stopped = exc
t("a run past its ceiling is STOPPED at the next tool call", isinstance(stopped, H.ComputeCeiling))
t("and the stop is recorded with the ceiling that was passed",
  slow.state == "stopped" and "ceiling" in slow.refusals[-1]["why"])
t("the default ceiling is ten minutes, under the tens of minutes an SB42 envelope costs — so an "
  "unattended run cannot start one by itself",
  H.DEFAULT_CEILING_S == 600.0, f"{H.DEFAULT_CEILING_S:g} s")
t("the ceiling is per run and can be raised explicitly for a run meant to afford one",
  H.Run(role=H.CHECKER, project="x", ceiling_s=3600.0).ceiling_s == 3600.0)

# --- 4. a run without its artefact is incomplete (§2 row 6) ------------------------------------------------------
bare = H.Run(role=H.CHECKER, project="B12452")
bare.call("tools/checker.py", nop)
missing = None
try:
    bare.finish()
except H.MissingArtefact as exc:
    missing = exc
t("a role that produced none of its required artefact is INCOMPLETE, not done",
  isinstance(missing, H.MissingArtefact) and bare.state == "incomplete")
t("the refusal quotes the rule it rests on", "not" in str(missing) and "question answered" in str(missing))

tmp = tempfile.mkdtemp()
try:
    art = os.path.join(tmp, "check.md")
    open(art, "w").write("# a check\n")
    good = H.Run(role=H.CHECKER, project="B12452")
    good.call("tools/checker.py", nop)
    good.note_artefact(art).finish()
    t("a run that produced its artefact is done", good.state == "done")
    t("and the artefact is recorded with a content hash, so the record names what was produced",
      good.artefacts[0]["sha256_16"] and len(good.artefacts[0]["sha256_16"]) == 16)

    # --- 5. every run is recorded, pass or fail ------------------------------------------------------------------
    p = good.write_record(root=tmp)
    rec = json.load(open(p))
    t("the run record is written under the project", os.path.relpath(p, tmp).startswith(
        os.path.join("projects", "B12452", "agent_runs")))
    for k in ("role", "project", "state", "allowlist", "forbidden_outputs", "required_artefact",
              "inputs", "calls", "refusals", "artefacts", "ceiling_s", "elapsed_s"):
        t(f"the record carries {k}", k in rec)
    t("the record states that the run produced no engineering number of its own",
      "no engineering number of its own" in rec["note"])
    second = good.write_record(root=tmp)
    t("a second record in the same second does NOT overwrite the first — the evidence layer is append-only",
      os.path.abspath(second) != os.path.abspath(p) and os.path.exists(p) and os.path.exists(second))

    rp = run.write_record(root=tmp)
    rrec = json.load(open(rp))
    t("the refused run's record names the tool that was refused and why",
      rrec["state"] == "refused" and rrec["refusals"][0]["tool"] == "tools/girder_checks.py"
      and "allowlist" in rrec["refusals"][0]["why"])
finally:
    shutil.rmtree(tmp, ignore_errors=True)

# --- 6. the harness has no method that writes a description or accepts anything -----------------------------------
src = open(os.path.join(R, "pdf2bim", "agents", "harness.py")).read()
# Mentions are expected — FORBIDDEN_EVERYWHERE names them. What must be absent is a CALL SITE: the harness
# imports none of those modules and defines no method that accepts or writes anything.
import ast as _ast
_tree = _ast.parse(src)
_imported = {n.module or "" for n in _ast.walk(_tree) if isinstance(n, _ast.ImportFrom)} | {
    al.name for n in _ast.walk(_tree) if isinstance(n, _ast.Import) for al in n.names}
_defs = {n.name for n in _ast.walk(_tree) if isinstance(n, (_ast.FunctionDef, _ast.AsyncFunctionDef))}
t("the harness imports no acceptance, override or register module",
  not any(m.startswith(("schema", "tools", "pdf2bim.design")) for m in _imported), sorted(_imported))
t("and defines no method that accepts a value, writes a description or clears a register entry",
  not any(d.startswith(("accept", "write_description", "clear", "propose")) for d in _defs),
  sorted(d for d in _defs if not d.startswith("_")))
t("the only thing it writes is its own run record",
  {d for d in _defs if d.startswith("write")} == {"write_record"})
t("and the Checker role's forbidden-output contract names all of those",
  {"description write", "value acceptance", "register clearance", "design production"} <= set(H.CHECKER.forbids))

print(f"\n{sum(res)}/{len(res)} passed")
sys.exit(0 if all(res) else 1)
