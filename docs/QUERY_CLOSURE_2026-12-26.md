# Closing the designer queries UNANSWERED for this bridge set (2026-12-26)

Decision: **ADR-110**. Owner instruction, 2026-12-26: *"Don't have access to the designer in this time, close the
questions for this bridge."*

## What "closed" means here, and what it does not

These six questions are **closed as a queue, not as engineering**. Not one of them has been answered, and nothing in
this file answers one. Each is closed by **recording the reading the platform already carries, confirming it is the
conservative one, and making the resulting difference a permanent stated limitation of this bridge set** instead of
a pending query.

**No value was adopted, no description was written, no comparison row was changed, and no number was moved to suit
a report.** Closing a query this way costs nothing in integrity precisely because the platform already held the
conservative reading in every case — which is why it can be done at all. Had closing one required choosing a value,
it would have stayed open.

**The Query Register gate stands unchanged.** An AI cannot accept its own assumptions, and nothing here is an
acceptance. These are recorded as *unresolved differences carried forward*, which is the opposite of an acceptance:
an accepted value disappears from the register, and these stay in it.

## The six, as closed

| # | Query | Reading the platform carries | Is it the conservative one? | Consequence now made permanent |
|---|---|---|---|---|
| 1 | A23 — is table 1 per-pile at the **piers**? | worst pile under the worst load position | **Yes** — worst-pile gives +37 to +50 % against table 1; the shared reading gives −5.5 to +8.2 % and would have *flattered* the comparison | The pier pile difference of **+37 to +50 %** stands as an **unresolved scope difference**, not a model error, and not a closed one |
| 2 | Q6 — drawing 0201 table 1 or report table 5-5 at SB01 B1 / SB02? | the comparison rows are set against **table 1** | **No, and this one is now carried both ways** — table 5-5 is the higher benchmark at three of the four abutments | SB01 and SB02 carry **two stated differences**: −5.5 to −25.0 % against the drawing and **−25.0 to −28.8 % against the report**. The report figure is the one to quote where only one can be. |
| 3 | Q5 — the abutment above the sill, the sill length, the fill | sill at the pile heads and **nothing above it**; no fill on the buried sill | **Yes** — adding either term moves our figure *towards* table 1, so leaving them out keeps the difference at its widest | The six Sydney Gateway abutments keep a **−13.6 to −38.3 % ULS** difference of which **only the column term (4.3 to 14.4 %) is certain**. The fill term is **not counted**, and the sill length is permanently absent from this set. |
| 4 | Q4b — which table carries the in-service SLS soffit stress? | table 4-30 read as a concrete soffit tensile stress, against 0.5 √40 | **Yes** — it is the reading that produces an exceedance rather than hiding one | **SB42 girder 42-S1-05 stands with an unexplained SLS soffit tensile exceedance of 3.97 MPa (7.13 against 3.16 MPa).** Every modelling candidate is measured and ruled out. The platform **does not claim this girder satisfies SLS.** |
| 5 | T6 — which f'cp at transfer on SB41 EB? | **f'cp 35 MPa**, Direct from DRG-0700 general notes | **Yes** — 35 gives the lower limit, 21.00 MPa | **SB41 EB girder 41A-S3-04 FAILS its transfer compression check: u = 1.07 at x = 8.44 m.** Already reported as EXCEEDS in `projects/B12460/model/B12460-S3.girder_checks.md`. This is now a standing finding, not a pending question. |
| 6 | A18 — fpb 1,695 / E 205, or 1,860 / 195? | **fpb 1,860 MPa, Ep 195,000 MPa**, Direct from RPT-410001 table 2-3 and agreeing with the drawings | **No — this is the only one where the carried reading is the LESS conservative** | Our flexural capacity is **about 2 % higher** than it would be on the engineer's strand basis. Adopting 1,695 would mean changing a two-source Direct value to match an undocumented one, which is forbidden; so the **+2 % is recorded as a residual overstatement on every capacity comparison** in this set. |

## The two that could not be closed at all

1. **Gate 1 — the licensed AS 5100 folder.** 63 standards entries remain *code-extracted-unverified*. No reading of
   the drawings closes this and no conservative default substitutes for it: a clause factor the platform read out of
   its own code is not a verified clause factor. **The platform cannot make a compliance claim about any of these
   bridges, and the P8.2 constraint model cannot make one about any decision it binds** (15 decisions, 14 code
   entries, zero verified). This is the owner's to supply and it is unaffected by the designer's absence.
2. **A13 — the geotechnical report.** Soil springs stay D-1 placeholders, so **every pile moment in this set (−44 to
   −53 % against table 1) remains outside comparison** and is flagged, as approved on 2026-12-17.

## What this costs, stated plainly

**Three of the five benchmarked bridges now carry a named, permanent, unresolved engineering difference**, and two
of those are checks that do not pass:

- **SB41 EB 41A-S3-04 — transfer compression u = 1.07, FAILS** on the drawing's own f'cp.
- **SB42 42-S1-05 — SLS soffit tension 7.13 MPa against a 3.16 MPa limit, exceedance unexplained.**
- **SB01 / SB02 — abutment pile SLS 25 to 29 % below the design report's own table 5-5**, cause unidentified.

These are not software defects and no test failure corresponds to them; the suite is 721 PASS / 1 FAIL and that is
irrelevant to them. **Software tests passing says nothing about whether these bridges are safe or compliant**, and
with gate 1 open the platform cannot say either. Every report continues to carry *"preliminary — not for
construction"*, and on this set that wording is now load-bearing rather than boilerplate.

## The consequence for P8.3 that has to be faced before it is built

`docs/ROADMAP.md` S42 and `docs/P8_DESIGN_ENGINE_PLAN.md` set P8.3's acceptance test as: **the engineers' own design
must land inside the feasible set on each Super-T bridge.** That test assumed the benchmark differences would be
closed. They are now closed *as unresolved*, which breaks the test in a specific way:

- on **SB41 EB** the engineers' own girder **fails** a platform check, so it cannot land inside a feasible set that
  includes that check — the engine would have to declare the built bridge infeasible;
- on **SB42** the same is true at SLS;
- so a P8.3 run on this set would either reject the engineers' designs, or be relaxed until it accepts them — and
  relaxing a check to make a benchmark pass is the one thing the design engine must never do.

**This does not block P8.3 from being built, but it does mean its acceptance test must be restated before it is**,
and restating an acceptance test is an owner decision, not an AI one. The honest options are to accept the
engineers' design as feasible *except on the named checks*, or to hold P8.3's acceptance until gate 1 and the two
failing checks are resolved. Recorded here, not decided.

## What was and was not done to the repository

- **Changed:** this file; `docs/DECISIONS.md` (ADR-110); `docs/DESIGNER_QUERIES.md` (the six marked closed-unanswered
  with their consequence); `docs/VERIFICATION_STRATEGY.md` §7 (the standing limitations, where engineering
  verification is kept apart from software test results).
- **Not changed:** every bridge description; every comparison row; every platform number; the Query Register's
  acceptance state. `tools/query_register.py` still refuses AI acceptance, as it should.
