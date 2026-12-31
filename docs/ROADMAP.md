# Roadmap (P0–P7, agreed 2026-10-23; replaces R0–R9)

## Objective (owner, restated 2026-12-17)

**A master platform: give it the information, and it designs the structure to the code and the engineering context,
then optimises that design.** Everything below is a step towards that, not the thing itself. P0–P7 build the chain
(drawings → description → geometry → sections → model → actions → checks); the objective adds two things the chain
does not yet have — *design decisions made to the code*, and *a design improved against an objective under
constraints*.

Three gates stand between the platform as it is and that objective. They are engineering gates, not coding ones:

1. **Code content is not verified.** The standards data holds 63 entries, all `code-extracted-unverified`, **none
   approved** (P0.3, ADR-019), and the location of the licensed codes is still an owner item. Until those entries are
   checked against the codes themselves, the platform computes *to a transcription of* the code, not *to the code*.
   Nothing the platform produces may be described as code-compliant before that.
2. **The checks are benchmarked, not verified.** Flexure, shear / torsion, SLS, prestress and the plank module all
   run and are compared against the engineers' design reports, but the comparison still carries open differences
   (the gap-closure plan: dashboard `actions`). A design engine is only as sound as the check it designs against, so
   the gaps close first. This is the current work.
3. **Optimisation needs a stated objective and stated constraints.** Deterministic, tested code must evaluate every
   candidate — section, strand count, pile layout — and AI must not produce any engineering number in the loop
   (DEVELOPMENT_PRINCIPLES §3). What is being minimised (cost, mass, depth, carbon) and what bounds it (capacity,
   serviceability, constructability, drawing-fixed dimensions) are the owner's to state before any optimiser is
   built.

**The end state the owner has in mind (2026-12-17):** not one program but a small design office of agents — design
engineer, independent checker, estimator, drafter, manager — each with its own remit and its own forbidden actions,
producing a solution shaped by that project's constraints and its cost. Recorded in `AGENT_TEAM_ARCHITECTURE.md`
(P9). It follows the design engine; a team without a trustworthy engine underneath only produces confident wrong
answers faster.

**Consequence for how work is chosen:** work that closes a benchmark gap, or that turns an Assumed input into a real
one, moves the objective forward. Work that adds a feature on top of an unverified check does not, however well it
demonstrates. The Query Register gate stands throughout: the platform may not accept its own assumptions.


- **Rule:** each stage follows the 10-step process in `DEVELOPMENT_PRINCIPLES.md` §2 and stops for engineer review.
- **Status and gaps:** `CURRENT_STATUS.md`. Verification levels V1–V6: `VERIFICATION_STRATEGY.md`.

**Done before P0:**
- A: sources, build and tests in the repository;
- B1: bridge description format;
- B2: BR13A described in the format;
- v45: one Super-T definition and flange widths per girder.

| Stage | Goal | Main outputs | Acceptance | Was |
|---|---|---|---|---|
| **P0** Audit, architecture, verification | Agreed target and test plan; known baseline | `ARCHITECTURE`, `DEVELOPMENT_PRINCIPLES`, `VERIFICATION_STRATEGY`, `DECISIONS`, `CURRENT_STATUS`; **P0.1 regression snapshot (done)**; **P0.2 format 0.2**; **P0.3 standards framework** | Docs reviewed; snapshot runs twice identically; the test fails on a changed value (met); P0.2 / P0.3 acceptance in their specs | R0 |
| **P1** Geometry engine | All geometry from the bridge description only | Python module: alignment, support lines, bearings, straight girder chords, deck edges, flange edges, headstocks, piles (MGA, stable ids) | 4 validation cases (VERIFICATION §3) to 1 mm; BR13A chords equal the dashboard to 1 mm | R1 |
| **P2** Sections and products | One definition → properties per member segment | Super-T T1–T5 + overrides, open / solid zones, flared flanges, composite, torsion; product library file | Properties to 0.5 % of hand / independent values; FD torsion to 2 % | R2, part of R5 |
| **P3** Model builder + callable core | Model from the description; engine callable without a browser | Grillage, transverse members (not assumed perpendicular), bearings, substructure, springs; members by role; MIDAS .mct writer; Python interface to solver, loads and combinations | V2 model checks pass; BR13A reactions and modes equal the frozen model within tolerance; .mct opens in MIDAS | R3, R4 |
| **P4** Structural verification | Trustworthy actions and checks | Concurrent traffic actions, signed earthquake, pile resultants, stage assumptions resolved; standards data file (ADR-009); design engine E-1 fixed | Independent MIDAS model and benchmarks within tolerance; standards entries checked | R5 |
| **P5** Extraction + decision workflow | PDF → description → decisions in the app | Extraction writes the description and the Query Register; decision review UI; run records; stale marking | A new GA produces a valid description; every value is source-linked | R6, R9 |
| **P6** Second-bridge pilot | Prove it is generic | A different single-span Super-T from PDFs, without code changes | Full chain runs; only data and decisions differ | R8 |
| **P7** Productisation + planks | Web application; plank module | TypeScript front end, API, database, users; precast planks in the product library | Agreed with the owner at the time. **P7.1 web app stage 1 DONE 2026-11-02 (ADR-049)**, brought forward at the owner's request | R7 |
| **P9** Agent team (design office) | A few agents — design engineer, independent checker, estimator, drafter, manager — producing one solution per project to cost and code | Role definitions with explicit forbidden actions, independent-checker protocol, cost from owner rate data, drafting output | The checker catches what the designer missed on a real bridge; no agent ever states an engineering number or accepts an assumption; different constraints give different answers. **Target architecture: `AGENT_TEAM_ARCHITECTURE.md`. Status 2026-12-31: FOUR ROLES BUILT — P9.0 harness, P9.1 Checker, P9.2 Auditor, P9.3 Extractor (never run on a drawing) and P9.4 Design engineer, which has run on SB01 at tier 2 and returned a finding rather than a design. Estimator, drafter and manager not started and should wait on A26** | new |
| **P8** Design engine + optimisation | Produce a design, not only check one; then optimise it | Design-decision catalogue from the 8 example bridges, constraint model, forward design engine (Super-T first), hold-out-validated rule set, optimiser returning a Pareto set | The engineers' own design lands inside the engine's feasible set on each Super-T bridge; rules validated leave-one-out; the optimiser never beats a report by relaxing a check. **Plan: `P8_DESIGN_ENGINE_PLAN.md` (2026-12-17, not started)** | new |

## P0 sub-stages

- **P0.1 BR13A baseline — DONE 2026-10-23** (branch `p0.1-baseline`): `baseline/BR13A/`.
  - Two runs were identical (0 differences in 953 quantities).
  - A perturbed input was detected.
  - Comparator tests pass.
- **P0.2 format 0.2 — DONE 2026-10-24** (branch `p0.2-format`, ADR-008 / 017): 47 / 47 tests pass. Details in `FORMAT_0_2_SPEC.md` §6.
- **P0.3 standards-data framework — DONE 2026-10-24** (branch `p0.3-standards`, ADR-009 / 019). 63 entries inventoried, **none approved**; 28 / 28 tests. Details in `STANDARDS_DATA_SPEC.md` §5.
- **P1 geometry — DONE 2026-10-24** (branch `p1-geometry`, ADR-020): 36 / 36 tests. Details in `P1_GEOMETRY_METHOD.md`. BR13A geometry is provisional until D-34 is accepted.
- **P2 sections — DONE 2026-10-24** (branch `p2-sections`, ADR-021): 24 / 24 tests. Details in `P2_SECTIONS_METHOD.md`. BR13A sections are provisional until D-34 / D-35 / D-36 are accepted.
- **P3a superstructure model + solver — DONE 2026-10-24** (branch `p3-model`, ADR-022): 28 tests. Details in `P3_MODEL_METHOD.md`.
- **P3b stage 1–2 substructure + elastic bearings — DONE 2026-10-24** (ADR-023): 35 tests; `P3_MODEL_METHOD.md` §5.
- **P3b stages 3–5 SDL, MIDAS .mct writer, modes — DONE 2026-10-24** (ADR-024): 51 tests; `P3_MODEL_METHOD.md` §6. The .mct awaits the engineer import test.
- **P3c stage 1 traffic M1600 / S1600 — DONE 2026-10-24** (ADR-025): 20 tests; `P3_MODEL_METHOD.md` §7.
- **P3c stages 2–5 thermal, horizontal, wind, earthquake — DONE 2026-10-25** (ADR-026): 70 tests; `P3_MODEL_METHOD.md` §8.
- **P3c AS 5100.2 combinations — DONE 2026-10-25** (ADR-027): 27 tests; `P3_MODEL_METHOD.md` §9. Finding M-4.
- **P3c close-out: girder and sill responses, combined-action schedule — DONE 2026-10-25** (ADR-028): `P3_MODEL_METHOD.md` §9.1. P3 acceptance still needs the engineer's MIDAS import test (X-2).
- **P4 plan drafted 2026-10-25** (`docs/P4_PLAN.md`, for owner review; non-blocking). 
- **P4.1 concurrent traffic actions — DONE 2026-10-25** (branch `p4-verification`, ADR-029): `P4_VERIFICATION_METHOD.md` §1. 
- **P4.2 concurrent combinations — DONE 2026-10-25** (ADR-030): `P4_VERIFICATION_METHOD.md` §2. 
- **P4.3 signed earthquake and pile resultants — DONE 2026-10-25** (ADR-031, method for the engineer to confirm): `P4_VERIFICATION_METHOD.md` §3. **P4.4 (independent MIDAS model) waits for the owner; next autonomous: P4.5 design engine.**
- **P4.5 stage 1 flexural strength — DONE 2026-10-25** (ADR-032): `P4_VERIFICATION_METHOD.md` §4; E-1 needs the worked example's source. 
- **P4.5 stage 2 SLS strain plane and N–M — DONE 2026-10-25:** `P4_VERIFICATION_METHOD.md` §5. 
- **P4.5 stage 3 shear and torsion — DONE 2026-10-25:** `P4_VERIFICATION_METHOD.md` §6. 
- **P4.5 stage 4a reference benchmark + design stations — DONE 2026-10-25** (ADR-033): `P4_VERIFICATION_METHOD.md` §7; BR13A design blocked by fpb, effective prestress, fitments, deck bars. 
- **P4.5 stage 5 losses, inputs, girder ULS flexure — DONE 2026-10-25** (ADR-034): `P4_VERIFICATION_METHOD.md` §8; D-42 Assumed inputs.
- **P4.5 stage 6 staged SLS, cracking moment, minimum strength — DONE 2026-10-25** (ADR-035): §9. 
- **P4.5 stage 7 SLS free strains — DONE 2026-10-25:** §10. Shear at stations waits for fitments (owner) and the torsion-box mapping. 
- **P4.4 agent part — DONE 2026-10-25** (ADR-036): `P4_VERIFICATION_METHOD.md` §11; the MIDAS run and first export are the owner's. 
- **P5 plan — 2026-10-25** (`P5_PLAN.md`). **P5.1 run records / stale, P5.2 Query Register, P5.3 takeoff import (interchange sheet), P5.4 decision tool + review page — DONE 2026-10-25** (`P5_METHOD.md`, ADR-037 / 038). 
- **P5.5 first pass — 2026-10-25** (`P5_METHOD.md` §5): text layer, 47 re-found, 19 queries, D-43 proposed. Second pass (visual) and P6 (second bridge) need the owner's material.
- **2026-10-26 — development values accepted (ADR-040); P4.5 stage 8 shear / torsion at stations DONE** (§12, ADR-039). Next: grillage torsion approach (P4-6), solid end blocks, then P6.
- **P1 plan:** `docs/P1_GEOMETRY_PLAN.md`, for review.
