# P8 — From checking a design to producing one, then optimising it

**Owner direction 2026-12-17:** use the eight worked bridges as design examples, learn from them, and get the
platform to *design* — the main goal (`ROADMAP.md`, Objective).

Status: **plan, not started.** P8.1 can begin without any owner input. Nothing in this plan changes an existing
number or relaxes a rule.

---

## 0. What "learning from the examples" may and may not mean here

The eight bridges are **validation data, not training data for engineering numbers.** The platform's rule holds
(DEVELOPMENT_PRINCIPLES §3, project instruction): deterministic tested code produces every engineering number, and
AI produces none. So:

| Allowed | Not allowed |
|---|---|
| Reading what the engineers *chose* on each bridge (girder type, strand count, bar size, pile length) into a catalogue, each value tagged Direct / Calculated as usual | Fitting a model to the design reports' results and calling the fit a design method |
| Stating a candidate **rule** ("Super-T T4 at 2.4 m centres up to 33 m span"), with the bridges that evidence it, as Proposed in the Query Register for the owner to accept or reject | Letting any such rule set a value in a deliverable before the owner has accepted it |
| Using an accepted rule to **seed or order the search** — which candidates to try first | Using a rule **in place of** a code check. Every candidate is still checked by the deterministic engine |
| Leave-one-out validation: derive the rule from seven bridges, predict the eighth, report the error | Reporting the error against bridges the rule was derived from, as if that were a test |

A rule that cannot be traced to a code clause or a drawing dimension is a *heuristic for search order* and is
labelled as one. It never appears as engineering justification.

---

## 1. The eight bridges, and what each can test

| Bridge | Ref | Type | Spans × lines | Span (m) | What it brings to a design engine |
|---|---|---|---|---|---|
| BR13A | B12639 | Super-T | 1 × 4 | 30.16 | The only one with an owner-built MIDAS model: actions verified independently |
| B12626 | B12626 | Super-T | 1 × 10 | 27.90 | Girder hog / camber against the drawing's own table — the time-dependent side |
| SB01 | B12452 | Super-T | 1 × 14 | 33.44 | Longest span, widest deck; full design report |
| SB02 | B12453 | Super-T | 1 × 4 | 33.44 | Same span as SB01, a quarter of the lines — isolates width from span |
| SB42 | B12461 | Super-T | 2 × 5 | 30.43 / 23.16 | Curved abutment, two spans, 40-strand pattern with debonding |
| SB41 EB | B12460 | Super-T | 4 × 4 | 15.80 / 23.99 / 25.71 / 11.87 | Four very different spans on one bridge: the clearest span-vs-choice series |
| SB41 WB | B12459 | Super-T | 2 × 9 | 32.36 / 28.45 | Continuity over a pier (stress bars) — simply supported and continuous both run |
| SB43 | B12468 | PSC plank, radial | 1 × 91 | 18.70 | A different member type and a radial layout; description still waiting on owner inputs |

Seven of the eight are Super-T; the design engine starts there, and SB43 is the generality test for a second member
type. Coverage is span 11.87 → 33.44 m, 4 → 91 lines, 1 → 4 spans, square and skewed, simple and continuous.

---

## 2. Stages

### P8.1 — Design-decision catalogue (no owner input needed; start here)

For each of the eight bridges, extract every decision the engineer made that the platform currently *reads as an
input*: girder type and depth, girder spacing, number of strands and the pattern, debonding, deck thickness, deck and
girder reinforcement, bearing type and plan size, pier form, pile diameter and length, headstock size.

- Output: `docs/DESIGN_DECISION_CATALOGUE.md` plus a machine-readable `catalogue.json`, one row per decision per
  bridge, each carrying its existing tag and source, and marked where the set does not dimension it.
- Built by a tool that reads the descriptions — no new values, no interpretation.
- Acceptance: every row traces to a description field; the Missing-Flagged count equals the descriptions' own.
- This is also the first complete answer to "what does the platform still have to be *told* rather than work out".

### P8.2 — Constraint model (small owner input: which clauses bound which choice)

What bounds each decision: the code clause (capacity, serviceability, cover, bar spacing, minimum strength), the
product library (which Super-T types and strand sizes exist), and the project constraints (deck width, clearance,
skew, fixed levels).

- Output: a constraint module with tests, and for each decision the list of binding checks.
- **Blocked for code-compliance claims by gate 1** (63 unverified standards entries, licensed codes not located).
  The module can be built and tested against the entries as they stand, clearly labelled unverified.
- **STAGE 1 DONE 2026-12-25 (ADR-105).** `pdf2bim/design/constraints.py` + `tools/constraint_report.py` →
  `docs/CONSTRAINT_MODEL.md`; `tests/design/test_constraints.py` 20/20, registered in the suite. 15 decisions
  bounded, binding to 14 code entries of which **0 are verified**, so `feasible()` returns `compliant = None`
  everywhere with the reason. Clause bounds carry the standards entry **id** and never a value of their own; the
  product library is **observed** from the example descriptions and labelled as not a catalogue; decisions with
  no declared bound are listed with their reason rather than omitted. Still to do in P8.2: the owner's reading of
  which clauses bound which choice, and substructure bounds once the geotechnical report and AS 5100.3 data
  exist.

### P8.3 — Forward design engine v1, Super-T girder only

Given span, deck width, skew, levels and the load set, generate candidate designs (type, spacing, strand count and
pattern), run each through the **existing** checks, and return the feasible set with each candidate's governing
check and utilisation.

- Acceptance, and this is the real test of the stage: **on each of the seven Super-T bridges, does the engineers'
  actual design land inside the feasible set?** If it does not, either a check is wrong or a constraint is missing —
  both are findings, and neither is fixed by moving a number.
- Depends on gate 2: a check with an open benchmark gap cannot be an acceptance criterion. The gap-closure plan
  (dashboard `actions`) is therefore on the critical path to this stage, not a side task.

### P8.4 — Rule extraction from the catalogue ("the learning"), hold-out validated

Only after P8.3 runs. Mine the catalogue for patterns, state each as a candidate rule with its evidence, and put it
through the Query Register as Proposed. Validate leave-one-out: derive from seven, predict the eighth, report the
error on the held-out bridge.

- Output: a versioned rule set, each rule carrying its evidence, its hold-out error, and its approval state.
- Use: search order and starting points only. A rule never replaces a check.
- Expect few rules from eight bridges, all from one project and one designer's office. That is a real limit and is
  recorded as one, not hidden behind an accuracy figure.

### P8.5 — Optimisation

Needs the owner to state the objective and the hard constraints first. Then: generate candidates, evaluate every one
with the deterministic checks, and report the **Pareto set** with each design's governing check — not a single
"optimal" answer.

- Acceptance: on each of the eight, the optimiser returns a design at least as good as the engineers' on the stated
  objective while passing every check, or states which constraint prevents it.
- An optimiser that beats a design report by relaxing a check is a bug, and the test suite says so explicitly.

---

## 3. Order and dependencies

```
P8.1 catalogue ─┬─► P8.2 constraints ─► P8.3 design engine v1 ─► P8.4 rules ─► P8.5 optimisation
                │                              ▲
   gap closure (actions A05, A07..A11, A18) ────┘  (gate 2: a check with an open gap cannot be an acceptance test)
   standards verification (gate 1) ─────────────►  (needed before any output is called code-compliant)
```

P8.1 starts now. P8.2 can run alongside the remaining gap closure. P8.3 waits on the checks it uses being settled.
P8.4 and P8.5 wait on P8.3 and, for P8.5, on the owner's objective.

## 4. Open items this plan puts to the owner

1. **The optimisation objective** (P8.5): what is being minimised — cost, mass, girder depth, embodied carbon,
   number of girder lines — and what is a hard constraint rather than a preference. Not needed until P8.5, recorded
   now so it is not invented later.
2. **Where the licensed codes are** (gate 1, already open): without them the standards entries stay unverified and
   no output may be called code-compliant.
3. **SB43 inputs** (already open): MCH0 alignment, geotechnical springs, strand-count query, jacking ratio and ages
   — needed before SB43 can serve as the second-member-type test in P8.3.
