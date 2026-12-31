# P9 — The agent team: a design office that produces one solution per project

**Owner vision 2026-12-17:** a few agents working together like a company — engineers, drafters, managers — that come
up with a unique solution for each project, satisfying cost and design.

Status: **target architecture, not started.** It sits after P8 (`P8_DESIGN_ENGINE_PLAN.md`): a team of agents without
a trustworthy design engine underneath produces confident wrong answers faster than one agent does. The value of the
team is division of labour and independent checking, not extra cleverness about engineering.

---

## 1. The rule that shapes the whole org chart

In a real office an engineer may form a judgement; here an agent may not. Every number comes from deterministic
tested code, carries its tag (Direct / Calculated / Assumed / Missing-Flagged) and its source, and the human engineer
is the only approver of an engineering decision (DEVELOPMENT_PRINCIPLES §3; the Query Register gate).

So each agent is defined less by what it does than by **what it is forbidden to decide**:

| Agent | Owns | May never do |
|---|---|---|
| **Project manager** | Scope, sequence, status, the register of open queries and who holds each, progress reporting | Touch any engineering value, or approve any assumption — including by silence or by "proceeding for now" |
| **Extractor** (technician) | Drawings → bridge description: every value tagged and source-linked; raises a query where the set is silent | Fill a silent dimension. A blank flagged cell is the correct output |
| **Design engineer** | The design *strategy*: which candidates to try, in what order, and why; reads the checks and decides what to try next | State a capacity, an action or a utilisation. It calls the engine for every number and quotes it |
| **Checker** | An independent re-check of the chosen design, built from the description alone | See the designer's reasoning before checking. It runs the engine itself and disagreement is a finding, not a negotiation |
| **Drafter** | Description + results → DXF / Revit / BIM, schedules, mark-ups, consistent with the model it came from | Invent or adjust geometry to make a drawing look right. Geometry comes from the description |
| **Estimator** | Quantities from the model priced with the owner's rate data; cost comparison between candidates | Invent a rate, an allowance or a productivity figure. Rates are supplied data, tagged like any other input |
| **Query keeper** | Every assumption, its evidence, its approval state, and what must replace it | Accept an assumption. Only the human engineer accepts |

Two rules carry over from the platform and bind the team:

1. **No agent accepts its own assumption** — including another agent's, where both are AI. Approval is the human
   engineer's, recorded against their name.
2. **The checker is independent by construction** — same description, own run, no sight of the designer's working.
   This is the same reason high-stakes checks today are run by a separate agent that has not seen the work produced.

## 2. How a project flows

```
   drawings ─► Extractor ─► description (tagged) ─┬─► Design engineer ─► candidates ─► DESIGN ENGINE (P8, deterministic)
                   │                              │                                        │
                   └─► queries ──► Query keeper   │                                   feasible set + governing checks
                                        │         │                                        │
   owner / design engineer ◄── decisions ┘        ├─► Estimator ─► cost per candidate ◄─────┤
                                                  │                                        │
                                                  └─► Checker (independent run) ───────────►│
                                                                                            ▼
                                            Project manager ─► status, open queries ─► Drafter ─► DXF / Revit / schedules
```

The **unique solution per project** comes from the project's own constraints — span, width, skew, levels, clearance,
ground, the owner's rates — meeting the code, not from an agent's preference. Two projects differ because their
constraints differ. If the team ever returns the same answer for different constraints, that is a defect.

## 3. "Satisfying cost and design" — what that requires

- **Design**: the feasible set from P8.3, every candidate passing every check, each with its governing check and
  utilisation. Not negotiable and not traded against cost.
- **Cost**: quantities are already computable from the model; **rates are not in the platform and will not be
  invented**. They are an owner-supplied data file, versioned and tagged like the standards data.
- Then cost chooses *among* designs that already pass. Cost never relaxes a check — a candidate that is cheaper
  because a check was loosened is a defect, and the tests say so (ADR-090).

## 4. Prerequisites, honestly

| Needed before the team is worth building | Where it stands |
|---|---|
| A design engine whose feasible set can be trusted (P8.3) | **Built 2026-12-31 (ADR-125)** on a PROVISIONALLY restated acceptance test — conservatism, not membership. 24/24. **Whether its feasible set can be trusted is a different question and the answer today is no on four of the five bridges: see A26.** The first real run returned an EMPTY set because the transfer compression check exceeds on 40 of 45 built girders |
| Verified standards content, or every output stays "indicative" | 63 entries unverified, licensed codes not located |
| Rate data for the Estimator | Not in the platform; owner to supply |
| Drawing conventions for the Drafter | Revit conventions still an owner item |
| A run record that lets any number be traced to its source | **Exists** (run records, hashes, Query Register, P5) |

The last line is the reason this is reachable at all: the platform already records where every number came from, so
an agent team can be audited rather than trusted.

## 5. What would be built first, when P8.3 exists

1. **Two agents, not seven**: Design engineer + independent Checker over the existing engine on one bridge. The whole
   thesis — independent checking catching what the designer missed — is testable with two.
2. Then the **Estimator**, once rates exist, to turn a feasible set into a ranked one.
3. Then the **Drafter**, which needs the drawing conventions.
4. The **Project manager** and **Query keeper** last: they are coordination, and coordination of one or two agents is
   not yet worth an agent. Today the dashboard and the Query Register do that job.

## 6. Open items this puts to the owner

1. **Cost basis**: where the rates come from (a rate schedule, a tender, a cost plan) and what the cost covers
   (materials only, supply and install, whole-of-life). Without it the Estimator cannot exist.
2. Already open and now also blocking this: the licensed codes' location, and the Revit drawing conventions.

---

## Status 2026-12-31 — four roles built, one of them designing

| Role | Stage | State |
|---|---|---|
| Checker | P9.1 | built, acceptance met (ADR-111 / ADR-112) |
| Auditor (like-for-like) | P9.2 | built, acceptance met (ADR-117); corrected by T30 (ADR-122) — it had missed **both** decisions its test names, and its "12 open scope flags" was **23** |
| Extractor | P9.3 | built, 40/40 (ADR-123) — **never run on a drawing**: `reader.py` needs an API key and a GA sheet, and no PDF is in this repository |
| **Design engineer** | **P9.4** | **built 2026-12-31 (ADR-126), 25/25, and RUN on SB01 G01-01 at tier 2.** Returned a finding, not a design |

**What the design role may not do, enforced rather than encouraged:** design on tier 1 (refused in two places);
report a design while a check went unevaluated (every one becomes a query); write a description or clear a
register entry (neither tool is on its allowlist); claim compliance (gate 1 stands). `accept_decision` is refused
at `Role` construction for every role.

**Still not built:** estimator, drafter, manager. None of them should be started before A26, because each would
consume a design the engine cannot currently produce on four of the five bridges.
