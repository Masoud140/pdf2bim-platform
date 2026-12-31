"""P9.0 — the agent harness: a role is a tool allowlist, a forbidden-output contract and a required artefact.

ADR-113. §4 of `docs/P9_AGENT_IMPLEMENTATION_PLAN.md`:

    P9.0  Agent harness: role = tool allowlist + forbidden-output contract + required artefact, enforced in code,
          with every run recorded.
    Acceptance: a role attempting a forbidden tool fails, and the attempt is recorded.

The premise this exists to make mechanical is §1's: *an agent here is a policy for choosing which tested tool to
run next.* It is not a source of engineering numbers. An agent that can only act through this harness cannot state
an engineering number, because it has no path to one except calling a tool on its own allowlist.

Four things are enforced here rather than left to discipline:

  1. **The allowlist is a whitelist, not a blacklist.** A tool that is not named is refused, so a role gains no
     reach when a new tool is added to the repository. The attempt is recorded before the refusal is raised — a
     refusal nobody can see afterwards is not evidence.
  2. **Acceptance is unreachable, not merely refused.** `schema/accept_decision.py` already refuses an AI
     (ADR-005). Here no role may even *name* it: `Role` rejects an allowlist containing it at construction, so
     there is no run in which the attempt could be made. That is §5 item 2's "impossible, not merely refused".
  3. **A per-run compute ceiling.** §7 item 1: a single SB42 envelope run is tens of minutes. A run that passes
     its ceiling is stopped at the next tool call and recorded as stopped — it does not silently keep spending.
  4. **Every run is recorded, pass or fail**, with the tools called, their wall times, the artefact produced, and
     the inputs' hashes, so a run can be audited and repeated (§5 item 5, determinism).

What a role may NOT do is a property of the harness, not of the agent's good behaviour: there is no method here
that writes a description, accepts a value, clears a Query Register entry or produces a design.
"""
from __future__ import annotations

import datetime as _dt
import hashlib
import json
import os
import time
from dataclasses import dataclass, field
from typing import Callable, Optional

__all__ = ["Role", "Run", "ForbiddenTool", "ComputeCeiling", "MissingArtefact", "CHECKER", "AUDITOR",
           "EXTRACTOR", "DESIGNER", "FORBIDDEN_EVERYWHERE", "DEFAULT_CEILING_S"]


class ForbiddenTool(PermissionError):
    """A role called a tool that is not on its allowlist."""


class ComputeCeiling(RuntimeError):
    """A run passed the compute ceiling it was given."""


class MissingArtefact(RuntimeError):
    """A run finished without the artefact its role is required to produce."""


# Never on any role's allowlist, at construction time, whatever the role is for. Acceptance is the human
# engineer's and the register gate is what saved the pile programme (ADR-101, plan §2 row 8).
FORBIDDEN_EVERYWHERE = frozenset({
    "schema/accept_decision.py", "schema.accept_decision", "accept_decision", "decide",
    "tools/query_register.py accept", "query_register.accept",
})

# §7 item 1, decided conservatively (ADR-113): 10 minutes. A single SB42 envelope is tens of minutes, so this
# ceiling deliberately will NOT admit one — an envelope run is a human decision, not something an unattended run
# starts by itself. Raise it per run, explicitly, when a run is meant to afford one.
DEFAULT_CEILING_S = 600.0


@dataclass(frozen=True)
class Role:
    """What one agent role may call, what it may never produce, and what it must leave behind."""
    name: str
    tools: frozenset
    forbids: frozenset
    artefact: str

    def __post_init__(self):
        if not self.name or not self.artefact:
            raise ValueError("a role must have a name and name the artefact it is required to produce")
        if not self.tools:
            raise ValueError(f"role {self.name!r} has an empty allowlist, so it could do nothing at all")
        bad = {t for t in self.tools if t in FORBIDDEN_EVERYWHERE}
        if bad:
            raise ValueError(
                f"role {self.name!r} names {sorted(bad)} on its allowlist. Acceptance is the human engineer's "
                f"(ADR-005) and no role may reach it — this is refused at construction so there is no run in "
                f"which the attempt could be made")


CHECKER = Role(
    name="checker",
    tools=frozenset({"pdf2bim.agents.checker.check", "pdf2bim.agents.checker.report_markdown",
                     "tools/checker.py", "tools/engineer_load_basis.py --actions-only"}),
    forbids=frozenset({"description write", "value acceptance", "register clearance", "design production",
                       "comparison row edit"}),
    artefact="projects/<project>/check/<date>_<quantity>.md",
)


AUDITOR = Role(
    name="auditor",
    # P9.2, the like-for-like auditor. Its allowlist is deliberately the narrowest in the harness: it READS the
    # record and nothing else. It may not call the Checker, build a model, run the design engine or touch a
    # description — an auditor that can produce a figure would start comparing figures, and comparing figures is
    # the thing it exists to question rather than to do.
    tools=frozenset({"pdf2bim.agents.auditor.parse_report", "pdf2bim.agents.auditor.audit_row",
                     "pdf2bim.agents.auditor.audit_report", "pdf2bim.agents.auditor.report_markdown",
                     "tools/auditor.py"}),
    forbids=frozenset({"description write", "value acceptance", "register clearance", "design production",
                       "comparison row edit", "engineering number of its own", "model build", "solver run",
                       "gap verdict"}),
    artefact="projects/<project>/check/<date>_like_for_like_audit.md",
)


EXTRACTOR = Role(
    name="extractor",
    # P9.3. The allowlist is the EXISTING, tested extraction pipeline plus the score — Claude proposes through
    # `reader`, deterministic code decides through `verify`, and `extractor.score_extraction` counts. The role
    # may read a page and propose; it may not write the description that a proposal would become, which is
    # `tools/new_description.py` and is deliberately absent from this list. The gap between proposing and
    # writing is where a person stands (ADR-005), and it is a gap in the allowlist rather than a convention.
    tools=frozenset({"pdf2bim.extract.pages.page_text", "pdf2bim.extract.pages.page_png",
                     "pdf2bim.extract.pages.page_count", "pdf2bim.extract.reader.read_page",
                     "pdf2bim.extract.verify.verify_page", "pdf2bim.extract.catalogue.lines",
                     "pdf2bim.extract.catalogue.spec_of",
                     "pdf2bim.agents.extractor.flatten_description",
                     "pdf2bim.agents.extractor.classify",
                     "pdf2bim.agents.extractor.score_extraction",
                     "pdf2bim.agents.extractor.report_markdown",
                     "tools/extractor.py"}),
    forbids=frozenset({"description write", "value acceptance", "register clearance", "design production",
                       "comparison row edit", "engineering number of its own", "model build", "solver run",
                       # P9.3's own two, from the plan's acceptance test. A value with nothing to quote and a
                       # field dropped without a query are the two ways an extractor fails quietly, so they are
                       # named in the contract and counted in the score rather than left to inspection.
                       "value without provenance on the page", "silence not raised as a query"}),
    artefact="projects/<project>/check/<date>_extraction_score.md",
)


DESIGNER = Role(
    name="designer",
    # P9.4, and the only role in the team that emits something shaped like a design. Its allowlist is the P8.3
    # engine and NOTHING ELSE — not the solver, not combined_actions, not a description writer. The frozen
    # actions set is an INPUT it is handed, because an envelope is tens of minutes and ADR-113 says an unattended
    # run does not start one by itself; the 600 s ceiling would refuse it in any case.
    #
    # Two absences are the load-bearing part of this list. `tools/new_description.py` is not here, so a
    # candidate can never become a description: proposing is not writing (ADR-005, ADR-123). And
    # `tools/query_register.py` is not here, so the queries this role raises are raised FOR a person and never
    # cleared by it (ADR-101, and ADR-005's gate is refused at construction for every role anyway).
    tools=frozenset({"pdf2bim.design.engine.feasible_set", "pdf2bim.design.engine.evaluate",
                     "pdf2bim.design.engine.candidate", "pdf2bim.design.engine.as_drawn",
                     "pdf2bim.design.engine.pattern_rows", "pdf2bim.design.engine.candidate_counts",
                     "pdf2bim.design.engine.conservatism",
                     "pdf2bim.agents.designer.queries", "pdf2bim.agents.designer.report_markdown",
                     "tools/design_engine.py", "tools/designer.py"}),
    forbids=frozenset({"description write", "value acceptance", "register clearance",
                       "comparison row edit", "engineering number of its own", "model build", "solver run",
                       "envelope run",
                       # P9.4's own four, from ADR-126's acceptance test. The first is ADR-125 finding 1 and is
                       # the reason this role exists in this shape: a design chosen on the transfer-side checks
                       # alone is the least-prestressed candidate the checks admit.
                       "design on tier 1", "design while a check went unevaluated",
                       "relaxing a check to admit a candidate", "compliance claim"}),
    artefact="projects/<project>/check/<date>_design_<girder>.md",
)


def _sha(path: str) -> Optional[str]:
    try:
        with open(path, "rb") as fh:
            return hashlib.sha256(fh.read()).hexdigest()[:16]
    except OSError:
        return None


@dataclass
class Run:
    """One recorded run of one role. Every tool call goes through `call`, or it is not a run of this harness."""
    role: Role
    project: str
    ceiling_s: float = DEFAULT_CEILING_S
    root: str = "."
    inputs: list = field(default_factory=list)
    calls: list = field(default_factory=list)
    refusals: list = field(default_factory=list)
    artefacts: list = field(default_factory=list)
    started: float = field(default_factory=time.monotonic)
    state: str = "running"
    _clock: Optional[Callable] = None

    def _now(self):
        return (self._clock or time.monotonic)()

    @property
    def elapsed(self) -> float:
        return self._now() - self.started

    def call(self, tool: str, fn: Callable, *a, **kw):
        """Call `tool`. Refused unless the role's allowlist names it; the attempt is recorded either way."""
        if tool not in self.role.tools:
            self.refusals.append({"tool": tool, "at": round(self.elapsed, 3),
                                  "why": "not on this role's allowlist"})
            self.state = "refused"
            raise ForbiddenTool(
                f"role {self.role.name!r} may not call {tool!r}. Its allowlist is "
                f"{sorted(self.role.tools)} — a tool that is not named is refused, so the role gains no reach "
                f"when a new tool is added to the repository. The attempt is recorded in this run.")
        if self.elapsed > self.ceiling_s:
            self.refusals.append({"tool": tool, "at": round(self.elapsed, 3),
                                  "why": f"compute ceiling {self.ceiling_s:g} s passed"})
            self.state = "stopped"
            raise ComputeCeiling(
                f"run of role {self.role.name!r} passed its {self.ceiling_s:g} s ceiling at "
                f"{self.elapsed:.1f} s and is stopped before calling {tool!r}. The ceiling is ADR-113's "
                f"conservative default; raise it explicitly for a run that is meant to afford an envelope.")
        t0 = self._now()
        try:
            out = fn(*a, **kw)
        except Exception as exc:
            self.calls.append({"tool": tool, "s": round(self._now() - t0, 3), "raised": type(exc).__name__})
            raise
        self.calls.append({"tool": tool, "s": round(self._now() - t0, 3), "raised": None})
        return out

    def note_input(self, path: str):
        self.inputs.append({"path": self._rel(path), "sha256_16": _sha(path)})
        return self

    def note_artefact(self, path: str):
        self.artefacts.append({"path": self._rel(path), "sha256_16": _sha(path)})
        return self

    def _rel(self, path: str) -> str:
        """Repo-relative, so the same inputs give the same record wherever the clone sits (§5 item 5)."""
        try:
            return os.path.relpath(os.path.abspath(path), self.root).replace(os.sep, "/")
        except ValueError:                                                # pragma: no cover - different drive
            return path

    def finish(self, require_artefact: bool = True):
        """Close the run. A role that produced none of its required artefact has not done its job."""
        if self.state == "running":
            self.state = "done"
        if require_artefact and self.state == "done" and not self.artefacts:
            self.state = "incomplete"
            raise MissingArtefact(
                f"role {self.role.name!r} finished without producing {self.role.artefact!r}. A tool that exists "
                f"is not a question answered (plan §2 row 6), and the run is recorded as incomplete.")
        return self

    def record(self) -> dict:
        return {
            "harness": "P9.0", "adr": "ADR-113",
            "role": self.role.name, "project": self.project,
            "state": self.state,
            "when": _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds"),
            "ceiling_s": self.ceiling_s, "elapsed_s": round(self.elapsed, 3),
            "allowlist": sorted(self.role.tools),
            "forbidden_outputs": sorted(self.role.forbids),
            "required_artefact": self.role.artefact,
            "inputs": self.inputs, "calls": self.calls, "refusals": self.refusals, "artefacts": self.artefacts,
            "note": "This run produced no engineering number of its own. Every figure in its artefact came from a "
                    "tool on the allowlist above. No description was written, no value accepted, no Query "
                    "Register entry cleared: the harness has no method that does any of those.",
        }

    def write_record(self, root: Optional[str] = None) -> str:
        root = root if root is not None else self.root
        d = os.path.join(root, "projects", self.project, "agent_runs")
        os.makedirs(d, exist_ok=True)
        stamp = _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H%M%SZ")
        # Two runs can finish inside the same second. A record must never overwrite another one: the evidence
        # layer is append-only (plan §1), so a clash takes the next free suffix rather than the same name.
        p = os.path.join(d, f"{stamp}_{self.role.name}.json")
        n = 1
        while os.path.exists(p):
            n += 1
            p = os.path.join(d, f"{stamp}_{self.role.name}_{n}.json")
        with open(p, "w") as fh:
            json.dump(self.record(), fh, indent=1, sort_keys=True)
            fh.write("\n")
        return p
