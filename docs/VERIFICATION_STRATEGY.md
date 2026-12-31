# Verification strategy

**Purpose:** say how we know each layer gives the right answer, and what must pass before a result is used for design. Agreed 2026-10-23.

## 1. Levels of verification

| Level | What | Runs | Pass rule |
|---|---|---|---|
| **V1 Unit** | One function: geometry formula, section property, a load formula, a clause value | Every commit | Assert against a hand value with a stated tolerance |
| **V2 Model checks** | Automatic checks on every built model (list in §2) | Every model build and every run | All pass, or the run is marked **not for design** |
| **V3 Regression** | BR13A snapshot of key outputs with run record (`baseline/BR13A/`, P0.1); compare new runs to it | Every commit that touches C–F | T1 exact, or the difference is explained and the snapshot is updated by a reviewed commit |
| **V4 Benchmarks** | Independent solutions: textbook / worked examples, closed-form beams, MIDAS models built independently, Hambly-type grillage cases | Per module, before switching to it | Within stated tolerance |
| **V5 Cross-implementation** | Python core against the JavaScript dashboard on the same input during migration | Per migrated module | Within tolerance; differences explained |
| **V4b Independent engine** | The same model solved by an independent, widely used FE engine (PyNite, ADR-087): `tests/verification/test_pynite_crosscheck.py` | Per solver / builder change | Displacements and reactions within 0.01 % of the largest (Euler-Bernoulli copy; shear deformation covered by V4 closed forms) |
| **V4c Second independent engine** | The same model solved by OpenSees (ADR-087): `tests/verification/test_opensees_crosscheck.py`. No axis remapping, joint offsets in the transformation, link shear distance native, and a shear-flexible element | Per solver / builder change | Euler model: displacements and reactions within 1e-7 of the largest. As built, shear included: within 1e-4. Covers Asy / Asz, which V4b cannot (PyNite is Euler-Bernoulli) |
| **V6 Engineer review** | Engineer reviews results, decisions and approximations | At each stage gate | Recorded as a decision |

## 2. Model checks (V2), run on every built model

- **Geometry:**
  - girder chords meet their bearings;
  - span = bearing-to-bearing distance;
  - deck edge and flange edges agree (G1 / G4 outer edge on the deck edge);
  - skew angles match the support lines.
- **Connectivity:** no free nodes; no duplicate nodes or members; every member has a role, a section and a material.
- **Boundary:** the stiffness matrix is not singular. Reactions add up to the applied load in each direction (equilibrium to 0.1 % of total load).
- **Diagnostics:** the first modes are not mechanisms; no very large stiffness ratios without a reason; rigid links are flagged.
- **Units:** the input field catalogue units are respected; no mixed mm / m.

## 3. Geometry validation cases (P1)

All four cases are required before the geometry engine is used:
1. straight alignment, square supports;
2. straight alignment, skewed supports;
3. curved alignment, straight girder chords, square supports;
4. curved alignment, straight chords, skewed supports (BR13A is close to this).

Each case has hand-checked coordinates. Transverse members are not assumed perpendicular to girders.

## 4. Tolerances — provisional test thresholds (approved 2026-10-23 for review, ADR-012)

**Status:** these are **initial engineering-software test thresholds**. They are not universal acceptance criteria for every bridge model. Each row must keep its justification. A row becomes a **release gate** only after the engineer has reviewed its justification and applicability.

**Overriding rules:**
1. **A passing tolerance never overrides** a failed physical check, an incorrect boundary condition, a modelling error or an unresolved discrepancy. Those are failures whatever the number.
2. When the engineering quantity or benchmark needs it, stricter or different criteria are set, and recorded here.
3. A tolerance compares an implementation with a **benchmark**. It says nothing about the uncertainty of the **inputs** (survey, drawing, Assumed values). Input uncertainty is recorded on the value itself (tag, significance), not in this table.

| # | Test quantity | Benchmark | Metric | Tolerance | Justification | Action if exceeded |
|---|---|---|---|---|---|---|
| T1 | Same-software regression (all snapshot quantities) | `baseline/BR13A/snapshot.json` from the same engine | \|a−b\| ≤ max(1e-12, 1e-9·max(\|a\|,\|b\|)) | exact (1e-9 relative) | Same code + same inputs must give the same numbers; only floating-point summation order may differ | Stop. Explain the difference (an intended change or a bug). Replace the reference only by a reviewed commit with the reason |
| T2 | Generated coordinates: nodes, bearing points, chord ends, deck and flange edges | Analytical geometry from the same inputs (hand / closed-form for the 4 P1 cases; dashboard values for BR13A) | Max point-to-point distance in plan and level | 1 mm | **Generation accuracy only.** Geometry formulas are exact; 1 mm allows numerical roundoff and series truncation (spirals) while staying far below construction tolerance. It does **not** cover survey or drawing uncertainty, which is often 5–20 mm and belongs to the input value | Find the formula / step at fault. For P1 the geometry module fails. Never widen the tolerance to absorb a drawing conflict; record the conflict as a query instead |
| T3 | Lengths and angles derived from coordinates (span, chord length, skew) | Same as T2 | Absolute difference | 1 mm; 0.001° | Follows from T2 (an angle over about 30 m: 1 mm ≈ 0.002°) | As T2 |
| T4 | Equilibrium of every load case, each direction | Applied loads of the same case | **Force:** \|ΣR + ΣF\| ≤ 0.1 % of Σ\|F\| (reference load = sum of absolute applied forces in that direction). **Moment** about the support-line midpoint: residual ≤ 0.1 % of Σ\|F\|·L_ref, with L_ref = span. Numerical floor 1e-6 kN | 0.1 % | A linear solve satisfies equilibrium to roundoff (about 1e-10 relative, as measured on BR13A SDL: 4.8e-10). 0.1 % flags lost loads, wrong load directions or unconnected members while ignoring precision noise | **Physical failure.** Do not use the results. Look for missing reactions (springs, links), loads off the model, or a mechanism. Not overridable by any other pass |
| T5 | Section properties A, I, centroid, shear areas | Independent calculation (hand / independent software) of the same geometry | Relative difference | 0.5 % | Polygon integration is exact; 0.5 % allows fillet / chamfer discretisation. Differences above this point to a geometry or definition error | Compare the outlines and the definition (product type, overrides). Do not proceed to P3 with that section |
| T6 | St Venant torsion J (open / closed cell) | Finite-difference or FE torsion solution, refined mesh (`claude/torsion_fd.py`) | Relative difference | 2 % | Torsion of thin-walled and composite sections is mesh-sensitive; 2 % is the convergence band seen in the FD study | Refine the mesh; check the cell idealisation |
| T7 | Modal periods | Independent MIDAS eigen model of the same structure: **same boundary conditions** (springs, bearings), **same mass source** (self weight + SDL, mass type stated: lumped or consistent), same stiffness assumptions | Modes paired by MAC ≥ 0.9 and the same dominant direction; compare only paired modes with effective mass ≥ 5 % in some direction; relative difference of T | 3 % | Modal periods depend on mass and stiffness representation (lumped vs consistent, rigid link mass, discretisation). 3 % separates those from real errors. **Unpaired or physically different modes are not compared;** mode order alone is not pairing | Check the mass source, boundary conditions and rigid-link mass. A mode in one model with no partner in the other is a finding to explain, not a tolerance pass |
| T8 | Member actions and reactions vs closed form (simply supported beam, single girder, uniform load / point load) | Closed-form solution | Relative difference at control points (midspan M, support V / R) | 2 % | Grillage of one girder should reproduce beam theory closely; 2 % allows shear deformation and discretisation | Find the stiffness / connectivity / load-position error |
| T9 | Grillage distribution vs refined model (multi-girder, skew) | Independent MIDAS grillage or plate model; Hambly-type benchmark cases | Relative difference of governing actions | 5 % | Grillage idealisation (transverse stiffness, torsion) legitimately differs from refined models; 5 % is a typical engineering band. **To be confirmed by the engineer per case** | Investigate the idealisation. A larger difference may be acceptable only by recorded engineer decision |
| T10 | Integrated model (substructure, springs) vs independent MIDAS model | Independent MIDAS model built from the same bridge description | Bearing, pile and headstock actions per case | 2 % (actions), 3 % (periods, see T7) | Same idealisation in both models, so differences should be small | As T8; boundary conditions first |
| T11 | Design capacities and stresses | Published / worked examples (each example referenced) | Relative difference of Mu, Vu, Tu, stresses, **and of the intermediate quantities** (dn, ku, strain) | 1 % | Strain-compatibility calculations are exact apart from fibre discretisation. Intermediate quantities must agree too: matching Mu with a different neutral axis (E-1) is a **failure** | Fix the engine before any design use |
| T12 | Pile head stiffness vs closed form (Hetenyi) | Beam on elastic foundation | Relative difference | 5 % (provisional) | The discretised spring model approximates a continuous foundation; measured 1.5 % on BR13A | Refine the spring spacing; check the soil input |
| T13 | Uniform temperature free elongation (girder with one free bearing) | αΔTL | Ratio | ±1 % | Measured −0.05 % … +0.49 % on BR13A; restraint from bearings and piles is small but not zero | Check the bearing restraint and link stiffness |

**Recording rule:** every test result records the row number (T1–T13), the benchmark used and the measured value. It does not record only pass / fail.

## 5. Current state of the tests (executed 2026-10-23)

- **Branch and code:** branch `p0.1-baseline`. The dashboard code is identical to step-b2-br13a `42dcec7`. Build sha256 `710b259d2c71…` (= v45).
- **The full record is in** `baseline/BR13A/test_run.md`: every script, its command, exit code, time and last output lines.
- **Assertion tests:**
  - schema: PASS (see `test_run.md`);
  - baseline comparator: 8 PASS / 0 FAIL;
  - baseline live (`BASELINE_LIVE=1`): the current build reproduces the reference exactly (0 differences in 953 quantities), and a perturbed input (girder E +3.4 %) is detected (755 differences).
- **Baseline consistency checks** (`baseline/BR13A/snapshot.json`): 14 PASS, 1 FAIL (H-2, SVG drawn with NaN / Infinity).
- **Print-only scripts:** they complete or fail with errors. **They do not assert;** completing is not a pass. Values worth noting:
  - engine `dsg_test`: Mu 68971 vs 68979, but dn 221.0 vs 240.9 and kuo 0.0935 vs 0.1019 (E-1);
  - `sub_t`: 2740.35 vs 2700.14 kN/m.
- **Format 0.2** (2026-10-24, branch `p0.2-format`): `tests/schema/test_format_0_2.py` 47 / 47 PASS (canonicalisation vectors, hash, worked example, rule-specific rejections, revision immutability, BR13A round trip). These test **record-keeping integrity**, not engineering values.
- **P5.1–P5.4** (2026-10-25): software checks only — `test_runrecord.py` 12, `test_register.py` 8, `test_takeoff.py` 10, `test_accept.py` 11, all on copies of the example project. No engineering verification content.
- **P4.4 agent part** (2026-10-25): `test_midas_compare.py` 10 (round trip, perturbations caught, MAC pairing). **T7 / T10 not met yet**: no MIDAS results; the table format is unconfirmed.
- **P4.5 stage 7 SLS free strains** (2026-10-25): differential shrinkage port = dashboard browser run (1e-12); profile lookup = dgProfAt; record reproduced with its free strains.
- **P4.5 stage 6 staged SLS / minimum strength** (2026-10-25): `test_girder_sls.py` 10 (closed forms; port = dashboard dgLC on 4 load cases, moments ≤ 0.02 kN·m, stresses ≤ 2e-8 MPa), `test_girder_checks.py` 7 (BR13A record). T11 for SLS: the reference-spreadsheet agreement of stage 4a covers the same quantities (decompression, Ms,allow, 1.2 Mcr).
- **P4.5 stage 5 losses / inputs / ULS flexure** (2026-10-25): `test_prestress.py` 12 (port = dashboard Hog 1e-12; closed forms), `test_prestress_inputs.py` 12 (V5 sources; dashboard run reproduced with its inputs), `test_girder_flexure.py` 8. **No independent losses benchmark** (only the dashboard): engineer review of the losses method needed.
- **P4.5 stage 4a benchmark + stations** (2026-10-25): `test_benchmark.py` 4 — **T11 partly met** against the reference spreadsheet recorded in the dashboard (SLS, decompression, Ms,allow, φMu, 1.2 Mcr, minimum steel); dn and the shear chain differ by method (reported). `test_stations.py` 10 (station strips = P2 properties).
- **P4.5 stage 3 shear / torsion** (2026-10-25): `tests/design/test_shear.py` 11 (hand chain 1e-12; port = dashboard engine 1e-9 on 180 cases). T11 still needs a referenced example.
- **P4.5 stage 2 SLS + N–M** (2026-10-25): `tests/design/test_sls_nm.py` 13 (closed forms; port = dashboard engine 1e-9). T11 still needs a referenced example.
- **P4.5 stage 1 flexure** (2026-10-25): `tests/design/test_flexure.py` 13 (closed forms 1e-9; port = dashboard engine 1e-9). **T11 not met:** the only worked example has no source (E-1).
- **P4.3 signed earthquake / pile resultants** (2026-10-25): `test_earthquake.py` 16 (covariance closed form, |c_j| ≤ R_j), `test_concurrent.py` 17 (ellipse resultant vs brute force 1e-4). The method choice (ADR-031) is for the engineer to confirm.
- **P4.1 / P4.2 concurrent traffic actions and combinations** (2026-10-25, branch `p4-verification`): `tests/model/test_concurrent.py` 13 / 13 (P4.2: concurrent value = envelope to 1e-15, admissible, earthquake rows flagged); P4.1 part (state reproduces the envelope to 1e-15; concurrent values inside every envelope; closed form; T4). Characteristic only; standards values unverified.
- **P3c combinations + schedule** (2026-10-25, branch `p3-model`): `tests/model/test_combinations.py` 35 / 35 (girder / sill rows vs solver end forces; schedule closed form).
  - Generator rows identical to the dashboard's for 9 register / option sets (V5, SHA-256); evaluation of the dashboard's primitives exact.
  - Closed forms for small registers, SLS subsets, earthquake states, envelope bounds; response set vs the solver to 1e-6.
  - **All load factors and combination constants are unverified** (code-extracted). Software agreement is not compliance; no combined action is design-approved.
- **P3c imposed strains / horizontal / wind / earthquake** (2026-10-25, branch `p3-model`): 70 tests.
  - Closed forms (imposed strain and curvature, gradient integration, earth pressure, wind statics, SDOF RSA).
  - Isolation runs on the dashboard's model: thermal to 3e-7 kN, earthquake to 3e-6 relative, load totals equal.
  - Standards values (Ch, M1600 weight) unverified. **No independent MIDAS check yet** (T10, P4).
- **P3c traffic** (2026-10-24, branch `p3-model`): `tests/model/test_traffic.py` 20 / 20.
  - Independent brute force of the vehicle placement is equal to 1e-6; UDL and patterning by closed form / exact grid sum; lane factors.
  - Engine vs the dashboard with the dashboard's own distribution rule: 0.01 % (V5).
  - Standards values unverified. **No independent MIDAS moving-load check yet.**
- **Re-run with the development-length cap** (2026-11-18, ADR-073): full chains SB42 (2 spans), SB41 EB (4), SB41 WB (girder checks, 2). Benchmark rows unchanged (mid-span stations are past Lp or within rounding). Capped stations per run: 35–66; the cap lowers φMu by under 1 % except near the ends. SB42 42-S1-01 at 21.3 m: M*/φMu 1.003 with the cap (mid-span 1.113 is the existing φMu gap, owner query 3).
- **SB41 WB indicative run** (2026-11-18, `projects/B12459/model/COMPARISON_REPORT.md`): NOT a verification — girders continuous over the pier, platform simply supported. 41B-S1-09: sagging M* −2.2 %, V* +7.4 %, φMu −14.7 % (the recurring gap), SLS soffit tension 9.7 vs 3.06 MPa, transfer compression +20 %; abutment piles −6 … −28 %, pier piles +53 … +56 % (two spans added).
- **SB41 EB benchmark** (2026-11-17, `projects/B12460/model/COMPARISON_REPORT.md`): girder 41A-S3-04 vs report tables 4-31 / 4-32: ULS M* +14.2 %, V* +1.8 %, φMu −13.6 % (same sign and size as SB42 −14 %: owner query on table 4-29 / 4-31 Mu vs φMu), transfer compression +12 %; abutment piles −29 … −33 % (0201 values cover more piles), pier piles +48 … +80 % (two spans' envelopes added: an upper bound). Engineering verification, not a pass: inputs D-1 proposed, standards unverified.
- **Prestress checks** (2026-11-17, `p4-verification`, ADR-072): `tests/design/test_prestress_checks.py` 13 / 13 (hand cases: 0.5 / 0.6 f'cp, 0.25 / 0.5 √f'cp, debonding fraction steps, horizontal / vertical adjacency, Lp formula and 2 Lp, flagged stations; B12452 debond count from the drawing pattern); standards 30 / 30. **Engineering verification not done:** limits are transcribed-unverified; against the SB42 report the transfer stresses differ (report 19.3 / 3.15 MPa, platform about 21 / 1.0 MPa) and the report's basis is an open owner query.
- **Studio 3D frame** (2026-11-17, ADR-071): with rigid supports the frame equals the old grillage to 4.6e-11 over 33,516 values; Studio tests 47 / 47 + 12 / 12. Software checks only: soil stiffness, spectrum and combination factors are illustrative and unverified.
- **P3b SDL / .mct / modes** (2026-10-24, branch `p3-model`):
  - loads 25 / 25: exact clipping, survey-coordinate precision, conservation of force and first moments, independent area and length integrations, T4 equilibrium; vs the dashboard total +0.3 %, distribution alone ≤ 8 %;
  - mct 16 / 16: round trip and dashboard parser. **No MIDAS import yet.**
  - modes 10 / 10: closed form within 1e-6; dashboard AN.modal reproduced to 4.5e-8. **T7 not met yet** (needs an independent MIDAS eigen model).
- **P3b integrated model** (2026-10-24, branch `p3-model`): `tests/model/test_substructure.py` 35 / 35 (closed-form bearing stiffness; V2 invariants: equilibrium, toe reactions = weight, bearing forces = superstructure weight; pile-head stiffness vs Hetényi +1.1 %; mechanism refusal; 4 / 4 mutations caught). Vs the frozen integrated model (V5): bearing Rz ≤ 5.6 %, pile toe ≤ 2.4 %, midspan ≤ 0.3 mm. Bearing stiffness coefficients **unverified** (standards data). Modes (T7) not yet available.
- **P3a solver and model** (2026-10-24, branch `p3-model`):
  - solver: 11 / 11 (closed form exact; dashboard integrated model reproduced to 7e-10, V5);
  - builder: 17 / 17 (V2 model checks; T4 equilibrium; vs the frozen superstructure: weight −1.2 %, deflection ≤ 2 %, reactions ±11 %, explained).
  - **No independent MIDAS model yet** (T10, P4).
- **P2 sections** (2026-10-24, branch `p2-sections`): `tests/sections/test_sections.py` 24 / 24 PASS. **T5 met** (30 published rows within 0.47 %); **T6 met** (exact closed-cell tube within 0.8 %). BR13A G2 / G3 composite vs the frozen model within 0.1 % (V5).
- **Full suite** (2026-10-25, commit `0e99431`): 35 scripts, 368 / 368 assertions PASS, 18 print-only ran (`baseline/BR13A/test_run.md`).
- **Earlier full suite** (2026-10-24, commit `48ee031`): 31 scripts, 298 / 298 assertions PASS, 18 print-only ran (`baseline/BR13A/test_run.md`).
- **Earlier full suite** (2026-10-24, commit `a0e719d`): 27 scripts, 226 / 226 assertions PASS, 18 print-only ran (`baseline/BR13A/test_run.md`).
- **Earlier full suite** (2026-10-24, commit `5e91a8f`): 23 scripts, 136 / 136 assertions PASS, 18 print-only scripts ran without software errors (`baseline/BR13A/test_run.md`). Live baseline 11 / 11 (`live_run.txt`).
- **P1 geometry** (2026-10-24, branch `p1-geometry`): `tests/geometry/test_geometry.py` 36 / 36 PASS. **T2 / T3 met** on the 4 closed-form cases (§3). BR13A: misclosure ≤ 2.2 mm, base point 0.3 mm, skew 0.002°. Deck widths vs the dashboard ≤ 2 mm (V5). Bearing nodes vs the dashboard 1.4–33 mm (explained, F-4). Mutation check: all 4 injected faults were caught.
- **Standards framework** (2026-10-24, branch `p0.3-standards`): `tests/standards/test_standards.py` 28 / 28 PASS. These are framework tests and an inventory-vs-code check. **No standards value is verified.**
- **Missing:**
  - assertions in the browser and engine scripts;
  - an independent MIDAS model of the integrated structure (T10);
  - the P1 geometry cases (T2–T3);
  - automatic V2 model checks on every build.

## 5b. Independent engine cross-check (ADR-087, executed 2026-11-23)

- **Test:** `tests/verification/test_pynite_crosscheck.py` — 6/6 pass.
- **Engine:** PyNite 3.2.1 (MIT), installed with `pip install PyniteFEA`. It is a test-only dependency (`requirements-dev.txt`); the test SKIPs without it.
- **Converter:** `tests/verification/pynite_model.py`.
  - PyNite is Y-up, so coordinates are mapped (x, y, z) → (x, z, −y), with the Iy / Iz swap.
  - Rigid end offsets become stiff stubs, one per (node, offset).
  - Ground links become axial springs along each link axis.
  - PyNite's automatic member splitting at collinear nodes is switched off. With it on, offset centroid lines passing through other offset points were wrongly joined and the results differed by 60 %.
- **Cases:**
  - A cantilever, solved by both engines: equals the closed form PL³/3EI exactly, in both bending planes.
  - The BR13A superstructure grillage (514 beams, 275 nodes: girders, webs, slab strips, cross girders, offsets, skew bearings), under self weight plus eccentric point loads:
    - translations agree to 2.0e-7 m of 18.6 mm;
    - rotations agree to 2.2e-8 rad of 1.9e-3 rad;
    - bearing reactions agree to 0.004 kN of 970 kN;
    - total reaction 4,761.07 kN in both engines.
  - The residual difference comes from the stub approximation of rigid offsets.
- **2026-11-23: integrated model added (8/8).**
  - General link conversion: each translational spring is a PyNite axial spring between rigid arms at the spring's location (shear springs at mid-height, as the solver).
  - The BR13A integrated model (696 beams, 8 elastomeric bearing links, 148 soil-spring nodes, piles) agrees within 0.05 %:
    - displacements to 7e-6 m of 18 mm;
    - pile toe reactions to 0.15 of 1,334 kN.
  - The residual is a uniform ~3 µm deck slide on the soft elastomer shear springs: PyNite's conditioning with the stiff arms. Stiffer arms make it worse.
- **2026-11-23: rotational link springs and arm conditioning.**
  - Rotational link springs (integral connections) are now converted: a 1 m torsion-only member along each axis between rigid arms.
  - The rigid arms are sized from their length, so each stiffness is 1e6 × the stiffest link or spring. Fixed-size stiff arms ill-conditioned PyNite: a 7 % error on the radial integral model, with unbalanced horizontal reactions, and 0.05 % on BR13A.
  - Now:
    - BR13A integrated agrees within 0.01 %: 8e-7 m of 18 mm, toes 0.04 of 1,334 kN;
    - the radial integral model (integral links, backfill springs, piles) agrees within 0.05 % (test_radial_model 15/15).
- **2026-11-23: natural frequencies added (9/9).**
  - The first 6 frequencies of the BR13A grillage agree to 0.001 Hz (4.288, 8.198, 14.880, 16.546, 20.646, 23.011 Hz) once PyNite uses the same torsional rotary inertia as the solver, the polar (Iy + Iz) / A.
  - With PyNite's own J / A convention, modes 2–6 come out 1–10 % higher.
  - The solver's polar inertia is the physically right mass. PyNite's J (the torsion constant) underestimates the rotary inertia of open or wide sections.
- **Not covered yet:**
  - releases;
  - shear deformation (PyNite is Euler-Bernoulli).

## 6. Gates before design use

A result can be used for design only when:
- V2 passes for that run;
- the modules it uses passed V1, V3 and V4;
- every Assumed / Model input it depends on has an engineer decision.

Until then, every report carries **"preliminary — not for construction"**.

## 7. Standing engineering limitations of the benchmarked set (recorded 2026-12-26, ADR-110)

Kept here, apart from §5's software test results, because they are not test failures and no passing suite bears on
them. The designer was unavailable and the six open queries were closed **unanswered**, each on the reading the
platform already carried (`docs/QUERY_CLOSURE_2026-12-26.md`). Nothing was adopted; these are unresolved
differences carried forward.

| Bridge | Limitation | State |
|---|---|---|
| SB41 EB 41A-S3-04 | **Transfer compression u = 1.07 — FAILS** on DRG-0700's own f'cp 35 MPa. On the report's implied 40 it would pass at 0.936; which applies is unanswered. | **Standing finding, not a pending query** |
| SB42 42-S1-05 | **SLS soffit tension 7.13 MPa against the 3.16 MPa Cl 8.6.2.1 limit — exceedance of 3.97 MPa, unexplained.** Every modelling candidate measured and ruled out; whether table 4-30 is the right quantity is unanswered. | **The platform does not claim this girder satisfies SLS** |
| SB01, SB02 | Abutment pile SLS **25 to 29 % below report table 5-5**; ULS rows agree within 4.2 to 5.5 %. Which of the designer's two documents governs is unanswered. | Unresolved, cause unidentified |
| SB41 WB, SB41 EB, SB42 | Abutment pile ULS **−13.6 to −38.3 %**, of which only the column term (4.3 to 14.4 %) is certain; the fill on the buried sill is **not counted** and the sill length is absent from the set. | Bounded, not closed |
| All five | Pier pile **+37 to +50 %** on the conservative worst-pile reading of drawing 0201 table 1. | Unresolved scope difference |
| All five | Flexural capacity carries an estimated **+2 % overstatement** against the engineer's strand basis (our fpb 1,860 / Ep 195,000 is Direct from two sources; his 1,695 / 205 is undocumented and was **not** adopted). | Residual, stated on every capacity comparison |
| All five | Every **pile moment** (−44 to −53 % against table 1) is outside comparison while soil springs are D-1 placeholders (A13). | Flagged, assumption approved 2026-12-17 |
| All | **Gate 1:** 63 standards entries are code-extracted-unverified. | **No compliance claim is possible about any of these bridges, or about any decision the P8.2 constraint model binds** |

**§6's gate is therefore not met on any bridge in this set**, and *"preliminary — not for construction"* is to be
read literally on all of them. A passing suite is evidence about the software, not about the structures.


## 8. Standing rule — which reading a pile comparison row uses (added 2026-12-28, ADR-115)

**The rule.** The platform carries two readings of a pile's axial force, and they differ by the shaft's own
weight. A comparison row set against drawing 0201 table 1 uses the **pile HEAD** reading, because that is where
the drawing's value is stated (the owner, 2026-12-21, ADR-094). A tool that cannot tell the two apart **refuses
the row**; it does not print the whole-pile figure. The fallback is larger, reads better against the benchmark,
and is wrong.

**Where it is enforced**, so it is not left to discipline:

| | |
|---|---|
| `pdf2bim/model/responses.py` | records each pile element's two node levels, so the head is identifiable at all |
| `pdf2bim.model.combinations.schedule` | records **both** readings — `max` and `head_max` / `head_z` / `head_gmax` / `head_element` — and leaves the head reading **absent** where no level exists, never defaulted |
| `tools/pile_row_reading.py` | the single place the choice is made; raises `NoHeadReading` rather than falling back |
| `tests/model/test_pile_schedule_head.py` | 13/13 — both readings, row order, and the absence case |
| `tests/model/test_pile_row_reading.py` | 17/17 — the selection, the refusal, the group choice, plus a **repository-level guard** that no `projects/*/compare_report.py` reads `["N"]["max"]` for a pile row |

**Why the guard and not just the rule.** Until 28 December the schedule carried no head reading at all, so all
five comparison-report writers read the whole-pile maximum, and the 28 published rows were right only because a
person re-issued them by hand (ADR-103). A re-run would have regenerated the wrong figure under a note saying it
was the right one, and no test would have failed. The defect was at the **selection**, which nothing asserted —
the same shape as ADR-096. A rule written down would not have caught it; the guard would.

**Limitation, standing until a run clears it.** The fix is pinned at unit level on synthetic input. **No bridge
has been re-run against it.** The first run that regenerates any of the five comparison reports must have its
pile rows checked against `docs/A10_SHARED_ABUTMENT_GROUP.md` before they are read or quoted.

## 9. Verification of the agent roles themselves (added 2026-12-28)

Agent verification is kept apart from engineering verification, because a fluent wrong answer is an agent's
characteristic failure and a green suite says nothing about it. What exists:

- **P9.1, the Checker** — three known results reproduced from outside the producing tool, one seeded defect
  caught with a control beside it (ADR-112), and, since 28 December, a **sweep** over the platform's own recorded
  pile rows with nobody choosing which: 28 of 28 agree (ADR-115). **Two of the five seeded-defect fixtures are
  done.** The sweep reaches one quantity only; girder M\*, V\*, φMu, SLS stresses, bearing reactions and pile
  moments have never been swept.
- **P9.2, the Auditor** — its acceptance test re-derives ADR-092 and ADR-094 from the record without being told
  the answer (ADR-117), and is made failable by a control (a like-for-like row must raise nothing) and a negative
  (a scope mismatch on a sub-1 % row must still be flagged). Two tests pin that it states **no engineering number
  of its own**.
- **Not verified:** that either role catches what nobody points it at in a quantity it has no route for. That is
  the standing limit, and the sweep narrows it rather than removing it.

## 10. Standing rule — a cross-METHOD check gets no verdict until a person sets the band (added 2026-12-28, ADR-118)

**The rule.** Where a check compares two different **methods** rather than reproducing one quantity — AS 5100.5
Cl 8.1.8's approximate method against the platform's strain-compatibility φMu, for instance — the claim carries
**no agreement band**. The difference is computed and printed; **no AGREE or DISAGREE is stated**. What counts as
agreement between two methods is an engineering judgement; §4 already holds that a tolerance becomes a gate only
once a person has reviewed it (ADR-012), and ADR-005 that an AI may not accept its own assumption.

**Choosing a band so that a check passes is the same defect as changing a number to suit a report.**

**Where it is enforced:** `Claim.tolerance_pct` may be `None`, meaning no band is set, and
`pdf2bim.agents.checker.check()` then returns the difference with the verdict withheld and the reason stated. A
band set by a person works exactly as before — withholding is not a new default. Pinned by
`tests/agents/test_checker.py` (the withheld verdict, that the arithmetic is still reported, and that a band set
by a person restores the verdict).

**Open item for the engineer.** No band has been set for φMu by the approximate method against the platform's
figure. The one row where both are reachable differs by **+2.12 %** (SB01 G01-02: platform 14,486, approximate
method 14,793 kNm). The single hand check already in the record — SB42 42-S1-05, `b` 2.4 m — read **2.4 % the
other way**. Neither is a verdict, and the band is not the platform's to choose.

## P8.3 / P9.4 — what a design run does and does not establish (added 2026-12-31, ADR-125 / ADR-126)

**A design run is not a verification of anything.** It reports what the existing checks said about candidates the
engine generated. Read it with these four limits in front of you:

1. **Nothing is compliant.** Gate 1 stands: no shipped standards entry is approved or checked, so `compliant` is
   None on every candidate and every sweep, and every artefact carries *preliminary — not for construction*.
2. **The acceptance test is PROVISIONAL and is conservatism, not correctness.** It says the platform does not
   under-design relative to the engineers **on what it can check**. It does not say the platform would reproduce
   their design, and it is silent on every check that was not evaluated.
3. **A check that was not evaluated is never counted as passed.** It is reported as `not evaluated` and raised as
   a query. On the first real run, 11 of them — shear among them, because `aggregate_size` is absent.
4. **A tier-1 result is not a design at all.** Every tier-1 check improves as prestress is removed, so the
   cheapest tier-1-feasible candidate is the least-prestressed one the checks admit. Both the verdict and the
   artefact are refused at tier 1 (ADR-125 finding 1).

**An empty feasible set is evidence, and on SB01 it is the strongest evidence this project currently holds about
where its own checks need work** — see A26. It is not a statement that the bridge is unbuildable.
