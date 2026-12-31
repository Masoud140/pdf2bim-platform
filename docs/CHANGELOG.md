# Changelog

Meaningful project changes, newest first. Details are in the linked documents and commits.

## 2026-12-31 — P8.3 and P9.4 built; the design half of the project starts running

- **P8.3, the forward design engine** (`pdf2bim/design/engine.py`), on an acceptance test **restated provisionally**
  by ADR-125: *no less conservative than the engineers' on every check the platform can evaluate*, in place of
  membership of the feasible set. Membership could not be met without relaxing a check (ADR-090). 24/24.
- **P9.4, the Design engineer** (`pdf2bim/agents/designer.py`), a `Role` on the existing P9.0 harness. 25/25.
  **Four of the four unblocked agent stages are now built, and this one has run on a real bridge at tier 2.**
- **First real design run, SB01 G01-01: the feasible set is EMPTY** and the acceptance test returns
  `no_selection`. That is the designed outcome, not a failure — the only way to produce a design there was to
  relax the check the candidates fail, and the engine does not have that move.
- **Three findings, and the second is the one that matters:**
  1. the restated test is **gameable on tier 1** (every tier-1 check improves as prestress is removed; the
     cheapest tier-1-feasible candidate is 8 of the drawing's 48 strands) — refused in two places;
  2. **"two of the five" understated it** — the transfer compression check exceeds on **four** bridges and
     **40 of 45 girders**, the named bridge is the mildest of them, and the worst (SB41 WB, 1.23) had never
     been named. Now **A26**, the highest-value item on the platform's side;
  3. a full step-2 sweep is ~800 s against the 600 s harness ceiling; a bisection was considered and rejected
     because the sweep is non-monotone in five checks.
- **ADR-127: the standing designer register.** The items only the designer can settle move to
  `docs/STANDING_DESIGNER_REGISTER.md`; the daily list stops re-issuing them. The platform no longer blocks on
  any of them.

## 2026-12-26 (later still) — P9.1 stage 1: the Checker exists, and it demonstrably disagrees (ADR-111)
- **Why this and not P8.3.** The owner asked to move to the next stage. **P8.3 could not be started honestly** — ADR-110 broke its acceptance test (*the engineers' own design must land inside the feasible set*), because their own girders now fail a platform check on SB41 EB and exceed at SLS on SB42; a run would either declare the built bridges infeasible or be relaxed until it accepts them, and restating an acceptance test is the owner's decision. **P9.1 needs no clause, no drawing and no answer from anyone.**
- **`pdf2bim/agents/checker.py` + `tools/checker.py`.** A description plus **one recorded figure** in, an **independent route** to the same quantity, AGREE / DISAGREE / CANNOT EVALUATE out with both figures and the workings. **Two parts of the contract are enforced in code:** a route is handed the description only and **never the claim**, so it cannot read the answer; and every figure carries provenance, with `check()` **rejecting outright** a route that returns the recorded figure as its own — the passthrough failure mode.
- **First route, `shaft_self_weight_arithmetic`:** π/4 · D² · (rl_top − rl_toe) · γ from Direct values, **no model built, no section library, no solver**, so it shares no code with the engine under test. It **refuses rather than assumes** on any missing input.
- **Reproduced two known ADR-103 results from outside the producing tool:** SB01 **A01-11 407 → 407.104 kN (+0.025 %)**, **B01-11 465 → 464.903 kN (−0.021 %)**. Reports in `projects/B12452/check/`.
- **And it disagrees when it should:** the same route against a deliberately wrong 520 kN returns **DISAGREE at −21.7 %**, and a 2 %-out figure fails a 1 % tolerance. A disagreement is reported as **a finding, not a correction**.
- **Stage 1 only, and the acceptance test is NOT met:** §3 requires three known results reproduced *and* independent rediscovery of a seeded selection error; two are reproduced and no seeded-defect run has been attempted. **The Checker is not yet a verified checker.** P9.0, the harness, is not started.
- **Suite: 752 PASS / 1 FAIL** — 721 plus exactly the 31 of the new suite, so nothing regressed; the one failure is still the font-blocked `mct writer P3b`. Nothing adopted.

## 2026-12-26 (later) — the six designer queries CLOSED UNANSWERED; two failing checks become standing findings (ADR-110)
- **Owner instruction:** no access to the designer in this period, close the questions for this bridge set. Done — **closed as a queue, not as engineering.** Not one was answered. Each closed on **the reading the platform already carried**, with the difference converted from a pending query into a permanent stated limitation. **Nothing adopted:** no value accepted, no description written, no comparison row changed, Query Register gate untouched.
- **Five of the six were already on the conservative reading**, which is why closing cost nothing: pier piles on worst-pile (+37 to +50 %), the abutment with no fill counted (−13.6 to −38.3 % ULS, only the column term certain), table 4-30 read as a soffit stress (SB42's 3.97 MPa exceedance kept), f'cp 35 from DRG-0700, and Q6 now carried **both** ways (SB01 / SB02 **−25.0 to −28.8 % against report table 5-5**). The **sixth is the exception and is stated as such:** our fpb 1,860 / Ep 195,000 is Direct from two sources and the engineer's 1,695 / 205 was **not** adopted, so a **+2 % capacity overstatement** is recorded rather than corrected.
- **Two checks that do not pass are now standing findings, not pending questions:** **SB41 EB 41A-S3-04 transfer compression u = 1.07, FAILS** on the drawing's own f'cp; **SB42 42-S1-05 SLS soffit tension 7.13 against 3.16 MPa, unexplained.** No test failure corresponds to either — a passing suite says nothing about them. §6's design gate is met on **no** bridge in this set.
- **Not closable by any reading, and not the designer's:** gate 1 (63 unverified standards entries — no compliance claim is possible) and A13 (the geotechnical report). Both the owner's to supply.
- **Flagged for decision, not decided:** P8.3's acceptance test — *the engineers' own design must land inside the feasible set* — breaks on this set, because on SB41 EB and SB42 the engineers' own girders fail platform checks. Restating an acceptance test is the owner's call.
- `docs/QUERY_CLOSURE_2026-12-26.md`, `docs/VERIFICATION_STRATEGY.md` §7, `docs/QUERY_LETTER_2026-12-26.md` (kept ready to send — every query reopens the moment he answers). Documentation only; no code changed, so the suite stands at 721 PASS / 1 FAIL from this morning, with the ADR-id and Query Register guards re-run (8/8 and 8/8).

## 2026-12-26 — T10: SB01's residue is a BENCHMARK question; T11: the switch caveat discharged on the whole set (ADR-108, ADR-109)
- **ADR-108 (T10 / A10).** New `tools/benchmark_ratio_check.py` asks whether the benchmark agrees with itself. On SB01 and SB02 — the two bridges with nothing above the sill, where ADR-107's attribution cannot apply — **every ULS row agrees within 4.2 to 5.5 %** and the whole apparent under-read sits in the SLS rows. Table 1's ULS value is **4,210 kN at BOTH SB01 abutments** while its SLS values differ by **700 kN (25.1 %)**; the platform's own ULS/SLS ratio is 1.530 and 1.529 and its permanent load path at the two abutments is symmetric to **0.4 %**. Each description already recorded a second benchmark — **report table 5-5**, SLS 3,573 / 3,515 / 3,281 — against which the platform under-reads by a consistent **25 to 29 % at all four abutments**, the drawing agreeing with the report at SB01 A1 and disagreeing at the other three by 12 to 21 %. **Independently corroborates ADR-107:** the six abutments with a stack read −13.6 to −38.3 % at ULS, SB01 and SB02 read −4.2 to −5.5 %, and unmodelled structure is permanent weight that must show at ULS too. It does **not** settle which SLS value is right — if table 5-5 governs the gap is real and uniform. **No comparison row changed.** `docs/T10_SB01_ABUTMENT.md`, Q6 in `docs/DESIGNER_QUERIES.md`; tests **20/20**.
- **ADR-109 (T11 / A20 / A04).** `tools/switches_envelope.py` run on **SB02 and SB41 WB**, the two bridges it had never been run on. Governing row and governing response **unchanged on both**, as on the other three: five bridges, **16,526 ULS responses evaluated twice each**. The single-row caveat every A04 / A20 figure has carried since ADR-089 is now discharged across the whole example set. Each base run reproduces its own committed comparison row to the kilonewton-metre. A caveat closed, not a gap; no switch is on in any project.
- **Suite:** **721 PASS / 1 FAIL** across 41 python suites plus every `*_t` JS suite green — exactly 701 + the 20 of the new suite, so nothing regressed; the one failure is still the deliberately unfixed font-blocked `mct writer P3b`. Nothing adopted anywhere: no description written, no value accepted, no engineering number moved to suit a report.

## 2026-12-25 — T8: part of the abutment pile under-read attributed, and the two flagged rows resolved (ADR-106, ADR-107)
- **ADR-107 (T8).** The Sydney Gateway bearing seats sit **4.96 to 6.11 m above the top of the modelled sill**: unmodelled abutment structure, the A12 pier fix never applied at an abutment. Bounds **≥ 35 to 86 %** of A10's remaining gap from Direct values — the column extensions certain (4.3 to 14.4 %), the fill on the buried sill the large term, bounded from below by the pile line. SB01 (seats 0.53 m *below* the sill top) and SB02 (0.010 m) have nothing unmodelled and the smallest under-reads, which is the result's own corroboration. Conditional on whether fill bears on the buried sill; the sill length is not dimensioned in any of the six. **No comparison row changed.** `tools/abutment_stack_gap.py`, `docs/A10_ABUTMENT_STACK.md`, Q5 in `docs/DESIGNER_QUERIES.md`; tests 19/19.
- **ADR-106.** The two rows ADR-103 flagged are resolved: removing `loads.hlp_positions` reproduces both recorded figures **exactly** (3,213 and 3,945 kN), so they were pre-change runs, not a discrepancy. New `--drop <dotted.path>` what-if, which refuses if the field is absent.
- **Suite:** 701 PASS / 1 FAIL (the font-blocked `mct writer P3b`). Nothing adopted.

## 2026-12-25 — the 28 pile rows re-issued, A14 bounded exhaustively, P8.2 started (ADR-103, ADR-104, ADR-105)
- **ADR-103 (A10).** All 28 marked pile axial rows re-issued on the **pile HEAD** reading across six comparison reports; nine runs, and the self-weight check held on **all 66 piles** (SLS = the shaft weight to the kilonewton, ULS = that weight at ×1.200). **Six rows that read above drawing 0201 table 1 now read below it** — the apparent SB01 / SB02 agreement was the shaft's own weight on our side of a benchmark that excludes it, so the under-read is wider than recorded. New `tools/pile_head_reissue.py`; tests 16/16.
- **ADR-104 (A14).** `tools/hog_sensitivity.py --stack` — the exhaustive combined bound, **864 runs**. No combination of the unknown inputs reaches drawing 109201's 60 mm hog (closest **84.6 mm, +41.0 %**), and the inputs are not independent, so a greedy stack would have been a guess. **A14 moves to the designer.** `docs/A14_HOG_BAND.md`; tests 15/15.
- **ADR-105 (P8.2 stage 1).** `pdf2bim/design/constraints.py` + `tools/constraint_report.py` → `docs/CONSTRAINT_MODEL.md`. 15 design decisions bound to 14 code entries, **0 verified**, so `feasible()` returns `compliant = None` everywhere with its reason — a clause bound carries the standards entry **id** and never a value of its own. Tests 20/20.

## 2026-12-15 — SB01 girder capacity on both bases (gap-closure action A02)
- Muo 18,076 vs report 17,057 = +6.0 %, against phiMu -15.2 %. All five report-checked bridges now on one basis.

## 2026-12-15 — OpenSeesPy cross-check, stage 1: closed forms, BR13A grillage, shear terms (ADR-087)
- Euler model agrees to 6e-9 relative (nothing faked: joint offsets in the transformation, link shear distance native).
- First independent check of the solver's shear areas: as-built grillage within 1.8e-5.
- Finding: `ElasticTimoshenkoBeam` ignores `-jntOffset`'s rigid arms; the converter refuses that combination and a test pins it.
- Stage 2: integrated model (links with length, piles, 148 soil springs) to 1.3e-10 m; equilibrium check added.
- Stage 3a: modes. Torsional rotary inertia confirmed against a closed form (ours polar, OpenSees J); `-jntOffset` mass defect pinned; first 6 frequencies agree to 7.9e-6 / 6.0e-5 once conventions match.

## 2026-11-23 — PyNite cross-check: integrated model, natural frequencies, integral links (ADR-087)

## 2026-11-23 — Plank design on the radial model (ADR-086 stage 4b-5)

## 2026-11-23 — Load cases on the radial model (ADR-086 stage 4b-4)
- Radial deck-edge lines; deck-end lines, earth pressure and wind generalised.

## 2026-11-23 — Substructure on curved supports (ADR-086 stage 4b-3)
- Sill, piles, bearings and backfill springs along polyline supports; equal-station label fix.

## 2026-11-23 — Radial plank grillage (ADR-086 stage 4b-2)
- `pdf2bim/model/radial.py`.

## 2026-11-23 — Radial (fanned) member geometry (ADR-086 stage 4b-1)
- Member setout fields; `build_geometry` radial mode.

## 2026-11-23 — Solver cross-checked against PyNite (ADR-087)
- `tests/verification/` converter + test; `requirements-dev.txt`.

## 2026-11-20 — SB43 survey (ADR-085 stage 4a, ADR-086 proposed)
- `projects/B12468/extraction/`: SURVEY.md, Table 1 plank supports (91 planks).

## 2026-11-20 — Prestressed planks (ADR-085 stage 3c-2)
- Losses analysis and staged SLS / ULS on plank lines; plank fields jacking_ratio, age_at_transfer, age_deck_cast.

## 2026-11-20 — Plank decks in the girder checks tool and the app (ADR-085 stage 3c-1)

## 2026-11-20 — Plank decks: shear / torsion and interface shear demand (ADR-085 stage 3b)

## 2026-11-20 — Plank decks: RC plank flexure and SLS bar stress (ADR-085 stage 3a)
- `pdf2bim/design/plank_design.py`.

## 2026-11-20 — Plank decks: integral abutments (ADR-085 stage 2b)
- `supports[].abutment_spring`; integral supports fix the plank-to-headstock connection and add backfill springs.

## 2026-11-20 — Plank decks: grillage on bearings (ADR-085 stage 2a)
- Builder and thermal take plank lines; combined actions run on a plank deck.

## 2026-11-20 — HLP from the cover sheet (ADR-084)
- `loads.hlp_positions`; SB41 WB three cover-sheet positions; BR13A HLP400 added (D-49, proposed); other bridges checked.

## 2026-11-20 — HLP central-gap variants on continuous bridges (ADR-082 stage 7)

## 2026-11-19 — App: continuous bridges (ADR-082 stage 6)
- A span project listing its bridge's spans (`custom.continuous_spans`) runs combined actions and girder checks on the joined model; MIDAS export works without a documented base point (true survey coordinates).

## 2026-11-19 — Bridge Studio: HLP400 (ADR-083)
- HLP400 heavy load platform in the Studio (ported from the platform engine, checked equal), with optional half M1600, its own combinations and the Moving / Live-load pages. Studio v22.

## 2026-11-19 — Continuous spans, stage 5 (ADR-082)
- Earthquake RSA on the joined model; braking and centrifugal applied once for the whole bridge.

## 2026-11-19 — Continuous spans, stage 4b (ADR-082)
- Hogging check over the pier with the deck reinforcement (0850) and stress bars (0575); deck bars in the open-station sections on continuous runs; required stress bar force reported against the (missing) UTS.

## 2026-11-19 — Continuous spans, stage 4a (ADR-082)
- Construction staging read from the SB41 WB drawings (girder self weight simply supported, deck on the continuous girders); stress bars recorded; girder checks use the staged non-composite moment.

## 2026-11-19 — Continuous spans, stage 3 (ADR-082)
- `combined_actions` / `girder_checks` tools accept one description per span and run the joined model; girder summary shows hogging utilisation; SB41 WB continuous comparison report.

## 2026-11-19 — Continuous spans, stage 1 (ADR-082)
- `pdf2bim/model/continuous.py` joins per-span models into one (shared pier nodes, members and bearings merged; optional ties across two bearing rows). Span results (before continuity) carried onto the joined model; combined actions (ULS / SLS envelopes) on the joined model with self weight staged simply supported. Not yet used by the chain.

## 2026-11-19 — Alignment views (ADR-081)
- Platform geometry.json carries control-line samples and crossfall; Studio tab shows plan (MGA), profile, crossfall and set-out from it.

## 2026-11-19 — Studio ULS combinations and negative gradient (ADR-080)
- Generate adds ULS traffic + thermal / wind-with-traffic rows, wind-with-traffic + traffic, thermal at 1.25; negative gradient case and inputs.

## 2026-11-19 — Per-girder strand patterns in the optimiser and assistant (ADR-079)
- Strand search on a chosen pattern; assistant can list patterns and propose strand changes to one of them.

## 2026-11-19 — Studio live-load model page
- New tab stating what the moving-load analysis applies: design lanes and layouts, M1600 / S1600 axle drawings and data, DLA, UDL, accompanying lane factors, where traffic enters the combinations.

## 2026-11-18 — Studio drawing zoom
- Wheel zoom, drag pan and double-click reset on the section drawings.

## 2026-11-18 — Temperature gradient in the Studio service checks (ADR-078)
- Gradient stresses added to SLS combinations that include it; Generate builds the AS 5100.2 lead / companion SLS set.

## 2026-11-18 — Studio design tab complete (ADR-077)
- Point of interest: cracked-section stage and shear / torsion detail with V–M interaction; Stages page: add your own construction stages (temporary or staying loads), used by losses, hog, stage stresses and (staying loads) the grillage SDL.

## 2026-11-18 — Moving loads for headstocks and piles (ADR-076)
- Moving loads tab shows the governing lane layout and load positions for headstock moments and pile-head axial forces; the read-only online copy includes traffic.json and the Loads tab.

## 2026-11-18 — Member pick in the 3D model view (ADR-075)
- Click a member in the app's Model 3D tab to see its nodes, length, E / A / I / J / w and end displacements.

## 2026-11-18 — Strand placement cover check (ADR-074)
- Platform prestress checks report clear cover per strand vs max(1.5 aggregate, 2 db, 40); Studio requirement aligned; Studio republished.

## 2026-11-18 — Benchmarks re-run with the cap
- SB42, SB41 EB, SB41 WB chains re-run; comparison reports regenerated (values unchanged).

## 2026-11-18 — Strand capacity inside the development length (ADR-073)
- ULS bending caps strand stress inside Lp (σpe at the transmission length rising to fpb at Lp) in the platform and the Studio; Studio artifact republished.

## 2026-11-18 — SB41 WB (B12459) indicative run
- Drawing values for two spans (`projects/B12459/extraction/values.py`), descriptions, chain runs and an indicative comparison with report tables 4-27 / 4-28 (continuity not modelled). SB41 EB values: girder_options row order fixed (one value had been refused).

## 2026-11-17 — SB41 EB (B12460) verified
- Drawing values for four spans (`projects/B12460/extraction/values.py`), span descriptions, chain runs and the comparison with design report RPT-410001 tables 4-31 / 4-32 and pile table 0201.

## 2026-11-17 — Rules kept in both places
- Housekeeping: all Project knowledge docs now have repository copies (seven older docs added with status notes); outdated Tier 3 note in NEXT_SESSION corrected.
- Owner instruction: every rule change goes to the repository and the Project knowledge in the same session (`DEVELOPMENT_PRINCIPLES.md` §5 item 8). New `docs/project_knowledge/` holds repository copies of the Project-only rule docs; prestress rules, verification strategy, control-line method (§2a back-bearing lesson) and tagging standard (platform tags) updated in both places.

## 2026-11-17 — Platform prestress checks (ADR-072)
- Transfer stresses (0.5–0.6 f'cp; 0.25 / 0.5 √f'cp), TfNSW BTD 2011/06 debonding (50 %, adjacency), development length (flags ULS stations). New register entries and `standards/data/TfNSW.json`.

## 2026-11-17 — Studio 3D frame (ADR-071)
- 3D bridge model page: animated deflected shape of the analysis frame: dead load (girder alone + composite SDL), braking, transverse wind, uniform temperature, the 12 frame modes, and an M1600 truck (wheel loads, static) crossing, alone or on top of dead load. Exaggeration and largest movements shown on screen.
- Six freedoms per node; bearings as 3D springs; abutment sill beams, piles and soil springs; braking, centrifugal, transverse wind and uniform temperature cases; frame modes and response spectrum earthquake (EQx / EQy) with combinations. Rigid-support option reproduces the old grillage to 4.6e-11.
- `docs/STANDARDS_CLAUSE_CAPTURE_PROMPT.md`: prompt for capturing standard clauses into a library with Claude in Chrome.

## 2026-11-16 — Studio earthquake and vibration modes (ADR-070)
- Earthquake & modes page: six vertical modes of the deck (frequency, period, mass participation, shape plot); equivalent-static earthquake forces on the abutment pile groups with the design spectrum and a pile moment check.

## 2026-11-16 — Studio dashboard parity, second pass (ADR-069)
- Properties and Boundary conditions pages; all loads listed (greyed where not applicable); editable construction stages; point-of-interest staged SLS stress diagram on the Super-T design page.

## 2026-11-16 — Studio Tier 3 (ADR-068)
- Stages, hog & temperature page; Bearing actions page; vertical wind cases and combinations; girder bars in ULS bending and on the section; per-girder strand patterns; S-1…S-4.

## 2026-11-16 — App Tier 2 (ADR-067)
- Loads tab (P9.6); Moving loads tab with engineer-defined lane layouts, governing load positions and influence lines (P9.7); Needs review tab; Materials and Member properties cards; per-girder design by copying a Super-T type.

## 2026-11-16 — Studio Moving loads page
- Studio: typical deck cross-section (all girders to scale, barriers, carriageway, design lanes; click to select a girder) on the Super-T design page; dimensions on the girder section; fixed Overview / Reports crash on check rows without a utilisation (ADR-064 information rows).
- ADR-066: AS 5100.2 design lanes (sweep or manual), influence lines, governing lane layout and vehicle / UDL positions behind any envelope value; pick a member on the plan. Studio tests 14/14. App version is backlog P9.7.

## 2026-11-13 — Standards Agent handoff
- ADR-065: the Standards Agent starts as a separate project; interface in `docs/STANDARDS_AGENT_CONTRACT.md`.

## 2026-11-10 — Prestress rules
- Fact-checked prestress/debonding rules (`docs/PRESTRESS_DESIGN_RULES.md`); Studio: TfNSW debonding rule with adjacency, transfer stress distribution choice, development-length flag (ADR-064); SB01 haunch from levels (18–38 mm; re-run: M* −2.1 %, φMu −15.1 % against the report); traffic concurrent-state speed fix (SB01 actions step from more than 2 h to about 10 min).

## 2026-11-09 — Bridge Studio: crack control and validation
- Crack-control class per AS 5100.5 Cl 8.6.2.1 (u / a / b), staged cracked-section tendon stress increment, girder station table, anonymised Validation page (ADR-063).

## 2026-11-08 — Bridge Studio
- New `studio/` application: generic case studies, grillage and moving loads, Super-T design checks, 3D model, dependency-tracked results, PDF/Excel/HTML reports, experimental AI assistant and optimiser (ADR-061).

## 2026-10-26 — MIDAS import feedback
- `*SPRING` field order corrected from the engineer's MIDAS Civil import of BR13A revision 44 (1184 errors, all in the spring block: 6 YES/NO + 2 real-number errors per line). Lines now carry six YES/NO flags before the stiffnesses and DAMPING + six coefficients before GROUP. No errors were reported for `*ELASTICLINK`, nodes, elements, materials, sections, supports or self weight. Springs stay UNVERIFIED until a clean re-import.

## 2026-10-26 — Development values accepted; shear / torsion at stations (branch `p4-verification`)

- **Owner instruction (ADR-040):** BR13A is for software development; reasonable code / practice values may be assumed, changeable. D-34 … D-43 accepted; D-44 (top-of-bearing RL X with 75 mm bearing height, seat = top − height; vertical grades), D-45 (fitments, deck bars), D-46 (fitment covers, aggregate, tie legs) proposed and accepted. No proposed decisions remain; tools run without allow_proposed.
- **Added:** schema fields `bearings.items[].top_rl`, `bearing_height` (model uses them); `pdf2bim/design/girder_shear.py` (dgGeo port, section data); shear / torsion in `checks_along` and the girder checks report; test `test_girder_shear.py` (5). Proposal / acceptance tools now validate the JSON schema too (found: Calculated values need a derivation, Assumed a replace_with).
- **Results:** F-6 resolved (top of bearing 100–127 mm below the soffit = attachment plate + epoxy block). Shear / torsion u up to 2.8, governed by grillage girder torsion (finding P4-6).

## 2026-10-25 — Full suite on 6a77042

- 52 scripts: 577 / 577 assertions PASS (34 asserting); 18 print-only scripts ran without JS errors.

## 2026-10-25 — P5.5 first pass: BR13A re-extraction from the text layer (branch `p4-verification`)

- **Added:** `projects/BR13A/extraction/` (values sheet builder, sheet, import plan); D-43 proposals (earthquake kp / Z Direct, site class Be); revisions 12–14.
- **Findings:** P5-1 … P5-5 (grades missing, headstock depth, pile toe B, bearing RL meaning, site class). With D-43 (provisional) pile resultants −16 … −19 %.
- **Changed:** `tests/model/test_earthquake.py` uses the effective earthquake inputs (proposals included) instead of a hard-coded site class.

## 2026-10-25 — P5.1–P5.4: run records, Query Register, takeoff import, decisions (branch `p4-verification`)

- **Added:** `pdf2bim/runrecord.py`, `register.py`, `takeoff.py`; `schema/accept_decision.py`; tools `stale.py`, `query_register.py`, `import_takeoff.py`, `decision_review.py`; run records in the tool outputs; `projects/BR13A/QUERY_REGISTER.*`, `DECISION_REVIEW.*`. Tests runrecord 12, register 8, takeoff 10, accept 11. ADR-037 / 038. Docs `P5_PLAN.md`, `P5_METHOD.md`.
- **Changed:** the description reader treats rejected records as missing; the proposer validates the decision schema.

## 2026-10-25 — P4.4 agent part: MIDAS result reader and comparison (branch `p4-verification`)

- **Added:** `pdf2bim/model/midas_compare.py`, `tools/midas_compare.py`, BR13A platform tables `projects/BR13A/model/midas/`; test `test_midas_compare.py` (10). ADR-036.
- **Waiting:** the owner's MIDAS run and first export to confirm the table headers and sign conventions.

## 2026-10-25 — Full suite on ba6fd8d; D-42 decision-log fix

- 525 / 526 assertions PASS; the failure was D-42's `affects: design` (not an allowed value). Fixed to `design.supert`; `schema/propose_record.py` now validates the decision entry against the decision schema. Schema test re-run 17 / 17.

## 2026-10-25 — P4.5 stage 7: SLS free strains (branch `p4-verification`)

- **Added:** deck differential shrinkage from the detailed losses method (`prestress.differential_shrinkage`, port of the dashboard's `dsh` output and dgDshEps), gradient primary strains with the governing SLS row's factors (`girder_sls.prof_at`), both applied in `checks_along`; tests prestress 13, girder SLS 11, girder checks 8.
- **Result (BR13A, indicative):** G4 midspan soffit +1.03 MPa at Ms* (was +1.31). Shear at stations still waits for fitments and the torsion-box mapping.

## 2026-10-25 — P4.5 stage 6: staged SLS, cracking moment, minimum strength (branch `p4-verification`)

- **Added:** `pdf2bim/design/girder_sls.py` (port of dgLC SLS / bending), `girder_design.checks_along`, `prestress.stage_moments_at`, `tools/girder_checks.py`; tests `test_girder_sls.py` (10), `test_girder_checks.py` (7); standards entries Table 8.6.2.1 and the uncracked tension limit (95 entries). SLS solve vectorised.
- **Result (BR13A, indicative):** uncracked at SLS everywhere, Ms*/Mal ≤ 0.62, Muo ≥ 1.2 Mcr, M*/φMu ≤ 0.81. Not applied: gradient primary stresses, differential shrinkage; shear / torsion still needs fitments.

## 2026-10-25 — P4.5 stage 5: prestress losses, inputs, girder ULS flexure (branch `p4-verification`)

- **Added:** `pdf2bim/design/prestress.py` (Hog port), `prestress_inputs.py`, `girder_design.flexure_along`, `tools/girder_flexure.py`, `tools/dump_dashboard_hog.js`; field `design.prestress_losses`; BR13A D-42 (revision 11, Assumed); 10 standards entries (93).
- **Tests:** prestress 12 (port = dashboard 1e-12), inputs 12, girder flexure 8.
- **Findings:** P4-3 (deck-cast age reading), P4-4 / H-10 (ueC half-trough rule).

## 2026-10-25 — P4.5 stage 4a: reference benchmark and design stations (branch `p4-verification`)

- **Added:** `pdf2bim/design/stations.py`; `tests/design/test_benchmark.py` (reference spreadsheet via the dashboard's dgBench), `tests/design/test_stations.py`; standards entries flexural tensile strength and minimum strength factor (83 entries).
- **Result:** bending and SLS agree with the reference spreadsheet (≤ 0.13 %); dn / dv-based shear differ by method (E-1 explained); BR13A design blocked by fpb, effective prestress, fitments, deck bars.

## 2026-10-25 — P4.5 stage 3: shear and torsion (branch `p4-verification`)

- **Added:** `pdf2bim/design/shear.py`; standards entry `AS5100.5:shear:general_method` (81 entries).
- **Tests:** shear 11 (hand chain; port = dashboard engine on 180 cases; 5 / 5 mutations caught).
- **Finding H-9 (minor):** the dashboard gives NaN shear / torsion utilisations for a section without a torsion cell when T = 0.

## 2026-10-25 — P4.5 stage 2: SLS strain plane and N–M interaction (branch `p4-verification`)

- **Added:** `pdf2bim/design/sls.py`, `nm.py`; standards entries `AS5100.5:strain:balanced_steel`, `:capacity_factor:phi_compression` (80 entries).
- **Tests:** SLS + N–M 13 (closed forms; port = dashboard engine; 6 / 6 mutations caught).
- **Change vs the dashboard:** a cracked SLS solve starts from the uncracked plane (the zero start can be singular).

## 2026-10-25 — P4.5 stage 1: flexural strength in Python (branch `p4-verification`)

- **Added:** `pdf2bim/design/flexure.py`; standards entries `AS5100.5:stress_block:alpha2`, `:capacity_factor:phi_bending`, `:strand:stress_strain_mattock` (78 entries).
- **Tests:** flexure 13 (closed forms; port = dashboard engine 1e-9; 5 / 5 mutations caught).
- **E-1:** investigated; the worked-example targets have no source and inconsistent section properties — owner item.

## 2026-10-25 — P4.3 signed earthquake and pile resultants (branch `p4-verification`)

- **Added:** `earthquake.covariance()` / `concurrent()`; earthquake primitives with their RSA; `combinations.eq_resultant()`, `pile_eq_resultants()`; pile resultant table in `BR13A.combined_actions.md`.
- **Tests:** earthquake 16, concurrent 17 (4 / 4 new mutations caught).
- **Result:** BR13A pile resultant upper bound 0.85–0.87 of the earlier √ of separate envelopes; pile concurrent actions no longer flagged.

## 2026-10-25 — P4.2 concurrent combinations (branch `p4-verification`)

- **Added:** `combinations.concurrent_row()`, `concurrent_schedule()`; concurrent tables in `tools/combined_actions.py` / `BR13A.combined_actions.md`.
- **Tests:** concurrent 13 (4 / 4 new mutations caught).
- **Findings:** A-G4 uplift minimum comes with large concurrent horizontal forces (tr −1124, lon +1145 kN); pile moment extremes are earthquake-governed (P4.3 needed).

## 2026-10-25 — P4.1 concurrent traffic actions (branch `p4-verification`)

- **Added:** `traffic.governing_state()` / `traffic.concurrent()`; `tools/concurrent_traffic.py` → `projects/BR13A/model/BR13A.traffic_concurrent.md`; `docs/P4_PLAN.md`, `docs/P4_VERIFICATION_METHOD.md`.
- **Tests:** concurrent 8 (5 / 5 mutations caught).
- **Result:** BR13A concurrent girder shear at max sagging 33–49 % of the shear envelope; concurrent pile resultant 0.45–0.98 of the √ envelope bound.

## 2026-10-25 — P3c close-out: girders, sills, combined-action schedule (branch `p3-model`)

- **Added:** girder and sill responses in `pdf2bim/model/responses.py`; `combinations.schedule()`; `tools/combined_actions.py` → `projects/BR13A/model/BR13A.combined_actions.md/.json`; dashboard fixture with its girder / headstock combined actions.
- **Tests:** combinations 35 (5 / 5 new mutations caught).
- **Findings:** fixed-abutment sill moment is restraint-dominated in both models (P3c about half the dashboard's) — part of M-3.

## 2026-10-25 — P3c combinations: AS 5100.2 (branch `p3-model`)

- **Added:** `pdf2bim/model/combinations.py` (generator, evaluation, platform primitives, combined actions) and `responses.py` (shared response set; earthquake and traffic use it); combination constants in the standards inventory (75 entries); `tools/dump_dashboard_combinations.js`, `tools/compare_frozen_combinations.py`; `projects/BR13A/model/BR13A.combinations_vs_frozen.md`.
- **Tests:** combinations 27 (mutation 7 / 7); standards 30.
- **Findings:** M-4 (A-G4 bearing uplift in the combined minimum on the P3b model); H-8 (dashboard combines a pedestrian action that has no load case).

## 2026-10-25 — P3c stages 2–5: imposed strains, horizontal loads, wind, earthquake (branch `p3-model`)

- **Added:** `pdf2bim/model/thermal.py`, `horizontal.py`, `wind.py`, `earthquake.py`; solver `imposed=` (free deformations), `Model.modes(matrices=True)`; dashboard dump tools for each, plus comparisons (`projects/BR13A/model/BR13A.{thermal,horizontal,wind,earthquake}_vs_frozen.md`).
- **Tests:** thermal 20, horizontal 22, wind 14, earthquake 14 (mutation checks all caught).
- **Findings:** M-3 (fixed-bearing restraint forces sensitive to the bearing idealisation); H-6 (dashboard wind levers 0.2 m low); H-7 (dashboard vertical-wind split ±0.9 %).
- **Process:** a local git pre-commit hook now refuses bridge-specific text in `pdf2bim/` (the generality guard had caught it three times).

## 2026-10-24 — P3c stage 1: traffic M1600 / S1600 (branch `p3-model`)

- **Added:**
  - `pdf2bim/model/traffic.py` (influence surfaces, lanes, vehicle, patterned UDL, lane factors, sweep);
  - `Model.stiffness()`;
  - traffic standards entries (`AS5100.2:traffic:*`, unverified) + test;
  - `tools/dump_dashboard_traffic.js`, `tools/compare_frozen_traffic.py`.
- **Tests:** traffic 20 (mutation 4 / 4); standards 29.
- **Findings:**
  - H-4: the dashboard's default lane layout is never swept: G4 M ×1.33, outer bearings up to ×3.15;
  - H-5: one-node bearing "lines" in the dashboard's load distribution: inner-bearing traffic reactions up to +44 %, girder M −1 … −6 %.

## 2026-10-24 — P3b stages 3–5: SDL, MIDAS .mct, modes (branch `p3-model`)

- **Added:**
  - `pdf2bim/model/loads.py` (SDL case);
  - `pdf2bim/model/mct.py` + `tools/export_mct.py` (MIDAS writer; BR13A `.mct` + import checklist);
  - `Model.modes()` (consistent mass, lumped SDL);
  - `Model.solve(loads=...)` (per-solve load case);
  - dashboard dump tools for SDL and modes; `tools/check_mct_dashboard.js`;
  - comparisons `BR13A.sdl_vs_frozen.md` and `BR13A.modes_vs_frozen.md`.
- **Tests:** loads 25, mct 16, modes 10 (mutation checks 4 / 4, 3 / 3, 3 / 3).
- **Findings:**
  - H-3: the dashboard's modal / earthquake mass includes the deck strips (+9.8 %);
  - M-1: SDL bearing split at A differs between the models (distribution alone within 8 %);
  - M-2: P3b horizontal modes 5–8 % shorter than frozen.
- **Roadmap:** the remaining load cases and the combinations move to P3c (ADR-024).

## 2026-10-24 — P3b stage 2: integrated model (branch `p3-model`)

- **Added:**
  - `pdf2bim/model/substructure.py` (sill beams, piles, rock / fill springs, bearing links, pile-head hand check);
  - `pdf2bim/model/bearings.py` (elastomer Ks / Kv via the standards accessor);
  - `tools/compare_frozen_integrated.py`.
- **Solver:** refuses numerically singular systems; `link_force()`. Builder: `bearings="none"` option.
- **Format:** `bearings.items[].seat_rl`, `layer_thickness`; `supports[].headstock_setout`.
- **BR13A:** D-39, D-40, D-41 proposed.
- **Findings:** F-5 (bearing positions disagree between the abutment drawings and the GA, up to 530 mm); F-6 (seat-to-soffit gap 100–127 mm vs the Assumed 150 mm bearing height).
- **Tests:** 35 substructure (4 / 4 mutations caught).
- **Result:** vs the frozen integrated model: weight −0.6 %, bearing Rz ≤ 5.6 %, pile toe ≤ 2.4 %, midspan ≤ 0.3 mm. See `docs/P3_MODEL_METHOD.md` §5.

## 2026-10-24 — P3a model builder + solver (branch `p3-model`)

- **Added:**
  - `pdf2bim/model/solver.py` (3D Timoshenko frame, MIDAS-type links, springs); equals the dashboard solver on the integrated BR13A model to 7e-10;
  - `pdf2bim/model/builder.py` (superstructure grillage, model 2 on straight chords);
  - `tools/compare_frozen_superstructure.py`.
- **Tests:** 11 solver + 17 builder.
- **Format:** `superstructure.cross_girders`; zones kinds `solid_end_A/B`.
- **BR13A:** D-37 (cross girder 800 × 1065) and D-38 (2.0 m solid end zones) proposed. P2 now produces the solid end sections.
- **Result:** the BR13A superstructure vs the frozen model is −1.2 % weight, ≤ 2 % midspan deflection and ±11 % bearing reactions (explained). See `docs/P3_MODEL_METHOD.md`.

## 2026-10-24 — P2 sections and products (branch `p2-sections`)

- **Added:**
  - `pdf2bim/sections/`: polygon properties; Super-T outline port with asymmetric flanges; FD torsion; girder and composite sections along each girder;
  - `library/products/supert.json` (code-extracted, unverified);
  - `tools/build_sections.py`;
  - 24 tests.
- **Format:** `supert_types[].shape` and `haunch`. BR13A D-35 (shape incl. ttf 90) and D-36 (haunch Assumed 0) proposed.
- **Fixed:** the B2 importer skipped the detail shape rows (SDET); fixed for future imports.
- **Results:**
  - 30 published Super-T rows within 0.47 %;
  - BR13A one definition equals the dashboard exactly;
  - G2 / G3 composites equal the frozen model within 0.1 %;
  - the edge-girder flare now changes the sections.
- See `docs/P2_SECTIONS_METHOD.md` and ADR-021.

## 2026-10-24 — P1 geometry engine (branch `p1-geometry`)

- **Added:**
  - `pdf2bim/geometry/`: alignment (clothoid, single-seed integration, vertical parabola), supports, bearing centres, straight chords, deck edges, flange edges;
  - `tools/build_geometry.py`;
  - 36 tests (4 closed-form cases, method known cases, BR13A checks, cross-check with the dashboard).
- **Format:** optional `support_lines.bearing` column. BR13A D-34 proposed (support bearing 44.029166°, structured from the description's own Direct note).
- **Added:** `schema/propose_override.py`, which adds a proposed override as a new revision and keeps history.
- **Findings:**
  - skew is chord-referenced;
  - the dashboard bearing nodes are off the support line by up to 26 mm (F-4);
  - the baseline's "chord length" is a mesh path length.
- See `docs/P1_GEOMETRY_METHOD.md` and ADR-020.

## 2026-10-24 — P0.3 standards-data framework (branch `p0.3-standards`)

- **Added:**
  - `standards/`: extractor, 63 inventoried entries (all `code-extracted-unverified`, each with its code location), accessor with status propagation, generated review register.
  - 28 tests, including an independent Node evaluation of the code literals.
- **Fixed during work:** the extractor's id pattern missed ids with lowercase letters (8 rows, e.g. DLc). It was caught by the independent count.
- See `docs/STANDARDS_DATA_SPEC.md` §5 and ADR-019.

## 2026-10-24 — P0.2 bridge description format 0.2 (branch `p0.2-format`)

- **Added:**
  - format 0.2: immutable `original`, append-only `overrides`, `current`, `significance`, `revision`, content `hash`;
  - canonical JSON (RFC 8785 based) and content hash;
  - rule checker (R1–R7);
  - migration tool.
- BR13A migrated to `BR13A.bridge.0.2.json`. All 928 values are unchanged; 4 originals are rebuilt from decision D-6. The 0.1 file is untouched.
- Worked example (fictional bridge): original 200 mm → proposed 220 mm → approved.
- 47 new test assertions. The existing tests are unchanged (schema 17/17, baseline 8/8).
- See `docs/FORMAT_0_2_SPEC.md` §6 and ADR-017.

## 2026-10-23 — P0.1 baseline, audit, status dashboard (branch `p0.1-baseline`)

- BR13A baseline snapshot (953 indicative values, 15 consistency checks), comparator and live / perturbation tests.
- Audit report (`docs/P0.1_AUDIT_REPORT.md`). Test-harness fix (`dgxl_t`, `dgdoc_t`).
- Status dashboard `status/index.html`, generated from repository data.
- Progress-saving policy (ADR-016), `NEXT_SESSION.md`.

## 2026-10-23 — P0 architecture (branch `docs/p0-architecture`)

- Architecture, development principles, verification strategy, decisions (ADR-001…011), current status, roadmap P0–P7.

## 2026-10-23 — B2 / v45 (branch `step-b2-br13a`)

- BR13A in the bridge description format (928 tagged values, decision log).
- Dashboard v45: one Super-T definition, flange widths per girder.

## 2026-10-23 — A / B1 (`main`)

- Dashboard sources under version control; reproducible build.
- Bridge description format 0.1 and decision log schema.
