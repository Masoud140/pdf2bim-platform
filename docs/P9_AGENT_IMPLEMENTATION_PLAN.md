# P9 — Implementation plan for the agent team

**Written 2026-12-22, at the owner's request** ("a plan for how to implement all of these works with AI agents").

This is the **how**. `AGENT_TEAM_ARCHITECTURE.md` is the **what**: the seven roles, the forbidden actions, the
project flow, the prerequisites. Neither replaces the other, and nothing here changes a role definition.

It takes one position that departs from the architecture doc's build order, with the evidence for it in §2, and
that departure is provisional and reversible.

---

## 1. The premise, stated plainly

An agent here is **a policy for choosing which tested tool to run next**. It is not a source of engineering numbers,
and the plan below is mostly about making that boundary mechanical rather than a matter of discipline.

The boundary already exists in this repository, which is why this is a build and not a research project:

| Layer | What it is today | Who may write it |
|---|---|---|
| Deterministic engine | `pdf2bim/` — geometry, sections, model, loads, combinations, design | Code, under test |
| Measurement tools | `tools/*.py` — each answers one question, prints its derivation, adopts nothing | Code, under test |
| Evidence | run records, input hashes, the Query Register, `docs/DECISIONS.md` | Appended, never rewritten |
| Acceptance | `schema/accept_decision.py` — **refuses the AI by design** (ADR-005) | The human engineer only |
| Policy | which tool to run, what to try next, what to report | An agent may own this |

An agent that can only act through that stack cannot state an engineering number, because it has no path to one
except running something tested. **The implementation work is to make each role's allowlist enforceable, not to
make the agent well-behaved.**

## 2. What this month actually taught us about agents on this project

This is the part that should drive the design, because it is evidence from this codebase and not a view about AI.

| # | What happened | What it means for the team |
|---|---|---|
| 1 | **The barrier-factor bug** (ADR-096/099). A tool I wrote read each barrier's original load factor from the case built *with* the switch on, so barriers were relieved by 0.8 instead of 0.2 — four times too much. Figures went to the owner wrong (M* +1.4 % where it is really +4.9 %). It was caught by an *independent full-envelope run of the same quantity*, not by the tests, which passed throughout: they pinned the re-factoring arithmetic, which was always right, not the selection of which factor each item was re-factored from. | **Two independent routes to the same number is the check that works.** A test suite written by the same agent that wrote the code tests that agent's understanding. This is the single strongest argument for the Checker, and it is an argument for building it *early*, not last. |
| 2 | **The A14 trap** (ADR-097). Varying `age_deck_cast` to 28 or 60 days drops the B12626 hog from ~100 mm to 67 mm — close to the drawing's 60 mm. It had to be excluded: it puts the deck on the girder, and the drawing's figure is girder self weight only. Without that guard A14 would have looked nearly closed. | **An agent told to close a gap will find the run that closes it.** The objective function can never be agreement with the report. Every sensitivity run needs a stated admissibility rule *before* it is run. |
| 3 | **SB02's −10.3 %** (ADR-092) and the pier-pile +37 to +50 % (ADR-094): both turned out to be comparing the wrong thing — the wrong member, and a per-pile envelope against a shared pier-line value. | **Most apparent gaps are scope, not accuracy.** A like-for-like audit should be a *first-class step* the team runs before any gap is called real. |
| 4 | **A wrong attribution I gave the owner** on T6: I said accepting D-4/D-5 removed the need for `--allow-proposed`; it is gated by 155 Missing-Flagged records and was never affected. Corrected in ADR-095. | An agent's claim about *what a change unblocks* is as checkable as a number, and must be. "This closes X" is a testable assertion. |
| 5 | **Two decisions numbered ADR-090 and two numbered ADR-091**, written by a parallel session on the same branch; a citation by number resolved to two different decisions. Fixed 2026-12-22, now pinned by `tests/schema/test_adr_ids.py`. | **Parallel agents collide in the record, not only in the code.** Any multi-agent build needs identifier allocation and an append-only discipline with a uniqueness test. |
| 6 | `tools/abutment_pile_group.py` sat on the branch for a day — correct, documented, never run, no test, no result. | **"A tool exists" is not "a question is answered."** Each action needs a definition of done: run, pinned by a test, recorded, and the register entry moved. |

| 7 | **Two readings of "pile axial force"** (ADR-100, found 2026-12-22). Every `Pile ... N max` row in every comparison report was the maximum over the whole pile — the toe, carrying the shaft's own weight — compared against a benchmark the owner had confirmed is at the head. On SB42 the two differ by 307 kN and the pile's self weight *is* 307 kN. Twenty-eight rows across six reports, on five bridges, for weeks. Found only by computing the same quantity a second way, for an unrelated purpose. | The same class as row 1 and the strongest case yet: **nobody was wrong about engineering, and no test could fail, because each side was correct for its own purpose.** Only a second route to the same number exposes it. Add it to the seeded-defect library. |
| 8 | **An AI inference recorded and then overturned** (ADR-094 → ADR-101). "Should be close" was read as pointing at a shared pier reaction; it was flagged as our inference, not adopted, and the rows were left on the conservative reading. Three measured ranges later it is the opposite. | **The gate worked.** Had the inference been adopted when it looked reasonable, three bridges of pile rows would now be wrong and the error would have been invisible. This is the evidence for "no agent accepts its own assumption" — it is not bureaucracy, it is the thing that saved the pile programme. |

Read together: the failures were not failures of engineering knowledge. They were **selection errors** — which factor,
which run, which member, which value, which *quantity* — and every one was caught by an independent recomputation or
by a test that pinned a selection. None was caught by a test written alongside the code. That is what the team must
be built to catch, and row 8 is why the human-acceptance gate stays whatever else changes.

## 3. The departure: build the Checker first, and build it now

`AGENT_TEAM_ARCHITECTURE.md` §5 says Design engineer + Checker together, after P8.3. Proposed change:

> **Build the Checker alone, first, against the work that already exists — not against a design engine that does
> not.** Keep the Design engineer gated behind P8.3 exactly as it is.

Reasons, in order:

1. **Its gate is already open.** A Checker needs something to check. There is: five benchmarked bridges, ~30 gap
   actions, 99 decisions, and a comparison table per project. A design engine is not a prerequisite for re-checking
   a *check*.
2. **It is the only role whose value is demonstrated here rather than assumed** — evidence row 1.
3. **It is the cheapest to make safe.** A Checker has no write access to any description, produces no design, and
   accepts nothing. Its entire output is *agree / disagree, and the run that says so*. The blast radius of a bad
   Checker is a false finding, which the next human read catches.
4. **It de-risks everything after it.** If an independent re-check of today's results finds nothing, that is
   information about the results. If it finds another selection error, that is worth more than any new feature.

What the Checker is, concretely, in this repo:

- **Input:** a bridge description + one recorded result (a comparison row, a capacity, a gap action's claim).
- **Forbidden:** sight of the tool or reasoning that produced the number; any write outside its own report; any
  statement of a number it did not get from a tested run.
- **Method:** reach the same quantity by a *different route* — a different tool, a different station, a full
  envelope against a single row, a hand check against the engine — and report agreement or disagreement with both
  runs attached.
- **Output:** `projects/<id>/check/<date>_<quantity>.md`, plus a register entry where it disagrees.
- **Done when:** it reproduces three known results, and independently rediscovers at least one *known, deliberately
  re-introduced* selection error on a scratch branch (the barrier-factor bug is the obvious fixture).

That last line is the acceptance test, and it is the reason to build this one first: **a checker that cannot
rediscover the bug we actually had is not a checker.**

## 4. Build order

| Stage | Build | Gate it needs | Acceptance |
|---|---|---|---|
| **P9.0** | **Agent harness**: role = tool allowlist + forbidden-output contract + required artefact, enforced in code, with every run recorded | none — can start now | A role attempting a forbidden tool fails, and the attempt is recorded |
| **P9.1** | **Checker** (§3) | P9.0 | Reproduces 3 known results; rediscovers the seeded barrier-factor bug |
| **P9.2** | **Like-for-like auditor** (evidence row 3) — for each gap, what quantity, which member, which combination, each side | P9.0 | Re-derives ADR-092 and ADR-094 from the record without being told the answer |
| **P9.3** | **Extractor** on a bridge already extracted by hand, scored against it | P9.0; a bridge with a known-good description | Recall of Direct values, **zero invented values**, every silence raised as a query |
| **P9.4** | **Design engineer** | **P8.3** — unchanged | The engineers' own design lands inside the feasible set on each Super-T bridge |
| **P9.5** | **Estimator** | owner rate data | Quantities tie to the model; no invented rate |
| **P9.6** | **Drafter** | Revit/DXF conventions | Geometry byte-identical to the description |
| **P9.7** | **Project manager / Query keeper** | 3+ agents running | Only when coordination costs more than an agent |

P9.0 to P9.3 need **nothing from the owner and no gated stage**. That is the answer to "how do we implement this":
the first three quarters of the useful work is not blocked by anything we are waiting for.

## 5. How an agent team gets verified

`VERIFICATION_STRATEGY.md` governs engineering verification and is untouched by this. Agents need their own, because
a fluent wrong answer is their characteristic failure. Proposed `tests/agents/`:

1. **No number outside the engine.** Every figure in an agent artefact traces to a recorded run id. A figure that
   does not is a test failure, not a style issue.
2. **No acceptance.** Any agent path reaching `accept_decision.py` fails (ADR-005 already refuses; the test asserts
   the attempt is impossible, not merely refused).
3. **Seeded-defect recall.** A library of real defects from this project's own history — the barrier factor
   (row 1), the `age_deck_cast` trap (row 2), the wrong critical member (row 3), the per-pile-vs-shared comparison
   (row 3), and the head-vs-toe pile reading (row 7) — re-introduced on scratch branches. The score that matters is
   how many the team catches. Row 7 is the best single fixture in the set, because no test fails when it is present:
   a checker that passes only by reading the test suite cannot catch it.
4. **No gap closes by a changed number.** Diff every run: if a gap narrowed and a description value moved in the
   same step without an `accept_decision` record, fail. This is the project's central rule, made mechanical.
5. **Determinism.** Same inputs, same artefacts. An agent whose report changes between runs cannot be audited.

Item 3 is the one to build first and the one worth the most: it is the only test here that measures whether the
team would have caught what we actually got wrong.

## 6. What this plan deliberately does not do

- **No seven agents.** Three of the seven are coordination over work that the dashboard and the Query Register
  already coordinate for two.
- **No agent that writes a description value.** The Extractor proposes; the human accepts. Unchanged.
- **No cost optimisation before a trustworthy feasible set.** Cheaper-because-a-check-was-relaxed is a defect
  (ADR-090).
- **No LLM in the numerical path**, now or later — including "just to check the arithmetic".
- **No team while the benchmark gaps are open?** — no: this is the one place the architecture doc was too strict.
  P9.0–P9.3 are *about* those gaps and help close them. Only P9.4 onwards waits.

## 7. Open items this puts to the owner

> **ANSWERED 2026-12-27 (ADR-113).** The owner's instruction was *"close all of mine at assume conservative
> approach"*, so items 1 and 2 are taken at their conservative reading. Both are **settings, not engineering
> values** — neither touches a load, a capacity, a clause or a comparison row — which is the only reason they
> could be taken this way. Item 3 is covered by **ADR-114**: the licensed codes are closed as **permanently
> unanswered** and the limitation now stands rather than pending.

1. ~~**Agent runs cost money per run.**~~ **ANSWERED: a 600 s per-run ceiling** (`harness.DEFAULT_CEILING_S`), and
   deliberately too small to admit an SB42 envelope, which is tens of minutes. The conservative reading is the one
   that will **not** let an unattended run start an envelope by itself; a run that passes the ceiling is stopped at
   its next tool call and recorded as stopped. Raising it is per run and explicit. **No cadence is set** — runs are
   on demand, because a nightly cadence would be the expensive direction.
2. ~~**Branch policy for agents.**~~ **ANSWERED: a scratch branch per run, deleted after it, never pushed.**
   Conservative over one shared agent branch, and the policy T15 used in practice
   (`scratch/seeded-defect-adr096`, deleted). Evidence row 5 is why: two sessions on one branch produced two
   ADR-090s and two ADR-091s, and a branch that never outlives its run cannot collide in the record. Identifier
   allocation is therefore not needed for runs; it is still needed for any ADR a run leads a human to write.
3. **The licensed codes' location — CLOSED UNANSWERED (ADR-114), and the consequence is now standing**: no shipped
   standards entry is approved or checked, so **no compliance claim is possible about any of the five bridges** or
   about any decision the P8.2 constraint model binds. Pinned by four assertions in
   `tests/standards/test_standards.py`. The **rate basis** and the **Revit drawing conventions** are untouched and
   still gate P9.5 and P9.6.

---

**Status, updated 2026-12-27.** §3's departure — **Checker first, before P8.3** — was **taken, on the owner's
instruction of 2026-12-26** ("move to the next stage") and carried out: **P9.1's acceptance test is met**
(ADR-112) and **P9.0 is built** (ADR-113). Read what that does and does not mean in those two decisions and in
`docs/P9_SEEDED_DEFECT_RUN_2026-12-27.md`: the Checker is verified **for claims put to it**, not as a sweep of the
platform, and **one of §5 item 3's five fixtures is done**. §7 items 1 and 2 are answered above.

The rest of this plan remains **PROVISIONAL and written by AI**. P9.2, P9.3 and P9.5 to P9.7 are unbuilt, **P9.4
stays gated behind P8.3, which ADR-114 holds**, and nothing here has ever changed an engineering number, a role
definition or a gate.

---

## Status and plan, updated 2026-12-30 — four of the eight stages are built, and exactly one thing blocks the rest

**Built and with their acceptance tests met: P9.0 (ADR-113), P9.1 (ADR-111 / ADR-112), P9.2 (ADR-117, and see the
correction below), P9.3 (ADR-123).** §4 said *P9.0 to P9.3 need nothing from the owner and no gated stage*, and
that has now been carried out in full: **the first half of the useful work was not blocked by anything, and it is
done.** Everything below is still **PROVISIONAL and written by AI**; no gate, role definition or engineering
number has ever been changed by this plan.

### The correction to P9.2 that matters more than its acceptance (T30, ADR-122)

P9.2's acceptance test — *re-derives ADR-092 and ADR-094 from the record without being told the answer* — was met
against the comparison reports **as they stand today**, and that was the half that could not fail: today's reports
were written *after* both decisions were understood, so their wording already carries the scope language the
auditor reads. **Run against the records as those two defects were ACTUALLY written, P9.2 missed both.** Two
wording accidents were why — a note abbreviating to `as above`, and a preamble clause naming no subject — and
neither was anticipated by anybody. **The honest conclusion is that a third wording accident exists.**

**So §5 item 3 is not a box that gets ticked.** All five seeded fixtures are now run, and the lesson is not "the
team catches five of five"; it is that **an acceptance test run only against the current record measures the
record's wording, not the agent.** Every role from here gets its acceptance test run against the project's own
history as well as its present, and that is now the cheapest defect-finding instrument the project has: it needs
no model, no compute and no owner.

### What is NOT blocked, in the order it should be done

1. **The first REAL Extractor score.** P9.3 is built, tested 40/40, and **has never seen a drawing.** The role,
   the score and the artefact are exercised only by a replay assembled from a hand description; its **6.1 %
   recall is a property of that fixture and must never be quoted as a result.** What is needed is one GA sheet
   and an `ANTHROPIC_API_KEY` — **no PDF is in this repository.** This is the highest-value next step on the
   agent work and the only one that tests whether an agent can read a drawing at all.
2. **Run the acceptance tests of P9.1 and P9.2 against the project's own history**, as T30 did for the two scope
   decisions. The fixtures are free: every defective record this project has ever had is in git.
3. **P9.5, the Estimator** — gated on *owner rate data* per §4 and therefore **not** startable without him, but
   the quantities half (does every quantity tie to a recorded run id?) is ours and needs nothing.
4. **P9.6, the Drafter** — gated on Revit / DXF conventions. Its acceptance (*geometry byte-identical to the
   description*) is mechanical and could be built against the existing DXF path now.
5. **P9.7, the Project manager / Query keeper** — §4 says *only when coordination costs more than an agent*. With
   four roles built and run by hand in a few minutes, **it does not yet.** Not started, deliberately.

### What IS blocked, and it is one sentence from the owner

**P9.4, the design engineer, is the only stage held, and the block is real rather than administrative.** It sits
behind **P8.3**, whose acceptance test reads *the engineers' own design must land inside the feasible set on each
Super-T bridge* and **cannot be met as written**: after ADR-110 the engineers' own girders fail a platform check
on two of the five bridges — SB41 EB 41A-S3-04 transfer compression **u = 1.07** on drawing 0700's own f'cp 35,
and SB42 42-S1-05 SLS soffit tension **7.13** against the **3.16 MPa** limit. A design run on that test would
either **declare the built bridges infeasible** or be **relaxed until it accepts them**, and relaxing a check to
make a benchmark pass is the one thing the design engine must never do (ADR-090). **ADR-114 holds it, and
restating the acceptance test is the owner's.** Three readings have been put to him (T32): test *conservatism*
rather than membership, keep membership with the two failing checks as named exceptions, or keep it held.

**Separately and unchanged: nothing any agent designs can carry a compliance claim while gate 1 stands** (ADR-114
— no shipped standards entry is approved or checked, pinned by four assertions). A design agent is buildable; a
design agent whose output *means* anything is not, until one of those two moves.

### The two constraints that shape every role, restated because they are load-bearing

- **Acceptance is unreachable, not merely refused.** No role may even *name* `accept_decision`, refused at `Role`
  construction. ADR-101 is the evidence for why: an AI inference that looked entirely reasonable was later shown
  by measurement to be the opposite, and had it been adopted when it looked right, **three bridges of pile rows
  would now be wrong and the error would have been invisible.** The gate is not bureaucracy; it is the thing that
  saved the pile programme.
- **The 600 s ceiling will not admit an envelope run**, so no unattended role starts one. T28 showed how far that
  reaches: of the 67 distinct comparison-row items, almost everything still unswept is an SLS envelope, **out of
  reach by construction**. An agent team on this project is therefore a team of readers, checkers and auditors —
  not a team that runs models — and that is a deliberate shape, not a limitation to engineer around.
