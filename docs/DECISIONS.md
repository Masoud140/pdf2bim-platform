# Architecture and engineering decisions (ADR log)

- **Purpose:** this file records platform-level decisions. Bridge-specific engineering decisions are in each project's decision log (for example `projects/BR13A/BR13A.decisions.jsonl`).
- **Status values:** proposed / accepted / superseded.
- **Rule:** a new decision is added at the end. A decision is never edited away; it is superseded by a new one.

| ADR | Decision | Status | Date / by |
|---|---|---|---|
| 001 | Data tags and no invented values | accepted | project rule (owner) |
| 002 | Bridge description JSON is the canonical and exchange format | accepted | 2026-10-23, owner |
| 003 | Girders are straight chords between bearings | accepted | owner, v44 |
| 004 | One Super-T definition; flange widths from the grillage | accepted | 2026-10-23, owner |
| 005 | Acceptance policy for values | accepted | 2026-10-23, owner |
| 006 | Python engineering core, TypeScript front end, strangler migration | accepted (timing open) | 2026-10-23, master instruction |
| 007 | Bearings: fixed at one support, free longitudinally at the other | accepted | owner |
| 008 | Format 0.2: immutable original, append-only overrides, current value, significance, revision + hash | accepted in principle, with safeguards (spec `FORMAT_0_2_SPEC.md`; implementation P0.2) | 2026-10-23, owner |
| 009 | Standards as versioned data; framework separate from content approval | architecture accepted; **no content approved** (spec `STANDARDS_DATA_SPEC.md`; implementation P0.3) | 2026-10-23, owner |
| 010 | Planks after the shared platform is verified | accepted | 2026-10-23, owner |
| 011 | Wind, temperature and earthquake inputs stay as name/value tables | accepted | 2026-10-23, owner |
| 012 | Verification tolerances are provisional test thresholds, not release gates | accepted | 2026-10-23, owner |
| 013 | `main` is controlled by the owner; no merges by the agent | accepted | 2026-10-23, owner |
| 014 | The BR13A baseline is a regression reference, not a verified result | accepted | 2026-10-23, owner |
| 015 | First implementation task is P0.1 (baseline) before P1 geometry | accepted, P0.1 done | 2026-10-23, owner |
| 016 | Progress saving and recovery policy | accepted | 2026-10-23, owner |
| 017 | Format 0.2 implementation choices (exact-key migration, null unknown units, provenance rule, approval transitions) | provisional (agent, reversible) | 2026-10-24, Claude |
| 018 | Autonomous development and minimal communication | accepted | 2026-10-24, owner (project instructions) |
| 019 | Standards inventory choices (null edition, row-per-factor, specialist flags) | provisional (agent, reversible) | 2026-10-24, Claude |
| 022 | P3a model: dashboard model 2 topology on straight chords; Python solver; bearings as links in girder axes; modelling constants as the dashboard (tag Model) | provisional (agent, reversible) | 2026-10-24, Claude |
| 021 | P2 sections: one Super-T definition = product type + `supert_types[].shape`; asymmetric flared flanges from P1; composite on the P1 deck width; FD torsion | provisional (agent, reversible) | 2026-10-24, Claude |
| 020 | P1 geometry definitions: support line by printed bearing; bearing centre = girder line ∩ support line; chord; flange square to chord | provisional (agent, reversible) | 2026-10-24, Claude |

---

## ADR-001 Data tags and no invented values

- **Decision:**
  - Every value carries exactly one tag: Direct / Calculated / Missing-Flagged (plus Standard-verify, Input-user, Confirmed-Engineer, Assumed, Model in the format).
  - Placeholders are allowed only to let the model run. They are tagged Assumed, shown next to the input and listed in Needs Review.
- **Why:** the owner's absolute rule. A blank flagged value is useful; an invented value is misleading.
- **Effect:** schema validation enforces it (`schema/`); the Needs Review roll-up exists in every output.

## ADR-002 Bridge description JSON is the canonical and exchange format

- **Decision:**
  - The format is `pdf2bim.bridge/0.1` (`docs/BRIDGE_DESCRIPTION_FORMAT.md`, field catalogue `schema/fields.py`).
  - Each bridge also has a decision log (JSONL).
  - Every project is different, so a `custom` section holds values outside the catalogue; they can move into the catalogue later.
- **Why:** one portable, reviewable input for every layer and for the AI. It is independent of the database and the UI.
- **Effect:** all engines must read their input from this file (directly or through the database later). The dashboard does not do this yet (gap B-1).

## ADR-003 Girders are straight chords between bearings

- **Decision:** a precast girder is a straight member from its bearing at one support to its bearing at the other. Deck edges follow the alignment; edge flange widths take up the difference.
- **Why:** this is how precast girders are made and erected.
- **Effect:** the geometry engine (P1) and the model builder (P3). The current mesh still uses offset curves (gap C-2).

## ADR-004 One Super-T definition; flange widths from the grillage

- **Decision:**
  - There is one place that defines the Super-T (type + drawing overrides). Section properties, the Hog Calculator and design all read from it.
  - Edge girders flare: the outer flange edge of G1 and G4 lines up exactly with the deck edge (edge setback 0).
  - Inner flange edges: half the distance to the next girder minus half the gap.
  - The gap between flanges is an engineer-editable field (default from the drawing: spacing − flange).
  - Widths are computed along each girder from the grillage geometry.
- **Why:** owner instruction. The earlier design used a different section (1825) from the model (1515); see BR13A decision D-7 (superseded).
- **Effect:** implemented in the dashboard v45 (`src/gdef.js`). The flare is not yet applied to model stiffness or design (gap D-2).

## ADR-005 Acceptance policy for values

- **Decision:**
  - The AI may accept **Calculated** values it derived, with the derivation shown.
  - The engineer must accept **Assumed** and **Model** values and any change to a **Direct** value. `approved_by` is required; a Direct override needs evidence.
  - **Missing** values are never accepted; they stay open until data arrives.
- **Why:** the AI must not approve its own assumptions.
- **Effect:** enforced by `schema/decision.schema.json`.

## ADR-006 Python engineering core, TypeScript front end, strangler migration

- **Decision:** the target is:
  - a Python core (geometry, sections, model builder, solver interface, loads, combinations, checks, verification);
  - a TypeScript web front end;
  - an API between them;
  - PostgreSQL and versioned file storage when multi-user is needed.

  Migration is one module at a time behind interfaces. Each module is verified against the JavaScript dashboard and independent benchmarks before it is used. The JavaScript dashboard stays the working reference.
- **Why:** the single HTML file built by string replacement cannot become a multi-user platform. Engineering code must be callable without a browser and testable.
- **Open:** when the first Python module starts. Recommended: P1 geometry, after the P0 regression snapshot.

## ADR-007 Bearing restraint

- **Decision:** bearings are fixed at one support and free longitudinally at the other. Transverse and vertical restraint follow the bearing data in the bridge description.
- **Why:** owner instruction.

## ADR-008 Format 0.2 — original, overrides, significance, revision and hash

- **Decision (owner, 2026-10-23):** approved in principle, with these safeguards:
  - The original extracted value is **immutable**.
  - An engineer's override is stored **separately**, and the current accepted value is clearly identified.
  - Each change records: original source reference, old and new values, units, reason, evidence, author, timestamp, approval status.
  - The hash coverage and canonicalisation are defined exactly. The hash identifies content and detects change; it is **not** proof that the data are correct.
  - The schema migration and backward compatibility with 0.1 are documented. Schema tests and a worked example (original → override → approved value) are included.
- **Design:** `docs/FORMAT_0_2_SPEC.md`.
- **Status:** **implemented 2026-10-24** on branch `p0.2-format` (`FORMAT_0_2_SPEC.md` §6); tests 47/47 PASS. Awaiting owner review and merge.

## ADR-009 Standards data — framework now, content by review

- **Decision (owner, 2026-10-23):** a centralised, versioned standards-data architecture is approved in principle. The implementation of the framework is kept separate from approval of its engineering content.
- **Each entry records:**
  - standard, edition and amendment;
  - clause / table / authorised reference;
  - units, applicability and calculation context;
  - verification status, reviewer and date;
  - implementation version;
  - open interpretation.
- **Safeguards:**
  - Coefficients from the existing code are never entered as approved; their highest status is `code-extracted-unverified`.
  - The owner takes responsibility for engineering review and will arrange independent verification against authorised copies of AS 5100 and AS/NZS 1170.4.
  - Rules that need specialist interpretation are flagged for that review.
  - Until values and implementations are verified, the calculations that use them are flagged **unverified** and are not presented as validated final design results.
- **Design:** `docs/STANDARDS_DATA_SPEC.md`.
- **Status:** **framework implemented 2026-10-24** on branch `p0.3-standards` (`STANDARDS_DATA_SPEC.md` §5); 28 / 28 tests pass. **Content: 63 entries, all `code-extracted-unverified`. Nothing approved.**

## ADR-010 Planks later

- **Decision:** precast planks are added after the shared platform (P1–P6) is verified on Super-T. The owner will provide plank drawings for the product library.

## ADR-011 Environmental inputs as tables

- **Decision:** wind, temperature and earthquake inputs stay as name/value tables in the bridge description, not fully typed fields, for now.
- **Why:** owner priority is to read and model every bridge from primary and engineering input first.

## ADR-012 Tolerances are provisional

- **Decision (owner, 2026-10-23):** the proposed tolerances are approved as **initial engineering-software test thresholds for review**. They are not universal acceptance criteria.
- **Retained:** coordinates 1 mm, equilibrium 0.1 %, modal periods 3 %.
- **Before any tolerance is used as a release gate,** its justification and applicability are documented. The complete table (quantity, benchmark, metric, tolerance, justification, action) is in `VERIFICATION_STRATEGY.md` §4.
- **Distinctions the table must keep:**
  - coordinate tolerance is generation accuracy, not survey or drawing uncertainty;
  - equilibrium defines its reference load, the force and moment residuals, and numerical precision;
  - modal comparison requires the same benchmark boundary conditions and mass source, MAC pairing, and physically comparable modes.
- **Rule:** a passing tolerance never overrides a failed physical check, an incorrect boundary condition, a modelling error or an unresolved discrepancy. Stricter or different criteria are set where the quantity needs them.

## ADR-013 Control of `main`

- **Decision (owner, 2026-10-23):** no branch is merged into `main` until the owner has reviewed and approved it.
- The agent:
  - keeps `step-b2-br13a` and `docs/p0-architecture` available;
  - prepares a merge review (`docs/MERGE_REVIEW.md`);
  - works on new feature branches from the appropriate reviewed base;
  - never force-pushes or overwrites branches.

## ADR-014 Baseline is a regression reference

- **Decision (owner, 2026-10-23):** the P0.1 baseline records what the current software produces, so that regressions can be detected. The outputs are not treated as correct because they are reproducible.
- Verified reference results are kept separate from indicative outputs. Today every quantity is `indicative`; only the internal consistency checks are evaluated pass / fail.
- Replacing the reference snapshot is a reviewed change with its reason.

## ADR-015 Order of work

- **Decision (owner, 2026-10-23):** P0.1 (baseline) before P1 (geometry in Python).
- The substantial Python geometry work starts only after the baseline and the architecture decisions are documented and the P1 plan is reviewed.
- **Proposed sequence:** P0.1 → (review) → P0.2 format 0.2 → P0.3 standards framework → P1. P0.2 / P0.3 may run before or alongside P1 at the owner's choice.

## ADR-016 Progress saving and recovery

- **Decision (owner, 2026-10-23):**
  - Progress is saved incrementally throughout every substantial task (commit and push at checkpoints).
  - At the end of each session, the next session must be able to resume from the last verified checkpoint without asking the owner to repeat history.
  - A save to GitHub is reported only after it is verified against the remote.
- **Implementation:** `DEVELOPMENT_PRINCIPLES.md` §5; `docs/NEXT_SESSION.md` (resume point) and `docs/CURRENT_STATUS.md`; Claude Project memory and `claude/SOURCE_REPOSITORY.md` updated at session end.

## ADR-017 Format 0.2 implementation choices (provisional)

- **Decision (agent, 2026-10-24; reversible; owner review invited):**
  1. Migration rebuilds an original only when the decision key equals the record path exactly. **Alternative rejected:** matching parent keys, which wrongly gave the Super-T depth the old section name as its "original".
  2. Units not recorded in 0.1 stay `null`. **Alternative rejected:** parsing units from free-text reasons.
  3. New provenance rule: record source / derivation / ref describe the current entry.
  4. Approval transitions are limited to proposed→accepted/rejected and accepted→superseded.
- **Consequence:** BR13A has 4 reconstructed originals (D-6). D-8's earlier value stays only in the decision log.
- **Risk:** none to engineering values. All 928 values, units, tags and statuses are unchanged (tested).

## ADR-018 Autonomous development policy

- **Decision (owner, 2026-10-24, project instructions):**
  - The agent works through the roadmap autonomously and makes reversible decisions itself, recorded here.
  - It asks only when safety, the validity of calculations, licensing / confidentiality / security, or an irreversible action is at stake.
  - End-of-session reports are short (completed / tests / risks / next); detail stays in repository files.
  - **Progress is saved continuously** (ADR-016).
- **Consequence:** owner reviews of earlier stages (P0, P0.1) remain open but no longer block independent next stages. `main` is still never merged by the agent.

## ADR-019 Standards inventory choices (provisional)

- **Decision (agent, 2026-10-24; reversible):**
  - Edition and amendment are left `null` because the code does not record them. **Alternative rejected:** assuming the current editions.
  - Each load-factor row is one entry (`uls`, `uls_relieving`, `sls`).
  - Project inputs (wind speed, Z, temperatures) are excluded from standards data and listed separately.
  - The extractor keeps a review only while the code value is unchanged.
- **Consequence:** every calculation is labelled UNVERIFIED until the owner's reviewers approve entries.

## ADR-020 P1 geometry definitions (provisional)

- **Decision (agent, 2026-10-24; reversible):**
  1. A support line is defined by its printed whole-circle **bearing**. The new optional column `support_lines.bearing` (format 0.1 and 0.2, additive) holds it. Skew alone is not used: drawings give no sign convention, and BR13A showed the skew is chord-referenced.
  2. **Bearing centre** = girder line (control line offset by `line_offset`, square) ∩ support line. This follows the catalogue definition "offset at support bearing line".
  3. **Girder** = straight chord between bearing centres, extended by `bearing_offset`.
  4. **Flange edges** are measured square to the chord, as the dashboard `gwWidth` does.
- **Alternatives rejected:**
  - local normal + skew: wrong by up to 195 mm on BR13A;
  - curved girder lines: contradict ADR-003.
- **BR13A:** the support bearing exists only in a note. It is proposed as D-34 (by AI, not accepted). Geometry is built with `allow_proposed` and labelled PROVISIONAL until the engineer accepts D-34.
- **Consequence:** P3 must build the model on these chords and bearing centres, not on the frozen-mesh nodes (F-4).

## ADR-021 P2 section definitions (provisional)

- **Decision (agent, 2026-10-24; reversible):**
  1. **One Super-T definition** = product type (`lib:supert/<type>`) + the drawing dimensions in the new catalogue table `supert_types[].shape`. Engines never read shape values from `custom`.
  2. **Flange tips:** left and right are taken separately from the P1 flange edges, so the edge-girder flare enters the precast section, per ADR-004 (owner: edge Super-T widths flare to match the deck).
  3. **Composite:** deck slab of the P1 tributary width on the flange plus the `haunch`, transformed by n = E_deck / E_girder.
  4. **Torsion:** finite differences on the real geometry, as one material.
  5. **Missing solid-end zones are reported,** not assumed.
- **BR13A:**
  - D-35 (13 shape rows, including ttf 90 that the B2 importer had skipped) — proposed;
  - D-36 (haunch Assumed 0 mm) — proposed.

  Sections are labelled PROVISIONAL until both are accepted.

## ADR-022 P3a model builder choices (provisional)

- **Decision (agent, 2026-10-24; reversible):**
  1. Keep the dashboard's engineer-confirmed **Super-T model 2** topology (D-15), rebuilt on the straight chords from P1, with P2 sections along each girder and nodes at every section change.
  2. Use the dashboard's modelling constants: dummy × 1e-3, rigid × 1e3, deck strips with full rectangular J, deck-strip weight 0, cross girders weighted. They are **reported as Model settings**, so a Hambly-style alternative (for example slab J = b t³/6) remains an open engineering choice.
  3. **Bearings:** zero-length links in girder axes, stiffness 1e9 for fixed and 0 for free; elastic bearings come in P3b.
  4. **One Python solver** for all analyses. It was verified against the dashboard solver on the integrated BR13A model to 7e-10.
- **Alternatives considered:**
  - model 1 (girder centrelines only): rejected because the engineer confirmed model 2;
  - keeping the frozen .mct: rejected because the platform must build models for any bridge.
- **Consequence:**
  - the BR13A superstructure reproduces the frozen model within −1.2 % weight, 2 % deflection and ±11 % per-bearing reaction, with the differences explained (P3_MODEL_METHOD §3);
  - new proposed inputs D-37 (cross girder) and D-38 (solid end zones).

## ADR-023 P3b integrated model choices (provisional)

- **Decision (agent, 2026-10-24; reversible):**
  1. The substructure is **built from the description**, not taken from the frozen .mct (the dashboard only patches its frozen sill / pile mesh): sill beam on its plan setout centroid, soffit through the pile-head RLs, piles split at rock / ground / layer levels, springs by the dashboard rule (kh · D · tributary).
  2. **Bearings are short vertical links** from the Direct seat RL to the girder soffit (the frozen model spans 1.78 m from the sill top to the girder node line). The Assumed bearing height is checked against the drawn gap, not used for geometry (F-6).
  3. **Bearing positions come from P1** (GA girder setout ∩ support line). The abutment drawings' bearing chain disagrees by up to 530 mm (F-5); the engineer must resolve it.
  4. **Elastomer stiffness method as the dashboard** (Ec = 6 G S², bulk 2000 MPa). The coefficients are read from `standards/data` (unverified), so results carry the UNVERIFIED label.
  5. **The solver refuses numerically singular systems** (LU pivot ratio < 1e-13, or free-dof residual > 1e-4 of the largest load), because a mechanism was otherwise solved silently.
- **Alternatives considered:**
  - keep the frozen sill / pile mesh: rejected, since the platform must build any bridge;
  - long links to the girder node line, as frozen: rejected, because it is not the physical bearing height;
  - take bearing positions from the abutment drawing: deferred until F-5 is resolved.
- **Consequence:** BR13A vs the frozen integrated model: weight −0.6 %, bearing Rz within 5.6 %, pile toe within 2.4 %, midspan within 0.3 mm. New proposals D-39 (sill setout), D-40 (layer 12 mm, Assumed), D-41 (seat RLs).

## ADR-024 P3b load case, MIDAS writer and modes (provisional)

- **Decision (agent, 2026-10-24; reversible):**
  1. **Area and line loads are discretised in plan, with cells clipped exactly at the skewed deck ends,** and distributed by barycentric weights on a triangulation of the deck nodes (exact force and first moments). Line bracketing was tried and rejected: it lost moment conservation for 1.2 % of the load in the skew corners.
  2. **The .mct writer writes verified syntax only.** Elastic links and springs are written in the dashboard's format, marked UNVERIFIED. Nodal loads are not written until a native export documents `*CONLOAD`. Self weight is preserved through per-member materials (density = w / A).
  3. **Composite girders go to VALUE sections** (stiffness only) for now; COMPOSITE-GEN is deferred.
  4. **Modal mass = the static self weight + SDL** (deck strips, dummies and rigid members massless). The dashboard's modal mass rule (every member weighted) is **not** reproduced except to verify the solver (finding H-3).
  5. **The remaining load cases and the combinations move to a new stage P3c,** so that P3b closes with the model, bearings, SDL, export and modes.
- **Consequence:** the BR13A SDL total is within 0.3 % of the dashboard, and the distribution alone within 8 %. Modal solver = dashboard to 4.5e-8. The .mct needs the engineer's import test. Open items: M-1 (SDL split at A between the models), M-2 (horizontal modes 5–8 % shorter), H-3.

## ADR-025 P3c traffic engine (provisional)

- **Decision (agent, 2026-10-24; reversible):**
  1. **Traffic by influence surfaces on the integrated model,** with the dashboard's algorithm ported and generalised.
  2. **Load distribution by barycentric weights** on the deck triangulation (as the SDL), **not** the dashboard's line rule, which turns off-line bearing nodes into one-node "lines" (H-5). The line rule is kept only as an option, to reproduce the dashboard in tests.
  3. **The lane group is swept across the carriageway by default** (0.1 m), not packed at the left kerb (H-4).
  4. **Traffic constants inventoried as unverified standards data** and read through the accessor.
  5. **Defaults kept from the dashboard and reported as Model settings:** lateral wheel shift ±0.4 m, patterned UDL, no DLA on the UDL, 0.25 m steps.
- **Consequence:**
  - with the dashboard's rule, the engine reproduces the dashboard's envelope to 0.01 % (moments);
  - BR13A M1600 girder moments vs the dashboard sweep: −2 … +6 %.
  - The dashboard's design-time traffic results are affected by H-4 (G3 / G4 and outer bearings understated) and H-5 (inner bearings overstated, moments understated by 1–6 %); the owner decides on the dashboard.

## ADR-026 P3c imposed-strain, horizontal, wind and earthquake cases (provisional)

- **Decision (agent, 2026-10-25; reversible):**
  1. **Each case is ported from the dashboard and verified with an isolation run** (the P3c method on the dashboard's frozen model) before being run on the P3b model.
  2. **Corrections kept, not reproduced:**
     - the gradient is integrated exactly over each element's own section (not one design section);
     - the earth-pressure retained height is calculated from the levels (not a built-up height with an assumed 0.15 m bearing zone);
     - wind levers are measured from the model's node level (H-6);
     - the vertical-wind split uses exact statics (H-7);
     - the earthquake mass is the static self weight + SDL (H-3).
  3. **Centrifugal force uses the smallest alignment radius under the deck** (Model, conservative); wind at the ULS speed with (V/V_uls)² scale factors.
  4. **The combinations are a separate next stage,** after their remaining constants are inventoried.
- **Consequence:** every P3c case reproduces the dashboard on the dashboard's own model, to round-off or to its documented differences. On the P3b model the differences come from the documented model and input differences (M-2, M-3, H-3, retained height).

## ADR-027 P3c AS 5100.2 combinations (provisional)

- **Decision (agent, 2026-10-25; reversible):**
  1. **The dashboard's combination generator and evaluation are ported unchanged in logic** (`genAll`, `rxCombine`), with the traffic modelled as one moving-load case per vehicle model (lane factors inside the traffic envelope). The per-lane mode is not ported.
  2. **Every factor is read from the standards data** (`AS5100.2:load_factor:*`, new `AS5100.2:combination:*`), all code-extracted-unverified; none is approved.
  3. **One shared response set** (bearings, pile element ends, pile heads, springs) for the static cases, the traffic influence and the earthquake RSA, with fixed-end forces included in static values.
  4. **Only actions with an analysed case take part by default;** Missing-Flagged description items (pedestrian, flood, collision) are listed as not combined, not silently zero (the dashboard keeps them selected with zero effect: H-8).
  5. **Earth pressure is carried by SOo** (other fills) because the fill category is not in the description; recorded as a provisional input (larger adverse and smaller relieving factor).
- **Consequence:** the generated rows equal the dashboard's for 9 register / option sets, and the evaluation of the dashboard's primitives is exact. Combined bearing and pile actions on the P3b model differ from the dashboard's only through the load cases (H-4, H-5, M-1, M-3). Finding M-4 (A-G4 bearing uplift in the combined minimum) goes to the engineer. Girder and headstock responses are not yet in the response set.

## ADR-028 Combined-action schedule conventions (provisional)

- **Decision (agent, 2026-10-25; reversible):** section actions are reported on the +x face of each member end in member axes (girder M sagging +, N tension +; pile N compression +, pile moments projected on the sill axis / its normal); every extreme carries its governing row and position; the schedule is values only (no capacity check) and records the input hash and engine commit.
- **Consequence:** the schedule can feed P4 design checks without re-deriving signs; the P3 combination stage is closed. Concurrent actions (M with V, T) are not yet available (P4).

## ADR-029 P4.1 concurrent traffic actions by state reconstruction (provisional)

- **Decision (agent, 2026-10-25; reversible):** concurrent traffic actions come from rebuilding, per governing response, the exact load state of the envelope search (layout, lane ranking and factors, patterned UDL, vehicle position) as explicit point loads, then evaluating every response under it. The envelope algorithm itself is unchanged.
- **Alternatives:** storing the argmax state for every response during the envelope (memory × responses, more intrusive); a separate optimisation per interaction (later, P4.3 if needed).
- **Consequence:** each extreme has its concurrent actions, exactly consistent with the envelope (1e-15); concurrent values are admissible (inside every envelope). The concurrent pile resultant is a lower bound and the √ of separate envelopes an upper bound of the true largest resultant.

## ADR-030 P4.2 concurrent combination rows (provisional)

- **Decision (agent, 2026-10-25; reversible):** a concurrent vector is built for the governing row of each extreme by replacing each envelope term with the single state that gives the value `combine` took (traffic state, governing wind / surcharge part). Earthquake terms keep the unsigned envelope and are flagged until P4.3; flagged values are not used as concurrent design actions.
- **Consequence:** girder, bearing and sill concurrent actions are admissible and exactly consistent with the envelopes; pile actions wait for P4.3.

## ADR-031 P4.3 earthquake concurrency and pile resultants (provisional)

- **Decision (agent, 2026-10-25; reversible):** concurrent earthquake actions are the most probable values from the CQC covariance (c_j = C_ij / R_i); pile moment resultants in earthquake rows use the response ellipse (Menun-Der) with the 100 / 30 directional terms added linearly; other rows use √ of their separate envelopes. The √ of the full separate envelopes is no longer the reported pile resultant.
- **Alternatives:** time-history (not available), SRSS of directions inside the ellipse (less conservative than the 100 / 30 rule used by the combinations), dominant-mode signs (cruder).
- **Consequence:** BR13A pile resultants fall to 0.85–0.87 of the earlier √ approximation. Method choice affects design values: **engineer to confirm** before it is used for design (listed in the owner items).

## ADR-032 P4.5 design engine port, stage 1 (provisional)

- **Decision (agent, 2026-10-25; reversible):** the Super-T flexural strength is ported unchanged in method from the dashboard to `pdf2bim/design/flexure.py`, with every coefficient read from the standards data; the strand curve stays the PCI form already used, flagged as not from AS 5100.5. The dashboard's worked-example targets are reported but not used as a pass / fail benchmark (no source; internally inconsistent section properties).
- **Consequence:** E-1 is reclassified as a reference-data question (owner: source of the worked example, or another referenced example for T11). Next stages: SLS stresses (cracked / uncracked), N–M interaction, shear and torsion.

## ADR-033 P4.5 benchmark source and design readiness (provisional)

- **Decision (agent, 2026-10-25; reversible):** the dashboard's dgBench reference-spreadsheet outputs are used as the V4 benchmark for the design modules, asserting only the quantities the dashboard itself reports as agreeing (with its tolerances) and reporting the rest. BR13A station design is not run until fpb, effective prestress, fitments and deck bars exist; nothing is assumed to fill them.
- **Consequence:** E-1 is explained (method differences in dn and dv; Mu agrees 0.13 %); the owner can confirm by supplying the spreadsheet. The next autonomous stage is the prestress-loss (Hog) port that produces the effective prestress.

## ADR-034 P4.5 prestress losses: port and inputs (provisional)

- **Decision (agent, 2026-10-25; reversible):** the dashboard's Hog time analysis is ported unchanged in method (`pdf2bim/design/prestress.py`); its constants are standards entries (unverified). Inputs come from the description, P1 / P2 and the standards tables; the inputs the description did not hold are recorded as Assumed rows of the new field `design.prestress_losses` (D-42, the dashboard's Hog-tab values), refused unless the proposals are accepted. Where the dashboard's interpretation is ambiguous the dashboard's choice is kept and flagged (ueC half-trough rule, P4-4); `age_deck_cast` is read as an age (P4-3, owner to confirm).
- **Alternatives:** a new losses model (no benchmark); the dashboard's inputs copied as constants (breaks the description-only rule).
- **Consequence:** effective prestress per strand and station is available to the design checks; port = dashboard to 1e-12; BR13A results stay indicative until D-42 and D-1 are replaced by project data.

## ADR-035 P4.5 staged SLS actions (provisional)

- **Decision (agent, 2026-10-25; reversible):** the staged SLS check (port of dgLC) takes the non-composite moment Mnc as the simple-span moment of girder self weight + wet deck on the bearings (the losses analysis loads), and the composite SLS moment from the AS 5100.2 SLS envelope with the self-weight action DLc removed; ULS uses the full envelope. Axial forces are the concurrent values of the governing rows. Temperature-gradient primary strains (with the governing SLS row's factors) and deck differential shrinkage (losses analysis) are applied as free strains (stage 7, 2026-10-25).
- **Alternatives:** a staged-construction analysis (not in the platform); the composite-model DLc as Mnc (wrong stage: girder self weight would act on the composite section).
- **Consequence:** diaphragm / cross-girder self weight on the girder alone is not in Mnc (it is in neither stage of the SLS check); the governing SLS row is chosen by the moment, not the fibre stress. Both are listed for the engineer (P4-5) and for a later stage.

## ADR-036 P4.4 MIDAS comparison format (provisional)

- **Decision (agent, 2026-10-25; reversible):** MIDAS results are compared through CSV result tables with an explicit header map and sign conventions held as data in `pdf2bim/model/midas_compare.py`, marked UNCONFIRMED until the owner's first export; modes are paired by MAC, never by order.
- **Alternatives:** reading MIDAS binary / API results (not available here); comparing by mode order (rejected by T7).
- **Consequence:** the comparison runs as soon as tables exist; the first real export may need the map corrected (one place), which must be recorded with the export as evidence.

## ADR-037 P5.1 run records and the stale rule (provisional)

- **Decision (agent, 2026-10-25; reversible):** every tool output carries a run record (description revision and content hash, decisions, engine commit, standards / library hashes, layers). An output is stale unless every description revision since it was made is explained by a decision whose `affects` misses the output's layers; standards / library changes always make it stale; engine changes are reported separately.
- **Alternatives:** path-level dependency tracking (exact, but needs every engine to declare the paths it reads — later); always stale on any change (simple, but every unrelated proposal would invalidate every result).
- **Consequence:** the `affects` field of a decision must be filled correctly (now validated by the proposer); revision notes must name their decision (the proposal and acceptance tools do).

## ADR-038 P5.3 / P5.4 import and acceptance rules (provisional)

- **Decision (agent, 2026-10-25; reversible):** extracted values enter the description only as proposals (never overwriting Direct / Confirmed values: conflicts become queries; no unit conversion by the importer); the engineer's decision is recorded by `schema/accept_decision.py` naming a person — the AI cannot accept or reject.
- **Consequence:** the interchange sheet is the extraction contract; the extractor's own multi-tab workbook needs a label → path map (P5.5). Supersession of accepted overrides is a later addition.

## ADR-039 P4.5 stage 8 shear / torsion at the girder stations (provisional)

- **Decision (agent, 2026-10-26; reversible):** the dashboard's closed-box torsion geometry (dgGeo, open section) is ported unchanged; its box parameters are mapped from the P2 Super-T parameters (n = S, Bb = bw, twT = twB = tw, sd = ttf + ifD, tb = d2 - d1, tt = 0). Actions per station: the ULS row that governs |V*| at the nearer girder element end, with the concurrent T*, M*, N* of that row (P4.2). Fitments act as the shear legs and, per design option torsion_tie_legs, as the closed torsion tie legs.
- **Alternatives:** the dashboard's own 12-point outline (a second section definition — rejected, one definition rule); enveloped V, T separately (not concurrent).
- **Consequence:** stations inside the 2 m solid end blocks are not checked (solid-block geometry not mapped yet); strand development not checked.

## ADR-040 BR13A development values (owner instruction 2026-10-26)

- **Decision (owner, Masoud, 2026-10-26):** BR13A is used to develop the software. Reasonable values based on the code and actual practice may be assumed where the drawings are silent or ambiguous, as long as they remain changeable. On that basis D-34 … D-43 were accepted (approver recorded: Masoud, with the instruction as the note), and D-44 (top-of-bearing levels and vertical grades from the drawings, 75 mm bearing unit height assumed), D-45 (fitments N12 2 legs @ 100 / 200, deck bars N16 @ 200) and D-46 (fitment covers 40 / 45, aggregate 20 mm, one tie leg per web) were proposed and accepted the same way.
- **Consequence:** the BR13A description has no proposed decisions; the tools run from accepted values (no allow_proposed). Every assumed value stays tagged Assumed with what replaces it, listed in the Query Register, and can be overridden through the normal proposal / acceptance tools. **BR13A results remain development results, not design results.**

## ADR-041 P4-6 grillage torsion stiffness factor on Super-T composite J (provisional)

- **Decision (agent, 2026-10-26; reversible; per ADR-040):** a `girder_J_factor` parameter is added to `analysis.grillage` (Assumed / Model, default 1.0) and applied to the composite Super-T J_geometric in `builder.py`. The default is α=1.0 (full FD closed-cell value).
- **Alternatives considered:**
  - α ≈ 0.5 (Hambly, grillage_modelling_reference Annex B): reduces peak governing u from ~2.8 to ~1.6 at the critical stations. Appropriate when the grillage over-estimates torsional stiffness; not justified here — the FD J is mechanically correct for the composite closed cell.
  - Torsion from the closed-box share only: equivalent to the FD value (J_geometric already uses the closed-cell Bredt formula).
- **Rationale for α=1.0:** (1) J_geometric is the mechanically correct Bredt torsional stiffness for the composite section — there is no structural reason to reduce it. (2) The high uT / uV at the current stations reflects the Assumed fitments placeholder (D-45) — the fitment quantity, not the J model, is the design issue. (3) α=1.0 is conservative: it gives an upper bound on torsion demand and on the closed-tie requirement. (4) The Hambly 0.5 correction targets grillages that use the full rectangular J for a section that is not a closed tube; the Super-T composite section IS a closed tube.
- **Sensitivity (α=1.0 vs α=0.5, T scales linearly with J):** peak u drops from 2.79 → 1.60 at G1 x=9 m; uT from 2.23 → 1.12 (still > 1.0 — closed ties required at critical stations either way). Governed by uV throughout; uL unchanged (≤ 0.83).
- **Consequence:** girder_J_factor = 1.0 is stored as Assumed (replaceable); the owner can change it to 0.5 or another value via the normal proposal tool. The high u values reflect the fitment placeholder — the design will change once actual fitments are supplied (D-45, D-1).

## ADR-042 Moment releases at rigid-arm ends of Super-T grillage model (provisional)

- **Decision (agent, 2026-10-27; reversible; per ADR-040):** in the "small box" Super-T grillage model (grillage_modelling_reference §4), each transverse rigid link connecting a main girder node to a nominal web member node (on the W1 or W2 lines) has its vertical bending DOF (solver Iy, strong axis) released at the **web/nominal-member end**. The main girder end remains fully fixed.
- **Implementation:** `builder.py` `add()` now accepts `releases={"i":"Iy"}` / `releases={"j":"Iy"}`; the rigid-arm creation block determines which end is on a web line and tags accordingly. `mct.py` emits a `*BEAMEND` block mapping solver `Iy` → MIDAS DOF code `"000010"` (Ry, position 4 in the 0-indexed Dx Dy Dz Rx Ry Rz string).
- **Basis:** grillage_modelling_reference §4: "link ends at nominal members released for moment." The rigid link transmits shear and axial force; the main girder carries all vertical bending. Releasing at the web-line end prevents the nominal member from attracting spurious moment from the rigid-arm constraint.
- **MCT syntax:** `*BEAMEND` is **UNVERIFIED** — not yet confirmed by a MIDAS Civil import. Written only when `include_unverified=True` and flagged in `rep["unverified_blocks"]` and the status string. Awaits engineer import test (same as `*ELASTICLINK`, `*SPRING`).
- **DOF mapping:** solver Iy (vertical bending, strong axis) = MIDAS Ry = DOF code position 4 (0-indexed) = `"000010"`. If other DOFs are needed, extend `_DOF_CODE` in `mct.py`.
- **Consequence:** the model topology is unchanged; rigid arms now correctly isolate bending at the main girder. Peak u values unaffected (releases are on dummy web members with near-zero stiffness contribution). MCT import test required before this result can be relied on in MIDAS.

**ADR-042 update (2026-10-28):** MIDAS rejected `*BEAMEND` ("Parsing Error ... Invalid command"). Replaced by `*FRAME-RLS` (two lines per element, boundary group `Releases`), syntax from the engineer's native BR13B export; always written.

## ADR-043 Deck-top grillage reference with member offsets (Option B, D-48)

- **Decision (owner, 2026-10-28; switchable):** the top of deck is the reference level. Nodes sit at the finished deck top (below surfacing); every member with a section is offset down to its own centroid — slab strips −t/2, cross girders −depth/2 (top flush with the deck: **Assumed**, the drawings give width × depth only), composite girders to the transformed centroid of the drawn station. Dummies, rigid arms and outriggers stay on the node plane. Owner chose to apply it to **both** the platform solver and the MIDAS export, so the two still analyse the same structure.
- **Setting:** `analysis.grillage` row `deck_top_reference` = 1 (D-48). 0 restores Option A (all members on the deck-soffit node plane, the earlier model).
- **Basis:** grillage_modelling_reference Annex C — Option B for frames / axial-sensitive structures; BR13A's integrated fixed abutment is one.
- **Implementation:** `solver.py` rigid end offsets (`off=`, 6×6 transformation folded into T; test: equals explicit stiff stubs to 1e-5); `builder.py` node level and per-member `dz`; `substructure.py` bearing top = node − node_above_girder_top − D; `mct.py` section offset `CT` on offset members (top of section on the node = the solver offset), reader parses it back (round trip exact).
- **Consequence (BR13A self weight):** girder moments unchanged, vertical bearing reactions within 1 %, horizontal bearing forces change up to ~15 %, girder axial force rises (max 56 → 116 kN). Restraint actions (temperature, shrinkage, braking) are the most affected. Design checks use girder M only; girder axial force from eccentricity is not yet carried into the design checks.
- **Unverified:** that MIDAS applies the section offset in the analysis (expected for MIDAS Civil); confirm by comparing the imported model's self-weight reactions with the report.

## ADR-044 No cross girder outside the edge Super-Ts (owner, 2026-10-28)

- **Decision (owner):** support-line cross girders exist only between the Super-Ts. Outside the edge girders there is only the deck cantilever.
- **Implementation:** `builder.py` — support-line segments beyond the outer web lines (G1W1 / G4W2) become massless nominal links (role `support_edge`, girder-alone × 1e-3), not a slab strip: the cantilever slab stiffness is already in the neighbouring uniform transverse strips, so a strip on the support line would double-count it. Cross girder weight falls by the removed segments (BR13A superstructure SW 4130 → 4011 kN).
- **Frozen comparison:** `tools/compare_frozen_superstructure.py` drops the frozen model's XG segments outside the edge girder chords (+ web offset), so the cross-implementation check stays like-for-like (weight within 2 %, bearings within 15 %, deflections within 5 % — unchanged tolerances).

**ADR-042 correction (2026-10-28):** the releases were written to the .mct but NOT applied by the platform solver (the builder did not pass them to `Model.beam`). Found by the first MIDAS run: transverse member forces differed by up to 70 %. `solver.py` now condenses released end dofs (`rel=`, test: propped cantilever exact); after the fix every node matches MIDAS to 0.013 mm and every element force to 0.4 % (`tests/model/test_midas_run.py`). All platform results before this commit carry the error; changes are in transverse / torsion actions, global vertical response barely moves.

## ADR-045 Rigid-arm moment releases removed (owner, 2026-10-28) — supersedes ADR-042

- **Decision (owner):** no moment releases on the Super-T rigid arms. Back to the engineer-confirmed model 2 (D-15): the deck slab is continuous over the girder webs and the cantilever is fixed to the girder.
- **Why:** once the solver applied ADR-042 (fixed 2026-10-28), the released web ends left the cantilever deck held only by nominal torsion and the slab simply supported at every web. SDL deck-edge deflection 78 mm (5.9 mm without), girder SDL moment +13 %, girder torsion +40 %.
- **Implementation:** `builder.RIGID_ARM_RELEASES = False`. The solver keeps release support (`rel=`, tested); the .mct writes no *FRAME-RLS block. `tests/model/test_midas_run.py` switches the releases back on, because the MIDAS run of 2026-10-28 was made on the released model; a MIDAS re-run of the current file will replace that evidence.

## ADR-046 Earthquake mass lumped at the nodes, X Y Z (owner, 2026-10-28)

- **Decision (owner):** the platform's response-spectrum analysis uses MIDAS's mass idealisation — member self weight lumped half at each end node plus the SDL as nodal mass, in X, Y and Z — instead of consistent member mass at the centroids. Owner: "more conservative".
- **Evidence:** MIDAS run 2026-10-28g (Loads to Masses X, Y, Z): the platform with this mass reproduces MIDAS EQ_L / EQ_T to 0.0-0.9 %; with consistent centroid mass girder EQ moments differ by up to ~24 %, pile actions by up to ~11 %.
- **Implementation:** `earthquake.earthquake_rsa` default path builds the lumped mass and calls `Model.modes(beam_mass=False)`; an explicit `extra_mass` keeps the old behaviour (beam mass consistent + given nodal mass). `Model.modes` default unchanged (consistent) for the modal comparisons. The .mct writes *LOADTOMASS direction XYZ.
- **Consequence:** earthquake actions (and the ULS-H combination rows, pile design actions) change; re-run of the combined actions needed.

## ADR-047 New bridge descriptions from extracted values; development inputs as proposed overrides (P6, 2026-10-28)

- **Decision (agent, reversible):** a new bridge starts from `tools/new_description.py`.
  - Every catalogue field is written; unfilled fields are Missing-Flagged and nothing is invented.
  - Revision 1 holds the extracted state as the original.
  - Values the drawings do not give but the chain needs are added as overrides **proposed** under one decision (B12626: D-1, `projects/B12626/dev_inputs.py`). They are tagged Calculated, Assumed with what replaces them, Standard-verify with a reference, or Model.
  - Tools use them only with `--allow-proposed`, as BR13A's D-34…D-46 were used before acceptance.
- **Why:** the owner asked for B12626 to be "a second example to test our model". Running the unchanged chain needs complete inputs, but the extraction rule forbids assumptions in extracted values. Proposed overrides keep both: the extracted record stays intact, and the owner accepts or replaces each assumption.
- **Alternatives:**
  - Writing assumptions straight into the description was rejected: it mixes them with drawing values.
  - Stopping at the first Missing input was rejected: it finds only one gap per run.
- **Catalogue change:** `supports[].piles[].wall_thickness` and `materials.steel` for concrete-filled steel tube piles (G-2, `docs/P6_SECOND_BRIDGE.md`).
- **Format limitation:** an override needs an existing record. A table row the chain needs is therefore written as a Missing-Flagged placeholder row in revision 1.
- **Status:** D-1 is PROPOSED. B12626 results are provisional.

## ADR-048 Barrier superimposed dead load factor by how well its weight is known (owner, 2026-11-02)

- **Decision (owner rule, H-12):**
  - A barrier is 'SDL – special case permanent' (AS 5100.2 SDLs, ULS 1.4) when it is treated as permanent SDL and its self weight is accurately known.
  - Otherwise it is 'SDL – permanent' (SDLp, ULS 2.0).
  - It is also SDLp when the applicable standard or the project design criteria require 2.0, or the load uncertainty justifies the higher factor.
- **Implementation:**
  - `loads.barrier_action` sets "accurately known" from the data-source tag of `deck.barriers[].weight` in use: Direct, Calculated (from drawing values) or Confirmed-Engineer.
  - Assumed or Missing weights stay at 2.0.
  - `combinations.settings` item `barrier_sdl_action = SDLp` puts every barrier at 2.0 (project criteria).
  - The SDL case is split: SDLp = surfacing + other SDL + uncertain barriers; SDLs = barriers with known weight. The .mct writes them as SDL and SDLs.
- **Effect:**
  - BR13A: no change (barrier weights Assumed).
  - B12626: outer precast barriers (6.01 t / 5.58 m, 109402) take 1.4. The median barrier stays at 2.0 (its density is assumed).
- **Factors:** code-extracted standards entries AS5100.2:load_factor:SDLs / SDLp (UNVERIFIED).

## ADR-049 Web application stage 1: local Python API over the existing tools, TypeScript front end (P7.1, 2026-11-02)

- **Owner request (2026-11-02):** "a software or web base that I can upload drawings and see everything happening there, including model analysis and design"; text-only output is not acceptable for engineering work. P7 brought forward; H-11 stays open.
- **Decision (agent, reversible):**
  - `app/server.py` (Flask) serves an API and a single-page front end. Each chain step runs the existing tool as a subprocess (`build_geometry`, `build_sections`, `app/model_view.py`, `export_mct`, `combined_actions`, `girder_checks`), so the app computes no engineering value and the results equal the command-line results.
  - Front end in TypeScript (ADR-006), no framework, three.js for 3D; bundled with esbuild to `app/static/app.js`, which is committed so the app runs with Python only.
  - Uploads, rendered pages and runs live in `app_data/` (git-ignored): drawings are confidential and must not reach the repository.
  - A new bridge gets a blank description from `tools/new_description.py` (all Missing-Flagged); nothing is filled in automatically.
  - Results show provenance (run id, engine commit, proposed inputs used) and the INDICATIVE banner; without a run the committed repository outputs are shown, labelled.
- **Alternatives:** FastAPI (not installed; no gain at one user); a hosted artifact page (cannot run the Python engine); React (a framework is not needed yet).
- **Not yet (P7 later stages):** automatic extraction from uploaded PDFs (needs an AI service: key / confidentiality decision), editing values and accepting decisions in the app, users / log-in and hosting, PostgreSQL. Until log-in exists the server listens on localhost only.

## ADR-050 Decisions and engineer input in the web app (P7.3, 2026-11-02)

- **Decision (agent, reversible):** the app's Decisions tab accepts or rejects a proposed decision, and the Bridge data tab lets a person enter a value for a Missing / Assumed / proposed record. Both call the existing tools: `schema/accept_decision.py` and `schema/propose_override.py` (a person's entry is proposed under a new decision and accepted by the same person). History, rule checks, JSON-schema validation and the refusal of AI approval (ADR-005) therefore apply unchanged. A name is required; a rejection needs a note; entry tags limited to Direct (with its sheet), Input-user, Confirmed-Engineer.
- **Runs record the description revision;** the Overview warns when the bridge data changed after the last run.
- **Bugs found by this stage and fixed at the source:**
  - `accept_decision` did not set the record's `decision` field, so any accepted Input-user / Confirmed-Engineer value failed the schema.
  - B12626 D-1 log entry was invalid against the decision schema (`to_tag` null; layer `sections` does not exist), so D-1 could never be accepted. `dev_inputs.py` and the log fixed: `to_tag` Assumed (mixed set, labelled by its weakest tag); affects geometry, model, loads, design.supert, substructure.
  - The app rounded bridge values to integers on screen (barrier offset −9.8433 shown −10); values are now shown exactly as stored.

## ADR-051 App completion stages P7.4–P7.7 (2026-11-02)

- **Owner request:** bring the app to completion as a professional, comprehensive platform; more examples later. Plan in `docs/P7_PLAN.md`.
- **P7.4:** `start_app.bat` / `start_app.sh` + `requirements.txt` so the owner runs the app on his PC (the cloud workspace address cannot be reached from outside).
- **P7.5:** natural modes in the model view with the earthquake mass rule (ADR-046), via `earthquake.lumped_mass` extracted so there is one definition; BR13A T1 0.5626 s = MIDAS run g 0.563 s (test). Sections tab draws the Super-T / composite section from the section engine outline.
- **P7.6:** `app/report.py` writes a printable calculation report per run (last chain step) from the run outputs only.
- **P7.7:** Verification tab compares drawing-printed design actions held in the description (tag Direct, e.g. 109035 pile loads) with the latest results and lists the recorded MIDAS runs. It reports differences; colour bands (5 / 15 %) describe size only, acceptance stays with the engineer.

## ADR-052 Third example bridge B12453 (SB02, Sydney Gateway) and report benchmark (P8, 2026-11-04)

- **Owner request:** run the third bridge (drawings plus design report RPT-000001 rev E) and check the results against the report's numbers. The owner's PDF and docx are not committed.
- **Done:**
  - `projects/B12453/extraction/values.py` extracts 437 tagged values from 22 documents.
  - `dev_inputs.py` proposes 116 development inputs under D-1 (PROPOSED; the owner accepts).
  - The unchanged chain runs end to end in the app (run 20261104-084337).
  - `tests/model/test_b12453_chain.py` passes 9/9 against printed geometry.
  - `compare_report.py` writes `projects/B12453/model/COMPARISON_REPORT.md`.
- **Result (indicative):**
  - Girder M is −15 % and bearing N max −17 %, consistent with HLP400 not being modelled.
  - Pile N is within −11 / +9 %.
  - Pile M is about −52 % (placeholder soil springs; Appendix J not supplied).
  - φMu is −18 %, but the platform's un-factored Muo is within 2.6 % of the report's "design capacity". Recorded as a query; nothing changed.
- **Not done (gaps):** HLP400 vehicle; buffer bearings and restraint blocks; soil-spring sensitivity; separate µ per direction; shear-check aggregate size (blank, not assumed).
- **Next:** the HLP400 standards entry (UNVERIFIED) with the SB02 placement rule, then rerun the comparison.

## ADR-053 HLP heavy load platform in the traffic engine (P8.2, 2026-11-04) — PROVISIONAL

- **Why:** SB02 (report table 2-7 / 0101) requires HLP400 on the carriageway centreline ±1 m, with no SM1600 alongside. The engine had only M1600 and S1600.
- **What:**
  - `traffic.platform_effect` / `_platform_state` scans one platform: two trailers of axle lines, a variable trailer gap in 1 m steps, wheel positions across the platform, and lateral shift within ±range. No UDL and no lane factor.
  - The results go under the existing register action `HLP` (factors ULS 1.5 / SLS 1.0, which agree with report table 2-9). The concurrent traffic state rebuilds exactly (test).
  - Switched on by a `loads.traffic_models` row `HLP320` / `HLP400` (Direct from the report).
- **Standards entry `AS5100.2:traffic:HLP400` is `placeholder-unverified`.** It has no code source and no authorised copy: 16 × 250 kN axle lines at 1.8 m, gap 6–15 m, 4 wheel positions at ±0.5 / ±1.5 m, DLA 0.1. These are the agent's recollection of Fig 7.3, and the owner must check them. It is generated by `standards/extract_from_code.py placeholders()`. The standards test now admits `placeholder-unverified` (still below any reviewed status).
- **Not done:** 0.5 × SM1600 in the other lanes alongside HLP (needed for SB01 and B12626); per-lane HLP positions for SB01.
- **Effect on SB02:** HLP governs some SLS rows (bearing N max +2 %) and no ULS row. The girder gap against the report stays at −15 % (see `projects/B12453/model/COMPARISON_REPORT.md`).
- **Update 2026-11-04 (owner input).** The owner confirmed 16 axle lines × 250 kN at 1.8 m (4000 kN), overall width 4.5 m and tyre contact 500 × 200 mm, citing AS 5100.2:2017 Cl 7.3 / Fig 7.3. The tyre positions are spread to the outer tyre centres at ±2.0 m. Still agent placeholders: the trailer gap of 6–15 m, the 4 tyres per axle line, and DLA 0.1. The entry stays `placeholder-unverified` until an authorised copy is checked. SB02 rerun 20261104-173933: bearing N max 1,712 kN (+0.8 % from the wider spread); girder results unchanged.
- **Update 2026-11-04 (sources the owner pointed to).** The owner named AS 5100.7:2004 and NZTA RR 361 Fig 2.4, but the links did not come through and no file was attached. The NZTA report and the MIDAS / VicRoads pages could not be read. The Autodesk AU handout SE6327 (public) confirms the placement rules the engine already uses: ±1.0 m lateral, accompanying lane factor 1.0, and 0.5 M1600 / S1600 in unobstructed lanes (that last rule is not implemented). It says the vehicle configuration is in AS 5100.7, which is licensed and not reachable. The trailer gap, the tyres per axle line and the DLA remain placeholders.
- **Update 2026-11-04 (definition supplied by the owner).** HLP400 is transcribed from AS 5100.7-2004 Appendix A (A2.2.4, Fig A3, A2.2.10.3, A2.2.5.2), a superseded edition supplied by the owner. The MIDAS Civil HLP400 library vehicle (owner screenshot) agrees.
  - 16 axle rows × 250 kN at 1.8 m.
  - 4 dual wheels per row at ±1.1 / ±2.0 m (Calculated from Fig A3).
  - DLA 0.1.
  - The 6–15 m central gap applies to continuous bridges only; the engine offers it only when there are more than 2 supports.
  - The entry status is now `transcribed-unverified`. AS 5100.2:2017 Cl 7.3 and Amendment 2:2024 are still to be checked.
  - SB02 rerun 20261104-175724: HLP400 governs the SLS results. Girder SLS M −5 %, bearing N max −9 %, pile SLS N −0.4 / −3.8 % against drawing 0201.

## ADR-054 Haunch concrete as superimposed dead load (2026-11-05)

- **Owner rule (2026-11-05):** the extra deck concrete from precamber and the vertical profile is treated as superimposed dead load.
- **What:**
  - New description field `deck.haunch_concrete` (table: girder, w kN/m).
  - `loads.sdl_case` applies it as a line load along each girder chord, end to end, in the permanent SDL part (`SDLp`, report table 2-9 SDL permanent: ULS 2.0 / 0.7, SLS 1.3 via the register).
  - The girder self-weight still uses the 200 mm minimum slab only.
- **SB02 values (D-1, PROPOSED):**
  - Haunch is parabolic and zero at the thinnest point (deck "200 MIN").
  - Extreme value = crest-curve rise over the 33.441 m girder chord (58.5 mm, 0111) − girder net camber at deck pour (80 − 27 = 53 mm, 0600; deck pour age 100 days proposed) = 5.5 mm, largest at midspan.
  - Mean over the girder = 2/3 × 5.5 = 3.7 mm; × flange width × 25 kN/m³ gives 0.17–0.18 kN/m per girder, 23.5 kN in total.
  - Girders follow the crossfall (0113), so there is no transverse wedge.
  - On SB02 the crest curve nearly cancels the precamber. On a flat or sag profile the same rule gives the haunch largest at the ends, as the owner described.
- **Effect (run 20261105-065703):** girder ULS M +0.3 %, SLS M +0.3 %. Pile and bearing changes are under 0.3 %.
- **Open:** replace with the designer's haunch / deck-level table, or with deck RLs less girder tops, when available.

## ADR-055 Barrier line load from the drawn section; HLP with half M1600 and accompanying lane factors (2026-11-05)

- **Owner request (2026-11-05):** apply accompanying lane factors to the moving load, and calculate the barrier line load from the barrier shape.
- **Barrier (SB02):**
  - `values.py` builds the precast PB-1 and in-situ stitch-pour polygons from 0909 section 1 (dimensioned; the stitch diagonal end is scaled at y 577).
  - Area and centroid use `loads._area_centroid`, × 25 kN/m³ (report table 2-4), giving 11.47 kN/m.
  - The centroid is 252.2 mm outward from the inside face, so offsets are −6.252 / +1.252 (Calculated; the D-1 offset proposals were removed).
  - Check: the PB-1 polygon alone gives 9.28 kN/m against the 0902 unit mass of 8.78 kN/m (+5.7 %; chamfers, conduits and recesses ignored).
  - Twin steel rails are not included (mass not printed).
- **HLP + 0.5 M1600:**
  - A `loads.traffic_models` row `<HLP>_with_half_M1600` switches it on.
  - The HLP occupies two standard lanes, or the carriageway if narrower, centred on its (shifted) position.
  - The free lanes are packed outward on both sides, each loaded with 0.5 × M1600 (patterned UDL + vehicle) and ranked with the accompanying lane factors after the first (HLP = lane 1, factor 1.0): 0.5 × 0.8, 0.5 × 0.4 ...
  - The envelope is the maximum over lateral shifts. The governing state rebuilds exactly (test).
  - Interpretation, PROVISIONAL: the ALF ranking of the free lanes and taking the HLP register factor (ULS 1.5) for the whole group. The platform source (AS 5100.7-2004 A2.2.5.2 / A2.2.6) says not to apply the multiple-lane factors to the HLP and gives no rule for the accompanying lanes.
  - SB02: off (report table 2-7 "No"). B12626: on (cover sheet). Piles are unchanged (+1.2 / +2.5 / +24.8 % against 109035).
- **Effect on SB02 (run 20261105-071140):** girder ULS M −10.3 %, SLS M −3.0 %, bearing N max −7.4 %, pile SLS N +0.9 / −2.5 %, pile ULS N +8.3 / +10.4 % against drawing 0201.

## ADR-056 Divided decks: carriageway rows (P8 stage 4a, 2026-11-05)

- **Why:** SB01 has two carriageways with a median barrier. The engine had one carriageway, so lanes could straddle the median.
- **What:**
  - New field `deck.carriageways` (table: name, left, right).
  - Traffic: lane layouts per carriageway (left-packed or swept within that carriageway). The bridge layouts are every combination of the carriageways' layouts. All lanes are ranked together with the accompanying lane factors.
  - HLP: one platform, centred on any carriageway (±range). With half M1600, the free lanes of its carriageway plus the left-packed lanes of the other carriageways are loaded.
  - SDL surfacing is applied on each carriageway only.
  - Empty table: unchanged behaviour (single carriageway between `carriageway_left` / `carriageway_right`).
- **Test:** B12626 split into two carriageways (synthetic) gives 169 layouts, 6 lanes, and every lane inside a carriageway. The HLP and M1600 governing states rebuild their envelope values.
- **Shortcuts (flagged in code):** the HLP is centred on the carriageway, not on "any two marked lanes" (needs the marked-lane setout). The other carriageways' lanes are left-packed when accompanying the HLP.

## ADR-057 Drawing reader through the Claude API (P9.1, 2026-11-06) — owner decision P7.2

- **Owner decision (2026-11-06, Masoud):** drawings may be sent to the Claude API with the owner's key, so the app can read new drawings automatically on upload. This resolves open decision P7.2.
- **What:** `pdf2bim/extract/` sends each page (image + text layer) to Claude with the field catalogue and the no-assumption rules. Claude only proposes. `verify.py` decides deterministically:
  - the path must be a catalogue field (or `custom.*`);
  - Direct: the quote must be on the page and the number must be printed on the page;
  - Calculated: the expression is re-evaluated (arithmetic only) from printed numbers;
  - wording that is not a printed literal becomes `Model` with the quote as its note;
  - scanned pages are rejected;
  - sheets that disagree leave the field Missing-Flagged with the candidates.
  - The output goes through `tools/new_description.py`.
  - Every page's answer and checks are kept for audit (`app_data/<id>/extract/<run>/pages/`), with a summary in `EXTRACTION.md`.
- **App:** the Drawings tab gets a "Read the drawings with Claude" panel.
  - The key is set from `ANTHROPIC_API_KEY` or saved in `app_data/settings.json` (mode 600, git-ignored, never echoed).
  - Only new (uploaded) bridges whose data has no reviewed revision can be read; repository bridges are refused.
  - The model defaults to `claude-opus-5-5`.
- **Fix:** the page index uses pdfium instead of pdfplumber. The 143-sheet SB02 set took over 100 s with pdfplumber and crashed the dev server; it now takes about 3 s.
- **Not yet:** proposing the inputs drawings never give (soil, bearings, temperatures) as a D-n decision for engineer acceptance; a live run on a real set with the owner's key (no key in the cloud session).
- **Tests:** `tests/extract/test_reader.py` 16/16, `tests/app/test_reader_app.py` 10/10 (fake API, no network).

## ADR-058 From upload to design checks without a bridge script; Girder editor (P9.2 / P9.3, 2026-11-06)

- **Owner request:** upload new drawings and have the platform build the model and run all the analysis and design checks, with the BR13A dashboard's girder editing (section, reinforcement, tendons) applied to any bridge.
- **P9.2 `pdf2bim/extract/propose_missing.py`.** After a reading, every input the drawings did not give and the chain needs is proposed as ONE decision D-1 (AI, proposed, never accepted by AI):
  - deck and girder placeholders, bearing elastomer, soil and rock springs, backfill;
  - wind, temperature and gradient rows, earthquake Rf / damping, prestress-loss inputs;
  - the same placeholders BR13A / B12626 / B12453 ran with, each Assumed (or Standard-verify with its key) with what should replace it.
  - A value read from the drawings is never overwritten. Placeholder rows are added to tables so the proposal has a record.
- **Proof on SB02.** Starting from SB02's extracted values with no SB02 script, the generic proposals (111) gave a full chain run (20261106-153555): geometry → model → actions → design → report.
  - Against the report: girder SLS M −4.0 %, ULS M −11.4 %, bearing N max −8.2 %, pile SLS N +0.2 / −3.2 %.
  - These are within about 1 % of the run with SB02's own development inputs.
- **P9.3 Girder editor tab.** For each Super-T type:
  - section and material values; tendons one row per strand (debond lengths, on / off); bars; fitments; zones; deck bars; shape keys;
  - a preview of the entered tendon layout on the last computed outline (drawing only, no engineering numbers);
  - last-run utilisation for the girders of that type.
  - **Save** goes through `POST /values/batch`: one decision under the person's name, Input-user, proposed and accepted by the same person, one revision with history. New table rows are added as records; records are never deleted (switch a strand off).
  - **Save and run** reruns the chain and opens Design checks.
- **End-to-end check:** 4 bottom bonded strands switched off on the SB02 copy, then rerun → midspan φMu 14,002 → 12,858 kNm (−8.2 %, 4 / 48 strands) and ULS bending utilisation 0.98 → 1.07.
- **Tests:** `tests/app/test_girder_edit.py` 8/8, `tests/app/test_reader_app.py` 13/13.
- **Not yet:** the dashboard's hog calculator, Word / Excel exports and pile / bearing results views; editing on read-only copies.


## ADR-059 Dashboard exports, hog view and fuller pile results in the app (P9.4, 2026-11-06)

- **Status:** done (agent decision, reversible).
- **Hog.** `girder_design` results now carry `hog`: x (m) and the hog curve (mm, + up) at each reported time of the losses / camber analysis. The values were already computed; until now they were not saved.
- **Design tab.** Adds a hog chart for each girder and a table of hog at mid-length and maximum hog.
  - Hog values printed on the drawings (Direct rows whose path contains "hog") are listed beside it for comparison. The basis note says to check the drawing's load basis before comparing.
  - No acceptance verdict is given. H-11 stays open.
- **Exports step** (`app/export_files.py`, chain step `exports`) writes `workbook.xlsx` and `report.docx` from the description and the run outputs only. No value is computed.
  - Workbook tabs: Read me, Bridge data (every record with its tag and source, colour-coded), Needs Review (every Missing-Flagged row), Girder checks, one Hog sheet per girder, Bearings, Piles.
  - The Word report is a summary. The full calculation report stays `report.html`.
- **Analysis tab, pile table:** adds the SLS N min and SLS moment columns, plus a note on the governing resultant.
- **Dependency:** `python-docx` added to requirements.txt.
- **Tests:** `tests/app/test_exports.py` 8/8. The `tests/app` suite all passes (girder_edit 8, reader 13, report 9, server 27).
- **SB02-GEN check:** hog at transfer is 51 mm against 57 mm printed (DRG-0600, self-weight basis). The later times include the deck stages, so they do not compare directly with the printed table.

## ADR-060 SB01 (B12452) through the unchanged chain; influence-line cache bounded (P8.4b/c, 2026-11-07)

- **Status:** done (agent decision, reversible). Inputs come from the drawings; the missing inputs are the generic proposals D-1 (ADR-058), still PROPOSED.
- **Control line.** The straight bridge setout line from 0703, with chainage measured from end of superstructure A.
  - It is carried 10 m past the outermost printed points (Calculated, same line), so the skewed sills stay on the alignment.
  - The vertical profile is one parabola through printed RL1 at 4 / 16 / 28 m. The other five printed points fit within 1 mm (tested).
- **Bearings and piles.** Taken from the chained dimensions measured from the MC20 / MC30 SOP along the support lines (0300 / 0301 / 0200).
  - Self-check: every bearing-to-bearing length + 0.8 equals X1 = 33.441.
  - The support-line skew is computed against the chord (about 4.9°). The printed 5.433° is measured against MC20.
- **Deck.** One-way 3 % fall (SURVEY corrected). Two carriageways either side of the median MCI barrier, giving 4 + 5 = 9 lanes, the same as the 9 printed on 0101.
  - W2 / W3 taken at mid-length.
  - The median barrier weight comes from the detail B outline. Two of its heights are scaled, not dimensioned.
- **Haunch rows without a load** are reported as not applied (flagged), never assumed (loads.py).
- **Memory.** `Influence.line` cache bounded at 1.5 GB (oldest lines dropped; results unchanged).
  - Before the fix, SB01's actions step peaked at about 6 GB and was killed when another job ran at the same time.
- **Benchmark** (`projects/B12452/model/COMPARISON_REPORT.md`):

  | Result | Difference from report |
  |---|---|
  | Girder M* ULS | −6.5 % |
  | Girder M* SLS | −7.4 % |
  | Girder V* | +1.8 % |
  | φMu | −16.2 % (same query as SB02) |
  | Bearing N SLS | −8.3 % |
  | Pile N ULS | +4.8 / +7.6 % |
  | Pile N SLS | −15.0 / +9.8 % |
  | Pile M | about −44 % (placeholder soil) |

  The girder gaps are smaller than SB02's, which supports the reading that the report's critical girder is on SB01.
- **Queries for the owner:**
  - 01-06 / 01-07 X1 = 33,559 with the same bearing spacing.
  - B01-08 RL 9.324 is the same as B01-07.
  - Pile SLS on 0201 vs report 5-5.
- **Tests:** `tests/model/test_b12452_chain.py` 14/14.

## ADR-061 Bridge Studio: client-side application on generic case studies (2026-11-08)

- **Status:** done (agent decision, reversible). The owner requested it on 2026-11-08 (an interactive engineering application with no project identifiers).
- **Where it lives.** `studio/` is separate from the Flask app and the dashboard, which are unchanged. It is built to a single HTML page and published as a claude.ai artifact.
- **Engines are reused, not rewritten.**
  - DSG, DSG2, HOG and SECLIB are verbatim extractions from the original dashboard. Hog matches it to 1e-14.
  - The moving-load code is a port of `lane_effect` / `combine_lanes`. It matches the Python engine to 1e-13.
  - The new grillage solver uses 3 DOF per node with Cholesky, and is checked against beam theory, equilibrium and Maxwell reciprocity.
- **Dependency system.**
  - Every result stores a stamp of the input groups and upstream results it used.
  - Any change marks dependants "out of date" and greys their views. Exports leave stale sections out.
  - Order: analysis → combinations → design → piles.
- **Generic data.**
  - Four case studies with illustrative inputs. No bridge names, clients or project numbers (the output is scanned for them).
  - Losses-engine template values are listed on the page as illustrative.
- **Limits.**
  - Code coefficients are unverified.
  - Temperature and wind are not modelled.
  - Piles use a rigid cap with an illustrative eccentricity and lever arm, and no soil.
  - AI features are labelled experimental and can only propose changes.
- **Alternatives considered.** Adding to the Flask app: rejected, because it needs a server and the owner wants a shareable, self-running demonstration.

## ADR-062 Multi-span decks of simply supported girders: one description per span (2026-11-09)

- **Status:** done (agent decision, reversible).
- **Context.** SB42 (B12461) has two spans of simply supported Super-T girders on elastomeric bearings. The deck is continuous over the pier through a link slab with a debonding layer. The model is single-span: one span between the first and last support lines.
- **Decision.** Each span is its own description: `projects/B12461-S1` (A–P1) and `projects/B12461-S2` (P1–B), both built from one `values.py`.
  - Consequences for the engine: no change to the superstructure model.
  - Two shared-code fixes:
    - Earth pressure is skipped at a support of kind `pier`.
    - The traffic-surcharge cases are read from whatever `EPT*` cases exist, not from the hard-coded EPTA / EPTB (`combinations.py`, `mct.py`, `export_mct.py`).
- **Exact:** girder actions, for simply supported girders.
- **Not modelled:**
  - The link slab, and the deck continuity it gives over the pier.
  - The pier blade wall above the pile heads: its weight and stiffness.
  - Pier pile actions. They are completed outside the chain (`compare_report.py`): the sum of the two spans' pile actions plus the wall weight. For traffic this sum is an upper bound.
- **Alternatives considered.** Generalising the model to N spans touches geometry, builder, loads, traffic, design, substructure, MCT and the app. That is several sessions, with risk to the existing bridges. The per-span route is reversible once that work is done.

## ADR-063 Bridge Studio: crack-control class (AS 5100.5 Cl 8.6.2.1), staged cracked section, validation page (2026-11-09)

- **Status:** done (agent decision, reversible). Owner request: "add these results to the bridge studio … the full Super-T design option … choosing the class for crack control based on AS5100.5 Cl 8.6.2".
- **Crack control.** New design input (`ST.lim.cc`), ported from the original dashboard (`src/dsg8.js`, values supplied by the owner from AS 5100.5:2017, tagged unverified):
  - `u`: soffit tension ≤ 0.25√f'c, deemed controlled (default, the previous Studio rule);
  - `a`: Cl 8.6.2.1(a), tension ≤ 0.5√f'c, plus bonded steel spacing ≤ 200 mm near the tension face;
  - `b`: Cl 8.6.2.1(b), increment of tendon stress above soffit decompression ≤ 200 MPa (Table 8.6.2.1 for bonded tendons), plus the spacing check.
  - Exposure classification is recorded; B2/C1/C2/U prompt the permanent-effects tension input (Item (c)(ii)).
- **Staged cracked section** (`analysis.js crackInc`): girder-alone prestress and Mnc strains locked into the strips, tendon prestrain = effective stress / Ep, composite moment added with concrete tension cut off. Own Newton solve: `DSG.solveSLS` stops at 10 % of |M|, too loose for increments (engine left unchanged). Girder bars are not modelled. Test: decompression on a rectangle equals the transformed-section hand value within 0.5 % (`studio/tests/test_engines.js`).
- **Consequence.** Mdec (transformed section incl. tendons) sits slightly above the gross-section decompression used for the soffit stress column; stated on the page.
- **Design page:** station table and charts along the girder (Ms*, Mdec, soffit σ, Δσp, M*, φMu, Mcr, Muo, V*, shear utilisation).
- **Validation page:** SB01 and SB42 comparison numbers, anonymised (Benchmark A / B; no bridge, drawing, report or client identifiers), imported from the comparison reports, not computed in the browser.

## ADR-064 Studio detailing rules from the fact-checked prestress note (2026-11-10)

- **Status:** done (agent decision, reversible). Source: `docs/PRESTRESS_DESIGN_RULES.md`.
- **Debonding:** new rule selector `lim.debRule`, default TfNSW BTD 2011/06 Rev 1 (confirmed): ≤ 50 % of strands debonded at any section, and no debonded strand horizontally or vertically next to another (`debAdj`, unit-tested). The previous 25 % / 40 % rule stays as an option, labelled AASHTO-style.
- **Transfer compression:** `lim.cT` is now a choice: 0.6 f'cp (triangular) or 0.5 f'cp (rectangular), AS 5100.5 Cl 8.1.6.2 (verify).
- **Development length:** an information row flags stations where M* acts on strands shorter than Lp = 0.145 (σpu − 0.67 σpe) db ≥ 60 db (2 Lp if debonded, conservatively; σpu = fpb, an upper bound). φMu is not reduced: the flag asks for a hand check.
- **Consequence:** the illustrative strand patterns (from the original dashboard) fail the TfNSW adjacency rule (13 pairs) in all four case studies. This is reported, not hidden; the patterns are generic examples.

## ADR-065 Standards Agent as a separate project, merged later
- **Date:** 2026-11-13. **Status:** approved by the owner (direction given in chat).
- **Decision:** the clause-retrieval / design-basis agent is developed in its own claude.ai Project and repository (`standards-agent`), under the interface in `docs/STANDARDS_AGENT_CONTRACT.md`; it joins this repo as `standards_agent/` later, writing `standards/data/` entries at most `transcribed-unverified`.
- **Why:** different corpus (licensed standards, never in git), different licence risk, independent pace; the register format already fixes the join.
- **Consequence:** this repo adds a profile exporter and a Design-basis app tab at merge time; nothing changes now.

## ADR-066 Studio Moving loads page: AS 5100.2 lanes, influence lines, governing load positions (2026-11-16)
- **Status:** done in the Studio; the app version is backlog P9.7 (owner request 2026-11-13).
- **Decision:** `CORE.laneLayouts` (automatic sweep of standard design lanes, or engineer-defined lane offsets), `CORE.governingState` and `CORE.influenceLine` — JS ports of the platform's `traffic.py` `_lane_state` / `governing_state`. The envelope now runs over the chosen layouts, so manual lanes change the design results, as a MIDAS lane set does.
- **Verification:** `studio/tests/test_engines.js` (14/14): the governing state's loads re-applied to the influence surface reproduce the envelope to 1e-15; manual layouts keep only in-carriageway, non-overlapping lanes.
- **Consequence:** the Studio page is the UI reference for P9.7; the app will store layouts in the description (`loads.lane_layouts`).

## ADR-067 App Tier 2: Loads tab, Moving loads tab, materials / member transparency, per-girder design (2026-11-16)
- **Status:** done (owner request "start Tier 2 number 5 to 8").
- **P9.6 Loads tab:** every AS 5100.2 register action with its run state, the description records that feed it, and its factors with their standards status; the generated combination matrix read-only (factors are standards entries, never per-project edits).
- **P9.7 Moving loads tab:** `loads.lane_layouts` (optional table; rows replace the AS 5100.2 sweep, each row one lane set); the actions step writes `traffic.json` (`pdf2bim/model/traffic_states.py`): the governing lane layout, lane ranking and load positions behind every girder M / V and bearing envelope value, from `traffic.governing_state`, plus influence lines along the lane centres. `traffic.json` is a run output (about 8 MB on a 10-girder deck) and is not committed.
- **Item 7:** Needs review tab; Materials and Member properties cards on Sections & materials. The model step records properties and weight by member type; weight 0 = stiffness only (the deck weight is carried on the girder lines).
- **Item 8 per-girder design:** girders already point at a Super-T type (`members[].type_ref`); the batch save takes `copy_types` so the editor can copy a type under a new id and point chosen girders at it in one decision. No new data model.
- **Alternatives rejected:** storing strands on each member (duplicates the type record, breaks "one Super-T definition used everywhere"); editing load factors in the app.
- **Not done:** member pick in the 3D model view (the plan pick on the Moving loads tab covers girders and bearings); traffic states for headstocks and piles; the read-only online copy does not include `traffic.json`.

## ADR-068 Studio Tier 3: stages, hog, temperature, wind, bearings, bars, per-girder strands (2026-11-16)
- **Status:** done (owner request "do the Tier 3 category"). S-1…S-4 were committed earlier the same day (f3bfc89).
- **Stages, hog & temperature page:** stage table at mid-span (transfer, girder erected, wet deck on the bare girder, composite permanent, each SLS combination); hog and prestress with time from the losses engine; differential temperature as self-equilibrating stresses on the free composite section (`ANALYSIS.tempGrad`), simplified linear profile, inputs illustrative, not added to the SLS checks.
- **Vertical wind:** cases WVu / WVs (pressure over the deck plan, up and down enveloped) with ULS-W / SLS-W rows at factor 1.0 on separate ultimate and serviceability pressures; unverified. Transverse wind, braking, earthquake and restraint temperature stay platform-only: the Studio grillage has vertical degrees of freedom only, so "full AS 5100.2 combinations" (L-8) is not possible there.
- **Bearing actions page:** reactions per combination, SLS end rotation, thermal movement (`ANALYSIS.bearings`). A schedule only; no bearing capacity check.
- **Girder bars (M-5):** typed as `height:diameter x number`; included in ULS bending and drawn on the section.
- **Per-girder strands (M-4):** `p.gStr[girder index]` overrides the shared pattern for that girder in the design run, the editor and the report export.
- **Tests:** `studio/tests/test_engines.js` 22/22; browser check of all 14 tabs before and after a run.
- **Not done:** section-drawing zoom; generated live-load model page; own patterns in the AI assistant / optimiser (they act on the shared pattern).

## ADR-069 Studio parity with the BR13A dashboard, second pass (2026-11-16)
- **Status:** done (owner list of five gaps).
- **Construction stages:** editable stage inputs (ages, transfer strength, support position, construction live load) on the Stages page.
- **Properties page:** materials, girder definition (cross-section, section properties, a per-girder table) and member properties in one place. Cards are taken from the pages that own them (`U.pick`), so each has one definition.
- **Loads:** every AS 5100.2 action is listed; the twelve the vertical-load grillage cannot carry are greyed with the reason (HLP, pedestrian, braking, centrifugal, transverse wind, uniform and differential temperature, shrinkage / creep, earth pressure, earthquake, flood, collision).
- **Boundary conditions page:** bearing springs per girder end; piles with ground level, pile length and depth to fixity, drawn in elevation. The pile check still uses the fixity depth: soil springs along the pile stay in the platform.
- **Super-T design, point of interest:** pick girder, section and SLS combination; staged stress diagram through the section (Super-T alone, composite increment, total) against the limits; the Check limits card is repeated on the design page.
- **Added the same day:** ULS strain and force diagrams at the point of interest (`st.uls` from `DSG.ulsBend`: neutral axis, stress block, steel layers with strain, stress and force, lever arm).
- **Not done:** cracked-section stage; shear and torsion detail at the point; stage list with user-added stages (the four stages are fixed, their inputs editable).

## ADR-070 Studio: vibration modes and equivalent-static earthquake (2026-11-16)
- **Status:** done in the Studio (owner request). Provisional engineering method: a first estimate, not a design check.
- **Modes:** `CORE.nodalMass` (girder + deck by tributary width + SDL, divided by g, lumped on the vertical freedoms) and `CORE.modes` (subspace iteration with the existing factorised stiffness). Vertical bending and torsion modes of the deck only: the grillage has no horizontal freedoms.
- **Earthquake:** `ANALYSIS.quake`: the superstructure as one mass per direction on the abutment pile groups; pile stiffness 12 EI / Lf³ (fixed head, fixed at the depth of fixity); longitudinal on one abutment, transverse on both; Sa = kp Z Ch(T) / Rf with Ch(T) the platform's rule on `AS1170.4:spectral_shape:Ch` (code-extracted, unverified); 100 % + 30 % directions; pile moment H Lf / 2 against the pile N-M curve at the permanent axial load.
- **Inputs** `p.eq` (Z 0.08, kp 1.0, site Ce, Rf 1.0) are illustrative and tagged so; Rf 1.0 = elastic, so no ductility is assumed.
- **Not included:** substructure and soil mass, soil springs, bearing flexibility, vertical earthquake, multi-mode combination, earth pressure under earthquake, piers of multi-span bridges (flagged on the page). The platform's response spectrum analysis (`pdf2bim/model/earthquake.py`) covers these.
- **Tests:** `studio/tests/test_engines.js` 28/28: first mode within 3 % of the simply supported beam formula and 81 % mass participation; mass-orthogonality and K φ = ω² M φ to 1e-16; period, force and spectral-shape formulas.

## ADR-071 Studio: grillage turned into a full 3D frame; horizontal loads; response spectrum earthquake (2026-11-17)
- **Status:** done in the Studio (owner request, "route 2"). Provisional engineering method; not a design check.
- **Model:** six freedoms per node (`CORE.ND = 6`: w, rX, rY, uX, uY, rZ). The grillage block is unchanged; an in-plane block (EA, EIz) and deck shear diagonals (EA = G t d³ / 2ab) are added. Bearings are 3D springs by type (fixed / free / elastomeric; transverse guide on the centre girder or on all). Abutment sill beams and piles are members; soil is horizontal springs ks × D × length below ground and a toe spring. Piers of multi-span bridges stay on rigid ground (flagged).
- **Regression gate:** with the substructure switched off (`SUB=0 node tests/regress_dump.js`) all 33,516 case × response values equal the old three-freedom grillage to 4.6e-11. With the substructure on, girder moments change by up to 1.9 % of peak and bearing reactions redistribute by about 5–6 %.
- **Loads added:** braking, centrifugal, transverse wind (traffic / no traffic), uniform temperature. Combination factors are the platform inventory's, unverified.
- **Dynamics:** `CORE.modesF` (frame modes, lumped mass from `CORE.frameMass` incl. sill beams and piles) and `ANALYSIS.rsa`: Sa = kp Z Ch(T) / Rf per mode, CQC at 5 % damping, 12 modes. Cases `EQx`, `EQy`; combinations `ULS-EQx`, `ULS-EQy` (permanent × 1.0, 100 % + 30 %). The single-mass estimate of ADR-070 stays on the page as a hand check.
- **Known limits:** 12 modes capture about 73 % (along) and 78 % (across) of the mass on Case Study 01, below the usual 90 %; the page says so. No vertical earthquake, earth pressure, soil mass or soil non-linearity. Soil stiffness ks is an illustrative input. CQC results are unsigned, so the earthquake envelope is ± the combined value.
- **Alternatives considered:** (1) hand horizontal distribution outside the solver: no interaction with the piles; (3) send everything to the platform model: not available inside the single-file Studio.
- **Tests:** `studio/tests/test_engines.js` 47/47, `studio/tests/test_core.js` 12/12 (updated to six freedoms).

## ADR-072 Platform prestress checks: transfer stresses, TfNSW debonding, development length (2026-11-17)
- **Status:** done (Tier 1 item 1). Provisional method; every limit `transcribed-unverified` (Standard - verify).
- **What:** `pdf2bim/design/prestress_checks.py`, run inside `checks_along` (key `prestress` of each girder in `girder_checks.json`) and printed in `girder_checks.md`.
  - Transfer: girder-alone stresses of the losses analysis. Compression ≤ k f'cp, k = 0.5 (uniform) to 0.6 (triangular), interpolated on the face-stress ratio (interpretation, flagged in the register). Tension against 0.25 √f'cp and, labelled separately, 0.5 √f'cp (bonded steel within 200 mm of the tension face).
  - Debonding: TfNSW BTD 2011/06 (≤ 50 % per section, no horizontally / vertically adjacent debonded strands), applied when `project.client` is TfNSW or a former NSW road authority. "Adjacent" = next grid position (smallest pitch in the pattern).
  - Development length: Lp = 0.145 (fpb − 0.67 σpe) db ≥ 60 db, ×2 for debonded strands. ULS stations where a strand inside its development length is counted at full capacity are flagged (capacity overstated). Not reduced.
- **Register:** four new entries generated by `standards/extract_from_code.py` (`transcribed_prestress()`); new authority file `standards/data/TfNSW.json`; the accessor now loads every data file not starting with `_`.
- **Alternatives:** AASHTO-style 25 % / 40 % debonding (Studio) not ported; reduced φMu inside Lp (bilinear stress) not done: flagging first, reduction needs the clause text.
- **Findings for the owner:** B12452 transfer compression u = 1.09 (bottom 25.2 MPa at midspan region, f'cp 40). SB42 42-S1-05: platform transfer compression about 20.5–21.8 MPa vs the report's 19.3 MPa (limit 24 = 0.6 f'cp); report tension 3.15 MPa (limit 3.16 = 0.5 √40) vs platform about 1.0 MPa. The report's transfer basis (support positions, losses at transfer) is unknown.
- **Tests:** `tests/design/test_prestress_checks.py` 13/13; `tests/standards/test_standards.py` 30/30; `tools/girder_checks.py` run on B12452 (both girders) end to end.

## ADR-087 Independent FEA engines as cross-checks only (2026-11-23)
- **Decision (owner approved 2026-11-23):** add three items to the work queue.
  - PyNite: an independent cross-check of the grillage solver in the tests.
  - OpenSeesPy: reference runs for earthquake, nonlinear and staged checks.
  - XC: watch only.
- **Why:** the solver is verified against closed forms, but not against a second, widely used engine.
- **Licences, checked 2026-11-23:**
  - PyNite: MIT.
  - OpenSees: free for internal and noncommercial use; incorporating it in a product for commercial distribution needs a UC Office of Technology Licensing licence.
  - XC: GPL-3.
  - Consequence: none of them is bundled in the product. They stay as test or development dependencies.
- **Not picked:** CalculiX, code_aster, MYSTRAN, FEniCSx, OOFEM, Kratos, Frame3DD. They are solid / shell or general frameworks, or GPL frame solvers that duplicate PyNite.
- **Source:** LinkedIn post by Xuan Hung Le listing ten open-source FEA engines.
- **Done 2026-11-23 (PyNite):**
  - `tests/verification/test_pynite_crosscheck.py` passes 6/6.
  - The BR13A superstructure grillage agrees with PyNite to within 0.01 %: displacements to about 1e-5 relative, reactions to 0.004 kN.
  - Finding: PyNite joins members at collinear nodes by default. The converter switches this off; with it on, results differed by 60 %.
  - 2026-11-23: integrated BR13A model added (links, piles, soil springs): agreement within 0.05 % (test 8/8). Natural frequencies added: the first 6 agree to 0.001 Hz with the same rotary-inertia convention (9/9). Rotational (integral) link springs converted; rigid arms sized from their length (fixed stiff arms ill-conditioned PyNite: 7 % on the radial integral model); BR13A integrated now within 0.01 %, radial integral model within 0.05 %.
- **Done 2026-12-15 (OpenSeesPy, stage 1):** `tests/verification/opensees_model.py` + `tests/verification/test_opensees_crosscheck.py`, 16/16.
  - Kept a test / development dependency (`requirements-dev.txt`), never imported by anything under `pdf2bim/`, per the licence above.
  - The conversion needs no axis remapping (OpenSees is coordinate-system agnostic, so our x, y, z with Z up go across as they are; PyNite is Y-up and needs a rotation). Joint offsets go in the transformation (`-jntOffset`) and link shear points in `twoNodeLink -shearDist`, so for the Euler model nothing is faked: the BR13A superstructure grillage agrees to **1.2e-10 m on 18.6 mm (6e-9 relative)** and the bearing reactions to below 0.0001 kN, against PyNite's 1e-5 relative with its sized rigid arms.
  - **First independent check of the solver's shear terms.** PyNite is Euler-Bernoulli, so Asy / Asz had never been checked against a second engine. `ElasticTimoshenkoBeam` reproduces the closed forms exactly (Asz pairs with Iy, Asy with Iz) and the BR13A grillage **as built** - 185 of 514 beams shear-flexible, offsets carried by explicit arms - agrees to 1.8e-5 relative (0.02 kN on a 951 kN bearing). Shear combined with rigid end offsets is also checked, on a unit cantilever, to 2.5e-6.
  - **Finding (OpenSees limitation, pinned by a test):** `ElasticTimoshenkoBeam` ignores the rigid-arm kinematics of `-jntOffset`. It shortens the element but drops the arm, so a cantilever with axial offsets returns the short-span deflection with no arm-rotation term (-4.764e-02 against the correct -5.858e-02). `elasticBeamColumn` honours it exactly. `opensees_model.build` therefore refuses `timoshenko=True` with `offset_mode='jnt'` on a model that has offsets, and `offset_mode='arms'` builds explicit stiff arms instead. A test asserts the refusal so a later session does not "fix" the converter into the wrong answer.
  - Our solver was right in every disagreement found so far. The two failures during development were an error in the test's own hand-derived closed form (the moment a rigid arm transfers was left out), which both engines contradicted together.
  - **Stage 2 done 2026-12-15** (24/24): the integrated BR13A model - 696 beams, 8 bearing links with a real length (0.175 - 0.202 m) and their shear springs at mid-height, sills, piles, 148 soil / rock spring nodes. The links go across as `twoNodeLink` with `-shearDist`, the springs as `zeroLength` to a fixed twin, so nothing is faked here either: Euler displacements agree to **1.3e-10 m on 18.2 mm**, pile toe reactions and all 148 spring forces to below 0.0001 kN, and the as-built model with shear on 343 beams to 4.9e-7 m and 0.0036 kN. A global equilibrium check (applied + toe reactions + spring forces = 0 in the OpenSees model) is part of the test; it caught a sign error in the converter's own spring-force reader, which showed as a residual of exactly twice the applied horizontal load.
  - **Stage 3a done 2026-12-15** (32/32): modes and the mass conventions.
    - **Our torsional rotary inertia is the physical one, now against a closed form and a second engine.** On a fixed-free shaft with J = 0.0008 and polar Iy + Iz = 0.054 the first torsional frequency is 6.877 Hz with the polar inertia and 56.500 Hz with J. Ours gives 6.879; OpenSees gives 56.515 and has nothing near 6.877. The mass's polar inertia is rho (Iy + Iz) - J is a stiffness property - so the solver is right and OpenSees' default is not. The PyNite cross-check reached the same conclusion; this is the first time it has been held against a closed form.
    - **Finding (OpenSees limitation, pinned):** OpenSees' consistent mass is not consistent with `-jntOffset`. OpenSees against itself on one model, the only difference being how the same offsets are carried: 7.955 Hz with `-jntOffset` against 11.151 Hz with explicit arms. Our solver gives identical frequencies with and without a rigid offset when both end sections are restrained, which is what a rigid arm at a fully restrained end must do, and the statics of both engines agree it does. So `frequencies()` defaults to `offset_mode='arms'`.
    - **With both conventions made to agree** (J = Iy + Iz in a copy, offsets as arms) the first 6 natural frequencies agree to **7.9e-6 on the BR13A superstructure grillage and 6.0e-5 on the integrated model**. The solver's consistent mass, Hermite bending terms, offset kinematics, assembly and eigensolver are therefore independently verified. The 3 - 12 % spread seen before the conventions were aligned was entirely those two conventions, not an error in either engine.
  - Remaining:
    - stage 3b: the response spectrum itself, and the mass-idealisation question. Stage 3a settles the rotary-inertia convention but **not** lumped-at-nodes against consistent-at-centroids, which is what the platform and MIDAS differ on (up to 24 % on girder earthquake moments, BR13A MIDAS run 2026-10-28g). That needs the RSA compared under both idealisations in both engines, and it remains the open item behind the platform's kept choice.

## ADR-086 Radial-member geometry for SB43 (proposed, 2026-11-20)
- **Why:** the SB43 survey (`projects/B12468/extraction/SURVEY.md`, ADR-085 stage 4a) shows 91 planks fanned radially off MCH0. The control line runs along the curved abutments, so the span is across it. The geometry schema (members as offsets between two straight support lines along the control line) cannot describe this.
- **Proposal (PROVISIONAL default, reversible):**
  - Add an optional per-member setout: `members[].setout` with chainage on the control line, bearing, distance to end A, distance to end B and the end levels. This is exactly Table 1 of sheet 0605.
  - A support line becomes the polyline through its member ends.
  - The builder and substructure place sill nodes, deck-end lines and backfill springs along that polyline.
  - The existing straight-line path is unchanged for every other bridge.
- **Traffic:** the SB41 / SB42 carriageways that cross the planks are lanes defined by their own control lines (MCR0, MC90, MC80). This is a stage after the geometry.
- **Status:** proposed, not implemented. Inputs so far: `plank_supports.json` (Table 1, Direct, self-checked).
- **2026-11-23 — scope found; owner decision needed:**
  - The model builder is chainage / offset based throughout. Levels, deck edges, cross-girder lines and node stations all come from the control line (27 places), so a transverse-span deck is an architecture change, about 3–5 sessions.
  - The MCH0 alignment is not in the drawing set, so the plank setout cannot be placed in MGA even once the code exists.
  - Paused pending the owner's choice (NEXT_SESSION B).
- **2026-11-23 — owner: "build it, alignment later".**
  - **Stage 4b-1 done (geometry).**
    - New member fields: `setout_ch`, `setout_bearing`, `setout_to_A`, `setout_to_B`, `level_A`, `level_B`.
    - When every member has `setout_ch`, `build_geometry` uses `_radial`:
      - ends and bearings come from the setout point;
      - supports are the polylines through the member ends, named by the description's two supports;
      - the deck strip is half the normal distance to each neighbouring chord. Shortcut: an edge member mirrors its inner side.
    - tests/geometry/test_radial.py 7/7, against closed forms on an R 180 arc: radial lines through the centre, end arcs at R ± d, chord spacing, strip = r tan Δθ / 2.
    - test_geometry 38/38 unchanged.
  - **Stage 4b-2 done (radial grillage).**
    - `pdf2bim/model/radial.py`, called by `build_superstructure` when `geo["radial"]`.
    - Each plank is one line with nodes at its ends, at its bearings, and at n equal stations (the same n on every plank).
    - Plank members: composite section, 5/6 A shear area.
    - Slab strips join facing stations of neighbouring planks; the strip width is the mean of the two planks' tributary lengths.
    - Deck-end dummies at the ends; cross girders on the bearing lines (or dummies when no cross girder is given).
    - Node level = `level_A/B` (plank soffit, per the SB43 setout detail) + plank depth (+ topping with the deck-top reference).
    - Bearings are ground links in plank axes.
    - tests/model/test_radial_model.py 6/6 on a synthetic 7-plank fan:
      - topology;
      - levels;
      - self weight = reactions;
      - middle plank carries its own weight within 10 %;
      - strip wider at end A;
      - PyNite agrees within 0.01 %.
    - Regression: test_builder 20/20, test_plank_model 14/14.
  - **Stage 4b-3 done (substructure on curved supports).**
    - `substructure._support_curve` gives the plan curve of each support:
      - straight lines unchanged;
      - polyline supports use the arc length u along the member-end polyline and v square to the local segment.
    - Piles, bearings, sill nodes and backfill springs use it. Spring axes are square to the local headstock segment.
    - Bug fixed on the way: a bearing projecting exactly onto a pile station lost its sill node (KeyError). Labels at equal u are now all kept (straight supports too).
    - test_radial_model 9/9: integrated self weight = reactions; sill nodes on the polyline; integral links; one spring per sill node, square to the local segment.
    - Regression: substructure 39/39, continuous 12/12, plank model 14/14, horizontal 22/22.
  - **Stage 4b-4 done (all load cases on the radial model).**
    - Radial builder: deck-edge lines (the edge member's chord moved out by half its deck strip, dummy members, slab strips to the member), so area loads up to the deck edge land on nodes.
    - `loads.deck_end_lines`: for a radial deck the deck ends along the control line are those edge lines. It now also returns the chainage near each one (callers updated).
    - `horizontal`: earth pressure along the support curve (`_support_curve`), with the normal per sill node. A radial deck needs `backfill.retained_height` (no road RL at a polyline setout).
    - `wind`: for a radial deck, node shares = plan area (tributary along the member × strip), scaled so the totals are w × the deck length along the control line. The deck width across it is the node offset range.
    - Traffic, thermal, earthquake and the combinations run unchanged.
    - test_radial_model 12/12: combined actions with every term; wind totals exact.
    - Regression: wind 14/14, loads 25/25, horizontal 22/22, combinations 35/35, continuous actions 19/19.
  - **Stage 4b-5 done (plank design on the radial model).**
    - `plank_checks` runs on radial planks unchanged, both RC and prestressed. The losses analysis uses the plank chord.
    - test_radial_model 14/14 (+2).
    - `tools/girder_checks.py` ran end to end on the synthetic radial deck: 7 planks. The utilisation pattern is symmetric, highest at the two edge planks. These numbers mean nothing for a real bridge (BR13A loads on a 7-plank test fan).
  - **Next:**
    - 4b-3: the substructure along polyline supports;
    - then the SB43 description, once the MCH0 alignment is supplied.

## ADR-085 Plank decks: scope and stages (plan, 2026-11-20)
- **Why:** queue item A3 (no owner input first). The only plank bridge in the sets is SB43 (B12468): 700 deep side-by-side planks set radially on MCH0, 19 m span, **integral portal frame** with abutments B and C (rotationally fixed), deck 200–700 mm varying, abutment soil stiffness to PD6694-1 (thermal ratcheting); report table 4-34 (plank ULS M* 2,285 / φMu 2,630 kNm, SLS steel stress increment 89 / 160 MPa, longitudinal shear 1,933 / 2,024 kPa, V* 478 / 1,268 kN, T* 103 kNm) and 4-35 (deck slab). The planks are designed as cracked reinforced / partially prestressed members (steel stress increment), not as Super-T.
- **Stages (each tested and checkpointed):**
  1. Sections: plank library shapes (solid / voided, `superstructure.plank_types`, schema fields already in `PLANK`), composite with the deck overlay; properties and torsion as P2 (finite-difference J).
  2. Model: side-by-side plank grillage (one longitudinal member per plank, transverse members from the overlay and the plank-to-plank connection, Hambly / BD 2011 conventions as `grillage_modelling_reference.md`); support either on bearings (simply supported, existing builder path) or **integral** (rigid plank-to-headstock connection, abutment as a frame member with horizontal soil springs).
  3. Design: plank flexure (RC and prestressed), SLS steel stress increment / crack control, shear and torsion, interface (longitudinal) shear, deck slab; reuses `pdf2bim/design` where the AS 5100.5 clause is the same.
  4. SB43: survey → values → description → chain → comparison against tables 4-34 / 4-35.
- **Owner inputs for SB43 (stage 4 only):** the integral abutment soil stiffness (PD6694-1 K* from the geotechnical report — not in the set): without it SB43 runs only as an indicative bound (pinned / fixed) or is flagged. Stages 1–3 need no input.
- **Status:** stage 1 started 2026-11-20: `pdf2bim/sections/plank.py` `plank_section` (solid / voided plank, overlay composite, J by finite differences); tests/sections/test_plank.py 6/6 against closed forms. Stage 1b (same day): `build_sections` builds plank lines from `superstructure.plank_types` (plank alone + composite with the deck strip; prismatic, no solid ends; material row "Planks"); test 7/7. Stage 2a (same day): the builder and thermal cases take plank lines — one longitudinal member per plank at its centreline (no web lines or rigid arms), transverse slab strips between planks, bearings as the Super-T path (simply supported); thermal gradient integrated over the plank outline. **Shortcuts (Model, to refine):** plank shear area 5/6 A (rectangle); transverse members are the topping slab only (the plank-to-plank key / transverse stressing stiffness not added); voids ignored in the gradient strains. tests/model/test_plank_model.py 4/4 (synthetic BR13A deck switched to 1200 × 700 planks: no web lines, self weight = reactions, Asz, combined actions run). Stage 2b (same day): **integral abutments** — a support with `kind` "integral abutment" connects every plank to the headstock with a link fixed in all six directions (role "integral"; bearing restraint inputs ignored there) and adds one horizontal backfill spring per sill node, square to the support line, k = `supports[].abutment_spring` (new field, kN/m per m, owner / geotechnical input such as PD6694-1 K*) × the node's tributary sill length, to a fixed ground node; without it the build is refused (Missing). **Shortcuts:** link rotations held by the kfix number (kNm/rad); springs linear in both directions (no passive-only / ratcheting); applied at the sill (no separate abutment wall member). tests/model/test_plank_model.py 10/10 (+6: refused without the stiffness, links and springs placed, self weight = reactions, plank end moment 2,307 vs 657 kNm on bearings, TU+ resisted by the backfill, stiffer backfill → more force). Stage 3a (same day): `pdf2bim/design/plank_design.py` — RC planks: section = plank outline less voids + topping strip, bars from `plank_types[].bars` (y from the plank soffit; a bar above the plank top is a topping / deck bar, so integral-support hogging steel is entered there, no new field); at every plank element end ULS sagging φMu (`uls_bend`), ULS hogging φMu (same routine on the upside-down section) and SLS cracked bar stress against Table 8.6.2.1 (`crack_limits`; RC: increment = stress). Prestressed planks refused (stage 3b). tests/design/test_plank_design.py 7/7 against closed forms (Mu = As fsy (d − a/2) sag and hog, φ from kuo, cracked σs = n M (d − x) / Icr); test_plank_model 11/11 (checks run on the synthetic deck — its utilisations > 1 mean nothing: BR13A's 30 m span on 700 planks). Stage 3b (same day): plank shear / torsion by the general method (`shear.shear`, inputs `girder_shear.shear_inputs`) at every plank element end with the governing |V*| ULS row and its concurrent T*, M*, N*; fitments `plank_types[].fitments`, covers / aggregate / tie legs from `design.girder_options` as the Super-T; geometry `shear_geometry` — rectangle of the plank width over plank + topping, bv the narrowest plank strip, Ao = 0.9 Aoh (Assumed, as the Super-T solid ends, ADR-039; shortcut: voids ignored in Ao / Acp). Interface shear: elastic shear flow V* Q / (I b) at the plank top, **demand only — the interface shear capacity clause is not in the standards data (Missing - Flagged; owner to point to the AS 5100.5 clause)**. tests: test_plank_design 9/9 (+ shear geometry, interface shear flow closed form), test_plank_model 12/12. Stage 3c-1 (same day): `tools/girder_checks.py` runs `plank_checks` on plank lines (per-plank table: sag / hog M* and u, SLS bar stress, V* / T* and shear u, interface τ*; summary row; "interface shear capacity: Missing - Flagged"); plank rows also carry the Super-T keys the app / reports read (`t`, `conf`, `sag.uB / uS`, `hog.uB / uS`, `shear.u`; `sag.okMin` None = minimum strength not checked, shown "n/a" in the app's station table). Run on the synthetic plank deck (BR13A + PK1): 4 planks, 78 s; app export `girder_rows` reads it; test_server 34/34. Stage 3c-2 (same day): **prestressed planks** — `hog_inputs` builds the losses / camber analysis for a plank line (`plank_types` fields; section A, yb, I from P2; drying perimeter = outline, after the topping less the plank top — shortcut: void surfaces not counted; concrete row "Planks"); new plank fields `jacking_ratio`, `age_at_transfer`, `age_deck_cast` (as the Super-T). `plank_checks` with a strand pattern: at each plank element end the Section with each bonded strand at its effective stress (debond lengths, development-length caps as the Super-T) and `girder_sls.staged` for sagging and hogging (Mnc = SLS DLc factor × simple-span plank + wet topping moment of the losses analysis; Ms from the SLS envelope without DLc; Mdec / Mal, cracking moment, minimum strength, ULS bending); shear with the strands' decompression prestrain. **Shortcuts:** N* = 0 with the moments, no free strains (gradient, differential shrinkage). tests: test_plank_model 14/14 (more strands → higher Mdec, φMu above the RC plank's, minimum strength checked), test_plank_design 9/9; regression test_prestress_inputs 12/12, test_prestress 13/13, test_girder_sls 11/11, test_girder_checks 8/8; girder_checks tool run on the prestressed synthetic deck. Stage 4a (same day): SB43 survey (`projects/B12468/extraction/SURVEY.md`) and Table 1 plank supports (`plank_supports.py` → `plank_supports.json`, 91 rows, Direct, self-checked). Findings: the deck is a portal roof carrying the SB41 / SB42 carriageways across radially fanned planks (geometry gap → ADR-086); strand count conflict 24 (label) vs 22 (section); jacking ratio, ages, design lanes and the backfill k* missing. Next: stage 4b (ADR-086 geometry).

## ADR-084 Heavy load platform from the cover sheet (2026-11-20)
- **Owner rule:** the cover sheet (sheet 0101 / 000101 / 202001) summarises the design loads; when it shows HLP loading, the bridge is designed for it and the platform applies it, at the positions of its diagram.
- **Engine:** new field `loads.hlp_positions` (table: name, offset from the control line, range ±m); `traffic_envelope` / `governing_state` run one platform at every listed position (each inside a carriageway, else refused); empty = the centre of each carriageway ±the vehicle range (unchanged). HLP rows are in the combined actions and girder checks of every bridge with HLP400 on (ULS 1.5, SLS 1.0, no braking: `AS5100.2:load_factor:HLP`).
- **Bridges checked against their cover sheets:**
  - B12459 SB41 WB (0101 diagram): three positions ±1000 — middle of the left half, the dash-dot line (W1 / W2 break), middle of the right half ('=' dimensions) → Calculated rows −13.319 / −8.525 / −3.763 m at the widest station (was: carriageway centre only); traffic_models HLP400 source now 0101.
  - B12460 SB41 EB, B12461 SB42 (0101 diagram): one position ±1000 on the lane line between the two travel lanes, the report's "centreline of the carriageway" → the default; unchanged.
  - B12453 SB02 (000101 diagram): ℄ HLP400 2500 left of MCD0 ±1000 = the carriageway centre (−6.0 .. 1.0) → the default; unchanged. Concurrent SM1600: "No" (report), as recorded.
  - BR13A (202001 cover): "HLP 400 ... one vehicle per carriageway ... HLP400 at centreline of carriageway", ±1000 → **HLP400 added (D-49, proposed, AI)**; concurrent traffic with it not stated on the cover (report not in the set): HLP alone, owner query.
  - **B12452 SB01 (000101 diagram): HLP on the TL1/TL2 and TL2/TL3 lane lines of each carriageway (SH TL TL TL SH) and on the "℄ of bridge deck for HLP 400" (rev E), ±1000. The travel-lane widths are dimensioned nowhere in the set (cover, 0701 section 1, RPT-000001 table 2-7 points back to the cover): `custom.hlp_lane_lines` Missing - Flagged, owner query (road design lane widths); the platform keeps each carriageway centre ±1 m.**
  - B12626: HLP400 already Direct from DRG-109001 design criteria; positions not re-checked (drawing set not in this session).
- **Tests:** test_traffic 29/29 (+4: a row at the centre equals the default, an added position envelopes the first, the governing state reproduces the value, a position outside every carriageway refused); test_concurrent 17/17 (HLP states on BR13A); combinations, builder, loads, horizontal, thermal, wind, earthquake, modes, substructure, design (flexure, shear, SLS, prestress, stations, girder checks, benchmark), app server / report pass; test_mct 21/22 (the known dashboard-parser failure).

## ADR-083 Bridge Studio: HLP400 heavy load platform (2026-11-19)
- **Decision (owner request "add HLP load like SM1600"):** the Studio's moving-load engine gains the HLP400 platform as a traffic case, ported from the platform engine (`pdf2bim/model/traffic.py` `_platform_scan` / `platform_effect`): 16 axle lines × 250 kN on 4 wheels (−2.0 / −1.1 / 1.1 / 2.0 m), DLA 0.1, about the carriageway centre shifted ±1.0 m in 0.1 m steps, every position along the span (also partly off it); optional half M1600 in the standard lanes outside the 2-lane strip it occupies, ranked with 0.8 / 0.4 (`p.hlpHalf`, default yes, the platform's `HLP400_with_half_M1600`). Load factors from `AS5100.2:load_factor:HLP` (ULS 1.5, SLS 1.0); no braking / centrifugal with it (platform rule); the wind-with-traffic row (j) takes it at 1.0 as the other traffic. Studio spans are simply supported, so the continuous central-gap variants are not needed. Moving-loads page: HLP selectable, governing platform position (`CORE.hlpState`, reproduces the envelope exactly) drawn on the plan; Live-load page: platform drawing and its combinations, always shown with an on / off switch and a regenerate-combinations button (owner could not find it while the case was off by default; v23).
- **Values:** the HLP400 data in `studio/src/core.js` must equal the standards entry `AS5100.2:traffic:HLP400` (checked by `studio/tests/test_core.js`); unverified coefficients, as M1600.
- **Tests:** `studio/tests/test_core.js` 18/18 — HLP data equal the standards entry; `hlpEffect` equals Python `platform_effect` on the synthetic influence lines (alone and with half M1600) to 6e-14; Case 01 HLP envelope positive in every girder; governing state reproduces the envelope; generated combinations (ULS 1.5, SLS 1.0, no braking). `test_engines.js` 53/53. Headless: HLP case on → analysis, Moving loads and Live-load pages render, no page errors. Published Studio v22.

## ADR-082 Continuous spans, stage 1: join the per-span models (2026-11-19)
- **Decision:** `pdf2bim/model/continuous.py` `join(sups, tol=0.005, tie=False)` joins the per-span models of ADR-062 (each span still described and built on its own, `build_superstructure` or `build_integrated`) into one model. Span k is renumbered by k × 1,000,000; a node of span k that coincides (5 mm) with a node of an EARLIER span is merged into it (never within a span); a member or bearing link of span k with the same end nodes as one already placed is dropped (the shared pier headstock, piles and bearings are built by both span descriptions); a shared node's soil spring counts once. Bearing records keep span-prefixed ids (`S2:…`) and point to the kept link. `tie=True` adds a stiff "continuity" member (100 × the stiffest girder member) per girder line from span k's `end_B` node to span k+1's `end_A` node, for two bearing rows with a cast-in-place diaphragm.
- **Plan (stages):** 1 join (this ADR); 2 construction staging — girder, deck and SDL-before-continuity on the simply supported span models, later loads (SDL after continuity, traffic, thermal, creep / shrinkage restraint) on the joined model, combined in `combined_actions`; 3 hogging design over the pier (deck reinforcement and stress bars, from the description) in `girder_checks`; 4 SB41 WB comparison re-run against the report's hogging rows.
- **Stage 2a (same day):** `join` also returns the joined `supports` (a shared pier kept once, by its first sill node) and keeps one bearing record per shared bearing (later spans' keys in `alias`), so `ResponseSet` builds on the joined model unchanged; dropped shared members leave `members` too. `from_spans(J, RSJ, [(k, RS_k, v_k)])` carries results solved on the simply supported span models (loads before continuity) onto the joined response set: names translated (girders by id offset, bearings / headstock / piles through the aliases and the kept members), shared pier responses added, an untranslatable name refused. Staging (which loads act before continuity) is a description input not yet read — the provisional default for the next stage is self weight (girders + deck) simply supported, everything after continuous, flagged for the owner.
- **Stage 2b (same day):** `continuous.primitives(spans, J, std)` and `continuous.combined_actions(...)` build the P3c primitives on the joined model and run the same `generate` / `combine` as a single span. DLc = self weight on the simply supported spans (`from_spans`; staging provisional, logged as `analysis.continuity_stage`, author AI); SDLp / SDLs, earth pressure, surcharge, braking, centrifugal and wind generated per span and remapped onto the joined nodes; thermal imposed strains remapped onto the joined beams (restraint moments of the continuous structure included); traffic = one `traffic_envelope` over the whole joined deck with the first span's carriageway and lanes (the existing influence surface works on the joined model unchanged).
- **Limits (stage 2b, shortcuts in the code):** braking is each span's own (whole-deck braking length not formed); HLP central-gap variants not tried; earthquake not combined (RSA on the joined masses not built); carriageway of span 1 used along the whole deck (SB41 WB tapers); not yet wired into `tools/combined_actions.py` / `girder_checks` (stage 3).
- **SB41 WB, full traffic grid (indicative, scratch run, 15 min):** 41B-S1-09 ULS M* sag 14,966 kNm (simply supported run 16,941; report 17,320), hog −11,255 kNm (report 14,521, −22 %), V* 2,166 kN (report 2,122). The report's continuous sagging above ours and hogging above ours point at its staging / creep redistribution basis — owner query when the staging input is read.
- **Stage 3 (2026-11-19):** the chain takes several descriptions: `tools/combined_actions.py S1.json S2.json …` and `tools/girder_checks.py S1.json S2.json …` join the spans (one description = unchanged single-span path). Bearings are keyed `S1:…`; the pile-resultant table prints "—" without an earthquake case; each span's girders are checked with that span's description and gradient profiles against the joined envelopes; the girder summary gains a hogging M*/φMu column. `projects/B12459/compare_report.py RUN` (one run) writes `model/COMPARISON_REPORT_CONTINUOUS.md`.
- **SB41 WB continuous run (26 min, full traffic grid):** 41B-S1-09 ULS sag 14,966 (report 17,320, −13.6 %), hog 11,255 (report 14,521, −22.5 %), V* 2,166 (+2.1 %); SLS soffit tension 4.78 MPa (simply supported run 9.72; report 3.06). **Hogging over the pier fails by 3.4–7.6 (S1) / 4.3–89 (S2) because the hogging φMu is the girder section's alone (≈ −1,100 to −1,400 kNm): the deck reinforcement and stress bars over the pier are not in the section — stage 4, inputs Missing - Flagged until read from the drawings.** Not a finding about the bridge.
- **Stage 4a (2026-11-19): staging read from the drawings.** SB41 WB 0575 (continuity sequence, Direct): "GIRDERS TO BE STRESSED AT PIER PRIOR TO POURING DECK OVERLAY" / "DECK OVERLAY SLAB TO BE CAST AFTER STRESSING CT STRESS BARS" → `custom.continuity_staging = "girder"`: girder self weight on the simply supported spans, the deck share of the girder members and all other self weight on the joined model (`continuous.STAGINGS`; no input → "self_weight", provisional and flagged). The builder now records each girder member's girder-alone weight (`w_girder` on the beam). `girder_checks` takes Mnc from the staged self weight of the joined model on continuous runs (the losses analysis's simple-span Mnc on single spans, unchanged). Stress bars recorded Direct from 0575 section 2 / notes: `custom.stress_bars` — 6 × Ø56 VSL CT per girder, 6,300 long, rows 300 / 600 / 900 below the girder top, ±160 from the girder CL, residual force after lock-off ≤ 1,480 kN, jacking ≤ 0.75 UTS; **ultimate tensile strength not on the drawings (Missing - Flagged).**
- **Stage 4b (2026-11-19): hogging over the pier.** Read from the drawings: 0850 SB41 WB deck plan — over pier 1, 113 bundles at 150 across the deck of DA36 1-N32 NF + DA35 1-N32 FF + DA16 2-N32 EF (10,000 long): 2 × N32 per 150 on each face; typical deck DA14 / DA15 N16-150 each face (the SB42-based `deck_bars` rows agree). Recorded `custom.pier_deck_bars` (Calculated: cover 45 + N16 transverse = 61, layering at the pier not read) and `custom.stress_bar_uts` (Missing - Flagged). `girder_checks` on continuous runs: (1) at the girder end over the stress-bar support, `pier_hog_uls` — section at the end station with the strands at their decompression prestrain, the pier deck bars and the stress bars as rigid-plastic tendons at a force F each; reported: φMu without bars, φMu at the lock-off force (1,480 kN), and the force each bar must develop at ULS (bisection) — compared with the UTS once supplied; M* at the model node on the bearing (not the free 100 mm end stub). (2) open stations include the typical deck bars everywhere and DA16 within 5 m of the pier (continuous runs only; single-span results unchanged — `station_section` still has no deck bars, a gap for single spans too, recorded). φ with compression N* = φ_compression (conservative shortcut in `pier_hog_uls`).
- **SB41 WB full continuous run (stage 4b):** hogging over P1 u 0.65–1.01 with the bars at lock-off (no bar force required for M* ≤ φMu with the deck bars alone at most girders; φ falls with kuo when the bars are added, so u at lock-off can exceed u without them); 41B-S1-09 φMu 15,052 (report 14,698, +2.4 %); span 2 open stations 3.5–10 m from the pier u up to 1.89: the DA35 / DA36 N32 extents (bar schedule) not read — query. End over the support found by the nearer bearing chainage (skewed pier: the bearing chainages differ by metres across the deck).
- **Stage 5 (2026-11-19): earthquake and whole-bridge horizontal forces on the joined model.** Earthquake: `earthquake_rsa` on the joined model (masses as ADR-046 with every span's SDLp; the longitudinal direction from abutment A to abutment B; the span descriptions' `loads.earthquake` must agree, else refused) — EQX / EQY now combined, nothing left in not_combined. Braking (`loads.braking_force`, "on the bridge") and centrifugal (one M1600) are whole-bridge forces: the largest span value once, spread evenly over every span's deck-line nodes (stage 2b applied each span's own force, i.e. twice on SB41 WB).
- **DA35 / DA36 extent (0852 sections 6 / 7, Direct):** they are cranked bars inside the pier integral stitch (shown lapping just past the stitch), so beyond the stitch the top steel is the typical N16 + the 10 m DA16 only — what the open stations already use. The span-2 hogging u up to 1.89 at 3.5–10 m from the pier is therefore not a missing-bar artefact. Breakdown at 41B-S2-01, 5.5 m from the pier (coarse traffic): DLc +185, SDL −608, TGN −1,260, M1600 min −2,403 kNm (ULS −7,136); the positive gradient gives +2,521 there. Owner query: the report's hogging envelope 3–10 m into span 2 (thermal restraint at ULS / cracked stiffness basis?).
- **Stage 6 (2026-11-19): the app runs continuous bridges.** A span description lists its bridge's spans in `custom.continuous_spans` (project ids in span order, tag Model; B12459-S1 / S2); `app/server.py` `_spans` passes every span's description to the actions and design steps, so either span project's run holds the joined results. Geometry, sections, model view and MIDAS export stay per span. `pdf2bim/model/mct.py`: no documented `project.base_point` → true survey coordinates (E0 = N0 = 0, header says so) instead of failing (B12459 had none: its app chain never passed the MIDAS step).
- **Stage 7 (2026-11-20): HLP central-gap variants on the joined deck.** `continuous.primitives` passes every span's supports to `traffic_envelope`, so a bridge with more than two supports runs the HLP400 two-group variants (`AS5100.2:traffic:HLP400` continuous_split: 2 groups, gap 6–15 m in 1 m steps). Test: on SB41 WB the variants give at least the one-train value at every girder moment and more hogging at some. Full SB41 WB run: girder envelopes change by at most 19 kNm (SLS hogging of 41B-S1-04 / S2-04, +0.3 %, now from an HLP row); ULS unchanged — HLP400 does not govern SB41 WB.
- **SB41 WB 41B-S1-09 over P1 (coarse traffic):** M* −12,339; φMu −15,060 with the deck bars alone, −15,227 with the bars at lock-off (report φMu 14,698: +2.5 %); t = 0.9 hogging u 0.90 (was 4.19 without deck bars).
- **Limits (stage 1):** a pier member discretised differently by the two descriptions would not be recognised as shared (partial overlap); not seen on SB41 WB. On SB41 WB the girder ends are modelled 100 mm past the single pier bearing (ADR-062 Model tag), so the joined girder lines carry 100 mm stubs over the pier. Nothing in the chain uses `join` yet.
- **Tests:** tests/model/test_continuous_actions.py 7/7 (stage 2b, coarse traffic grid: no term missing, joined SDL reactions = the two spans' SDL exactly, DLc = the carried-over span results, SDL / traffic hog over the pier, gradient restraint moments, ULS envelope sags and hogs); test_traffic, test_combinations unchanged and passing; tests/model/test_continuous.py 12/12 (stage 2a: span self weight carried onto the joined set — pier bearings equal the two spans' sum exactly, girder values unchanged; 41B-S1-09 self-weight M max 3,957 kNm simply supported vs 2,461 continuous). Stage 1: — two 10 m spans joined at a coincident node give 3/8, 10/8, 3/8 wL and wL²/8 over the support (exact); tied across a 0.6 m gap the two pier bearings carry 10/8 wL within 3 %; untied they carry wL; SB41 WB integrated models: 9 pier bearings become one set, joined self-weight total = sum of the span models less the duplicated pier substructure (3,431 kN) exactly, pier bearings 10,692 kN continuous vs 9,180 kN simply supported (+16.5 %).

## ADR-081 Alignment views in the Studio from platform geometry (2026-11-19)
- **Decision:** the platform's `geometry.json` now carries `alignment.samples` (control line over the bridge ± 5 m, 201 points: ch, E, N, bearing, design RL) and `alignment.crossfall` (the description's rows). The Studio tab "Alignment (platform)" reads that file in the browser (not stored with the case, not uploaded) and draws: G-1 plan in MGA (north up, grid, control line, deck edges, support lines, girder chords and ends, bearings with coordinates on hover, zoom); G-2 vertical profile with supports and mean grade, and the design surface across the deck at each support with girder positions; G-4 support and bearing set-out tables and the alignment checks. Every number is the platform's; the Studio computes nothing but the crossfall drawing.
- **G-4 (same day):** the tab also reads `model_view.json`: supports found as connected sill members, named by the nearest geometry support, drawn as elevations along the support line (sill axis RL, bearing seats, each pile head to toe with its RL).
- **Rule kept:** alignment and substructure are platform features; the Studio shows them, it does not model them.
- **Tests:** test_geometry 38/38 (new: samples cover the supports ± 5 m and lie on the arc — point spacing equals the chord of the chainage step within 0.2 mm); Studio test_core 12/12; Playwright with SB41 EB span 4 (P3 → B, curved MC90, skewed B end) — plan, profile, both crossfall sections and tables drawn, no page errors. `projects/BR13A/geometry/BR13A.geometry.json` regenerated (it predated the current description).

## ADR-080 Studio: ULS combinations as the platform; negative temperature gradient (2026-11-19)
- **Decision:** Generate now builds ULS (b) traffic (1.8, with braking / centrifugal) with thermal companions at 1.0 and wind at the with-traffic speed (0 / 1) in every combination, (j) wind with traffic + traffic at 1.0, and (k) each thermal state at 1.25 — as `combinations.generate`. Wind with traffic = the ultimate transverse wind case scaled to a new input `windT35` (kN/m, illustrative 3.2); wind on vehicles not modelled. A thermal state is uniform temperature with ONE gradient (positive or negative). New case "Temperature, differential (negative gradient)" (TEMPN, on) with its own profile inputs (`dTneg`, `dTnegD`, illustrative −10 °C over 300 mm); its stresses are added to SLS rows like the positive one. Defaults gain SLS-1+Tn and SLS-Tn.
- **Limits:** gradient stresses have no ULS action effect on simply supported spans (not added at ULS); still not in the crack-control increment.
- **Tests:** Studio test_engines 53/53 (new: ULS rows with one gradient at a time, wind-with-traffic factor 0.5 for 3 / 6 kN/m, (j) and (k) rows), test_core 12/12; Playwright: TEMPN on / off changes SLS-Tn at mid-span by exactly its gradient stresses (+0.657 / −0.555 / +1.570 MPa); generated set 54 combinations, design runs, no page errors.

## ADR-079 Studio: per-girder strand patterns in the optimiser and the AI assistant (2026-11-19)
- **Decision:** the strand-count search works on one chosen pattern (shared, or a girder's own) and checks only the girders that use it; "Use this layout" writes back to that pattern. The sensitivity run and every evaluation now give each girder its own pattern (before, the optimiser evaluated all girders with the shared pattern — a bug once own patterns existed). AI assistant: new tools `get_strand_patterns` (all patterns, who uses each) and `propose_strand_change` (strands on / off or debond lengths in one pattern; a proposal the engineer applies). Fixed: "default pattern" on the shared pattern assigned to a function call (runtime error).
- **Tests:** Studio test_engines 52/52, test_core 12/12; Playwright: G1 own pattern searched (1 girder checked, applied to G1 only, shared unchanged); AI tools: patterns listed (shared used by G1, G2, G4–G6; G3 own), proposal switches off 2 strands of G3 only (48 → 46), unknown pattern refused; no page errors.

## ADR-078 Studio: temperature gradient in the service checks; SLS combinations as the platform (2026-11-18)
- **Decision:** the case "Temperature, differential (gradient)" (TEMP) is on by default; its combination factor travels with each combination (`combine` → `tg`) and the design adds factor × the self-equilibrating gradient stresses (`tempGrad`: girder bottom / top, deck top) to every SLS row (simply supported spans: no secondary moments). Design results now depend on the thermal inputs (stamp group `thermal`).
- **Combinations:** "Generate" now builds SLS as the platform (`combinations.generate`, AS 5100.2 Cl 23.4): each transient group (traffic one model at a time with braking / centrifugal; temperature = uniform + gradient; serviceability wind) leads at 1.0 with every subset of the others at k1 0.7 / k2 0.5 (`AS5100.2:combination:sls_companion`, unverified) — 21 SLS rows for the default cases. Defaults gain SLS-1+T and SLS-T. ULS unchanged (thermal / wind companions with traffic in ULS not added: Studio difference to the platform, recorded).
- **Limits:** positive gradient profile only (one sign at a time via the input); crack-control increment and the cracked panel use the moments only (gradient stresses not in `crackInc`).
- **Tests:** Studio test_engines 52/52 (SLS companion rows), test_core 12/12; Playwright: TEMP on / off changes SLS-T stresses at mid-span by exactly the gradient (−1.313 / +1.110 / −3.139 MPa) and SLS-1+T by 0.7 × (−0.919 MPa); no page errors.

## ADR-077 Studio design tab complete: cracked section, shear / torsion detail, added construction stages (2026-11-18)
- **Owner decision (2026-11-18):** "comprehensive final product — all of the design tab matters".
- **Cracked-section stage** (point of interest): `ANALYSIS.crackInc` now returns the stress state at Ms* (concrete profile with tension cut off, neutral axis, per strand layer the stress at decompression and at Ms*); the card shows decompression moment, cracked / uncracked state, strand increments against the Table 8.6.2.1 limit.
- **Shear and torsion detail** (point of interest): every step of `DSG2.shear` (bv, dv, Teq, εx, θv, kv, Vuc, Vus, Vu.max, Tcr, Tus, longitudinal force) and the V–M interaction curve (`DSG2.vm`) with the design point. Design point = separate ULS envelopes of V*, T*, M* (conservative).
- **Added construction stages** (`p.stageLoads`: name, day applied, day removed or 0 = stays, kN/m per girder): load events in the losses engine's time-step method (`hog_engine` `p.extra`; the engine switches to it whenever events exist — the age-adjusted method has no event list); stage-table rows in day order with earlier loads in place (w L²/8 on the girder line); loads that stay join the grillage SDL case (so service and ULS include them, on the composite section).
- **Limits (provisional):** staying loads placed before the deck is composite act on the composite section in the grillage combinations (their girder-alone effect is in the losses, hog and stage table only); the method switch changes the hog by a few per cent.
- **Tests:** Studio test_engines 51/51 (added: zero load changes nothing, staying vs removed load on the hog, method switch, cracked state has no concrete tension and a neutral axis inside the section), test_core 12/12; Playwright: added stage raises SDL at mid-span 820 → 1,155 kNm and lowers the long-term hog 72.5 → 67.2 mm; cracked and shear cards render without page errors.

## ADR-076 Moving-load states for headstocks and piles; online copy carries traffic and loads (2026-11-18)
- **Decision:** `traffic_states.export` also selects each headstock's sill My (element ends along the sill) and each pile's head axial force N, through the same `governing_state` rebuild as girders and bearings. Substructure nodes carry only u (along the support line), so their plan position takes (ch, o) from straight-line fits of the support's bearings u → ch, o (skew included). Moving loads tab: quantities "Headstock moment My" and "Pile-head axial force", member groups "headstock X" / "piles X", a diamond marks the point on the plan; switching quantity opens on its largest value. `app/export_static.py` now saves `traffic.json` and the Loads tab data (`/loads`).
- **Tests:** test_traffic 27/27 (two new: every substructure state equals its envelope value, gap 1.5e-11; plan positions on the support line, BR13A skewed); app build clean; Playwright on B12626 Moving loads (pile A-01 1,521 kN; headstock B 894 kN·m; no page errors); static export 169 files.

## ADR-075 Member pick in the app's 3D model view (2026-11-18)
- **Decision:** `model_view.json` beams carry the member id and [E, A, Iy, Iz, J, w] (4 significant figures); clicking a member in Model 3D (a click, not a drag) highlights it and lists its nodes, length, properties and the vertical displacement of its ends under the SW / SDL case shown. Read-only; Iy as the solver / MIDAS local axis.
- **Tests:** app tests 72/72 (exports 8, girder edit 11, reader app 13, report 9, server 31); `npm run build` (tsc + esbuild) clean; Playwright pick on B12626 (Member 410 midgap, properties shown, no page errors). Older runs' `model_view.json` lack the new fields: the pick then shows nodes and length only.

## ADR-074 Strand placement cover check (2026-11-18)
- **Decision:** `prestress_checks._cover`: clear cover from each strand surface to the nearest face of the open girder outline (midspan) ≥ max(1.5 × maximum aggregate, 2 db, 40 mm), standards entry `AS5100.5:cover:placement_tendons` (transcribed-unverified). Aggregate missing → checked without that term and flagged. Studio: the "cover to the lowest strands" requirement is max(durability input `lim.cover`, the same placement rule) to the soffit.
- **Status:** PROVISIONAL (40 mm minimum not confirmed; durability cover Cl 4.14.3 not checked by the platform).
- **Effect:** SB42: least clear cover 52 mm (60 − db/2) vs 40 required; it passes for any aggregate up to 34 mm.
- **Tests:** test_prestress_checks 19/19 (4 cover tests); standards 30/30 (101 entries); test_girder_checks 8/8, test_girder_flexure 8/8, test_benchmark 4/4; Studio 47/47 + 12/12, headless run without page errors.

## ADR-073 Strand capacity reduced inside the development length (2026-11-18)
- **Decision:** ULS bending caps each strand's stress inside its development length: σpe up to the transmission length from the bonded start, rising linearly to fpb at Lp (2 Lp for debonded strands), fpb beyond. Platform: `prestress_checks.strand_stress_cap`, applied as the tendon's `fpb` in `girder_design.checks_along` (`n_dev_capped` per station). Studio: the same cap in `analysis.js` design().
- **Status:** PROVISIONAL. Linear-rise form as commonly applied with AS 5100.5 Cl 13.3.2.2 / AS 3600; the clause wording is not yet checked against the licensed edition (register entry stays transcribed-unverified). Supersedes ADR-072's "flag only".
- **Effect:** Studio example girder: φMu at 4.67 m 13,519 → 12,561 kNm (−7 %), at the end 4,829 → 2,522. Mid-span values (the benchmarks) unchanged.
- **Tests:** test_prestress_checks 15/15 (two cap tests added); test_girder_checks 8/8, test_girder_flexure 8/8, test_girder_sls 11/11, test_girder_shear 5/5, test_benchmark 4/4, standards 30/30; Studio test_engines 47/47, test_core 12/12, headless run of the published build with no page errors.

## ADR-091 Agent team: roles are defined by what each agent may not decide (2026-12-17)

- **Decision (provisional, target architecture):** the end state is a small team of agents — project manager, extractor, design engineer, independent checker, drafter, estimator, query keeper — recorded in `docs/AGENT_TEAM_ARCHITECTURE.md` (P9). Each role is specified by its **forbidden actions** as much as its duties: no agent states an engineering number (the deterministic engine computes every one), no agent accepts an assumption (the human engineer does, on the record), and the checker works from the description alone without sight of the designer's reasoning.
- **Why:** the owner's vision is a design office rather than a single program. The engineering value of a team is division of labour and independent checking, not additional judgement — and judgement is exactly what an AI agent may not supply here. Writing the prohibitions into the role definitions is what keeps a team of agents auditable instead of merely fluent.
- **Sequencing:** P9 follows P8.3. A team over an untrustworthy design engine produces confident wrong answers faster than one agent does. First build is **two** agents (design engineer + independent checker) on one bridge, because that alone tests the thesis; the manager and query keeper come last, since the dashboard and the Query Register already do coordination.
- **Cost:** quantities are computable from the model today; **rates are not in the platform and will not be invented.** They become an owner-supplied, versioned, tagged data file, like the standards data. Cost then chooses among designs that already pass every check; a candidate that is cheaper because a check was relaxed is a defect (ADR-090 rule 4).
- **Status:** PROVISIONAL, not started. Blocking items: a trustworthy feasible set (P8.3, itself behind the open benchmark gaps), verified standards content, rate data, Revit drawing conventions.
- **Already in place that makes it auditable:** run records, input hashes and the Query Register (P5) — every number can be traced to its source, so the team can be audited rather than trusted.

## ADR-090 Design engine and optimisation: the example bridges are validation data, not training data (2026-12-17)

- **Decision (provisional, pending owner acceptance of the plan):** the platform moves from checking a design to producing one along the staged plan in `docs/P8_DESIGN_ENGINE_PLAN.md` (P8.1 catalogue → P8.2 constraints → P8.3 forward design engine → P8.4 rule extraction → P8.5 optimisation). The eight worked bridges are the **validation set**. No engineering number is ever derived by fitting to the design reports.
- **Why:** the owner's restated goal (ROADMAP Objective, 2026-12-17) is a platform that designs to the code and optimises. "Learning from the examples" has one safe meaning here — extracting candidate *rules* that are traceable, approved through the Query Register, and used only to order or seed a search — and one unsafe meaning, fitting to report values, which would make the platform agree with the reports by construction and prove nothing.
- **Rules of the stage, binding:** (1) a candidate rule enters as Proposed and needs owner approval before it can influence any deliverable; (2) a rule never replaces a code check, it only chooses what to try first; (3) rule accuracy is reported leave-one-out (derive from seven bridges, predict the eighth), never on the bridges it came from; (4) an optimiser result that passes only because a check was relaxed is a defect, and the tests assert against it; (5) nothing is called code-compliant while the 63 standards entries remain unverified.
- **Consequence:** the benchmark gap-closure plan (dashboard `actions`) is on the critical path to P8.3, not a side task — a check with an open gap cannot serve as an acceptance criterion for a design engine built on it.
- **Status:** PROVISIONAL. P8.1 (the decision catalogue) needs no owner input and may start; P8.5 cannot start until the owner states the optimisation objective and the hard constraints.
- **Evidence / scope:** eight bridges, seven of them Super-T, spans 11.87 to 33.44 m, 4 to 91 lines, one project and one design office — recorded as a real limit on how far any extracted rule generalises.

> **Numbering note (2026-12-21).** ADR-090 and ADR-091 were each used twice: on 2026-12-17 for the design-engine and agent-team decisions, and again on 2026-12-21 for the barrier load case and the engineer-load-basis measurement. The 21 December entries are the ones referred to throughout the 21 December work and sit lower in this file. The numbers are left as issued rather than renumbered, because two sessions' text and several commit messages already cite them; read ADR-090 / ADR-091 in a 21 December context as the barrier switch and the engineer load basis.

## ADR-105 P8.2 stage 1: the constraint model, built so it cannot overstate what is known (2026-12-25)

- **Decision (AI, reversible, no engineering number produced):** P8.2 is started and its first stage is in — `pdf2bim/design/constraints.py`, a declarative model of **what bounds each design decision**, with `tools/constraint_report.py` writing the report the plan asks for (`docs/CONSTRAINT_MODEL.md`) and `tests/design/test_constraints.py` **20/20** behind it.
- **Three kinds of bound, and the distinction is the design.**
  - `clause` — a code rule, held as the **id of an existing `standards/data` entry** and nothing else. A clause bound carries **no value of its own** (the `Bound` record has no value field at all); value and status come from the accessor at resolve time. So gate 1 shows through rather than being baked in when the declaration was written.
  - `library` — what products exist. The platform has no product catalogue, so this is **observed** from the example descriptions and labelled `observed-not-a-catalogue`: a record of what one design office built on eight bridges, never the available range. A design engine may use it to stay inside what has demonstrably been built; it may not conclude from it that another size does not exist.
  - `geometry` — read from the description. An absent field resolves `absent`, which is a finding for the design engine, not a default to fill in.
- **What the report says today, and it is the honest headline:** 15 decisions have a declared bound, binding to **14 distinct code entries, of which 0 are verified**. So **no decision is bounded by a verified clause**, and `feasible()` returns `compliant = None` for every decision with the reason attached. That is gate 1 made visible instead of assumed.
- **`feasible()` returns a verdict, never a boolean.** A caller that reads "no failure found" as "compliant" is the failure mode this guards against (ADR-009), so `compliant` is `None` while any binding clause is unverified, and the reason names how many and at what status.
- **A bug the tests caught on the day, worth recording because it is the module's own failure mode in miniature.** For a decision with **no** clause bound at all — surfacing thickness, member type, haunch, bearings — the first version reported "every binding clause is verified", which is true and useless: there were none. It now reports that no code clause binds the decision and that this is **a gap in the constraint model, not a pass**. "Nothing failed" must never read as "verified" anywhere in this module.
- **Decisions with no declared bound are listed, not omitted** (`UNBOUNDED`, each with its reason): substructure (needs the geotechnical report, A13, and AS 5100.3 data the platform does not hold at all), materials, deck geometry (road design and the brief) and durability (exposure classification and cover, the same reason k4 is Missing - Flagged on every bridge). The tests require every catalogue decision to be bounded or named here, so a decision cannot gain or lose its bounds unnoticed when P8.1's catalogue changes — checked against the catalogue's own 91 decisions, both directions.
- **What P8.2 stage 1 deliberately does NOT do:** it evaluates no candidate design (the checks in `pdf2bim/design/` do that, and a second opinion here with no test behind it would be worse than none); it invents no clause number, limit or product size; and it declares nothing feasible.
- **Status:** stage 1 of P8.2. The plan notes P8.2 needs "small owner input: which clauses bound which choice" — the declarations here are the platform's reading and are open to his correction; none of them is a clause value, so none can be wrong in the dangerous direction. P8.3 stays gated.
- **Evidence:** `tests/design/test_constraints.py` 20/20 (new, registered in `tools/run_suite.py`); `docs/CONSTRAINT_MODEL.md` (generated); `tools/decision_catalogue.py` and its 91-decision catalogue unchanged.

## ADR-104 A14: the exhaustive combined bound — the unknown inputs cannot reach the drawing's hog even all at once; A14 leaves our side (2026-12-25)

- **Decision (AI, bounding only, nothing adopted):** A14 is **finished on the platform's side**. What remains is the creep and shrinkage MODEL — AS 5100.5 against the designer's own calculation for steam-cured girders — which is a standard-and-definition question and not an input the platform can bound. A14 moves from *ours to run* to *needs the designer*.
- **Why ADR-097 was not yet enough.** It varied each unknown **alone** and found the 90-day hog band 94.2 to 112.3 mm against drawing 109201 Table 1's 60 mm, concluding the inputs cannot account for the difference. One-at-a-time variation cannot support that conclusion on its own: it says nothing about the unknowns acting **together**. `tools/hog_sensitivity.py --stack` now runs the **exhaustive product** — every combination of age at transfer (1 / 2 / 3 d), age at deck cast (100 / 180 d), k4 (0.50 / 0.60 / 0.65 / 0.70), Tav (15 / 20 / 25 °C), chi (0.7 / 0.8 / 0.9) and the creep method itself (detailed / simplified): **432 runs per girder**, 864 in all.

| Girder | Baseline 90-day hog | Single-input band (ADR-097) | **Exhaustive combined bound** | Closest any combination gets to 60 mm |
|---|---|---|---|---|
| SG-03 | 106.5 mm (+77.5 %) | 94.2 – 112.3 mm | **84.6 – 112.3 mm** | **84.6 mm, +41.0 %** |
| SG-01 | 106.5 mm (+77.5 %) | 94.2 – 112.3 mm | **84.6 – 112.3 mm** | **84.6 mm, +41.0 %** |

- **The result, and it is a stronger statement than ADR-097's.** **No combination of the unknowns reaches 60 mm.** With every one of them pushed to its most favourable value simultaneously — transfer at 3 days, deck at 100 days, k4 0.50, Tav 25 °C, chi 0.9, simplified creep method — the 90-day hog is still **84.6 mm, +41.0 %** above the drawing. So the difference is not an input problem, and that is now shown rather than inferred.
- **The inputs are NOT independent, which is exactly why this had to be run and not reasoned.** Stacking buys 9.6 mm beyond the best single-input value (94.2 → 84.6 mm), and the minimising combination carries **chi = 0.9 with the simplified method**, where chi acts on the curvature; under the detailed method chi does nothing at all (ADR-097, `test_loss_chi` 8/8). A greedy stack of each input's own best value would have been a guess about monotonicity and separability that the creep integration gives no grounds for.
- **The like-for-like guard is kept and still matters.** Drawing 109201's hog is **girder self weight only**, so the combined grid admits only deck ages **after** 90 days. Admitting 28 or 60 days reaches 67.1 mm and would have made the bound look nearly closed — for a reason that is a change of quantity, not of input, because the deck is then already on the girder.
- **Nothing adopted:** these are what-if runs. No description is changed; age at transfer, age at deck cast, k4, Tav and chi all stay **Missing - Flagged** at their D-1 values; standards entries remain code-extracted-unverified. The platform's reported hog is unchanged at 106.5 mm.
- **What goes to the designer:** his 60 mm at 90 days is 41 % below anything the platform can produce on his drawing's own basis with every unknown in his favour. The question is which creep and shrinkage model his figure was computed on, and whether it is AS 5100.5 at all.
- **Evidence:** `tools/hog_sensitivity.py --stack projects/B12626/B12626.bridge.0.2.json SG-03 SG-01` (864 runs, full output in `docs/A14_HOG_BAND.md`); `tests/design/test_hog_stack_bound.py` **15/15** (new, registered in `tools/run_suite.py`) — pins that the combined patch applies every input and not just the first, that it is order-independent and non-mutating, that the deck-age guard drops ages the single-input range does contain, and that the grid is the full 432-combination product; ADR-097 and `tests/design/test_loss_chi.py` 8/8 unchanged.

## ADR-114 The owner's three remaining items closed on the carried conservative reading — as a queue, not as engineering (2026-12-27)

- **Owner instruction, 2026-12-27:** *"Do yours after that close all of mine at assume conservative approach and
  close and move on."* Done. **The distinction ADR-110 drew is kept exactly:** these are closed as a **queue**, so
  that nothing is waiting on an answer that is not coming, and **not one of them is closed as engineering**. No
  value is accepted, no clause is assumed, no description is written, no comparison row is changed, and
  `tools/query_register.py` still refuses AI acceptance. In each case the conservative reading is **the one the
  platform already carries**, which is why closing cost nothing and changed no number.
- **Read this before reading the three.** Closing an item removes a question from the queue. It does **not** build
  what the question was blocking, and on two of the three the conservative reading is *the limitation standing
  permanently* rather than anything being unblocked. A reader who takes "closed" to mean "resolved" will get all
  three wrong.

### T17 — P8.3's acceptance test: HELD, and P8.3 stays unbuilt

- The test reads *the engineers' own design must land inside the feasible set on each Super-T bridge*. ADR-110
  broke it: on two of the five bridges the engineers' own girders fail a platform check — **SB41 EB 41A-S3-04
  transfer compression u = 1.07** on drawing 0700's own f'cp 35, and **SB42 42-S1-05 SLS soffit tension 7.13
  against the 3.16 MPa limit**, unexplained.
- Two options were recorded on 2026-12-26: (a) accept the engineers' design as feasible **except** on the named
  checks, or (b) **hold P8.3** until gate 1 and those two checks resolve.
- **The conservative reading is (b), and it is taken.** (a) relaxes the benchmark so that designs failing a
  platform check are admitted into the feasible set, and *relaxing a check to make a benchmark pass is the one
  thing the design engine must never do* — ADR-090 already calls cheaper-because-a-check-was-relaxed a defect.
  Between holding a stage and weakening a check, holding is the only conservative direction there is.
- **Consequence, stated plainly: this closure does not unblock P8.3 — it confirms P8.3 is blocked.** The queue
  item is closed; the stage is not started; **P9.4, the design engineer, stays gated behind it**. An AI did not
  restate the acceptance test, which was never its to restate. If P8.3 is to be built, the owner restates the
  test, and reopening this is one sentence from him.

### T6 — gate 1, the licensed AS 5100 folder: CLOSED AS PERMANENTLY UNANSWERED, and the limitation becomes load-bearing

- No licensed copy has been supplied, and **no conservative default substitutes for a verified clause** — a
  substituted factor would be exactly the invented value ADR-001 forbids. There is no reading of this item that
  closes it as engineering, so the conservative closure is to **stop asking and carry the consequence in full**.
- **What is now a standing statement rather than a pending question:** every one of the shipped standards entries
  is `code-extracted-unverified`; not one is approved, not one is checked, and not one names an authorised
  source. Therefore **the platform makes no compliance claim about any of the five bridges, and none about any
  decision the P8.2 constraint model binds** (15 decisions, 14 code entries, zero verified). Every output keeps
  **preliminary — not for construction**, and that label is load-bearing on all five bridges, not a formality.
- **Made mechanical in the same session, so it cannot quietly stop being true:** four assertions added to
  `tests/standards/test_standards.py` (**34 passed**) pin that no shipped entry is approved or checked, that none
  carries an authorised source, and that any result using one is `UNVERIFIED`. The day a licensed copy arrives and
  an entry is reviewed **by a person**, those assertions are what will have to be revisited — deliberately.
- Reopening is also one sentence: the path to the PDFs.

### T18 — A13, the geotechnical report: CLOSED on the approved assumption, every pile moment still flagged

- The owner already approved assumed soil spring values on **2026-12-17**, flagged, as a data request rather than
  a blocker. The conservative reading is that approval unchanged: the springs stay **D-1 placeholders**, every
  pile moment in the set stays **Missing — Flagged**, and the **−44 to −53 %** pile-moment differences against
  drawing 0201 table 1 **are not carried as a platform gap and are not attributed to the model** — they sit
  outside comparison until real spring values exist. Nothing is adopted and no row moves.
- **Not closed:** `docs/QUERY_LETTER_2026-12-26.md` is written and **unsent**. The six designer queries
  (T5 per-pile at the pier, Q5 the sill length and section, Q6 which SLS value governs, Q4b the soffit stress
  table) remain closed-unanswered under ADR-110 and **every one reopens the moment the designer answers**. Q6
  alone decides whether SB01 has a residual gap at all. Closing T18 does not send the letter.

### What this leaves

- **Nothing is now waiting on the owner.** The queue is clear and, as on 26 December, **the engineering is not**:
  two checks still do not pass, gate 1 is still open and now permanently load-bearing, six queries are closed
  unanswered, and §6's design gate is met on **no bridge in this set**. A green suite says nothing about any of
  that, and no test failure corresponds to either failing check.
- **Status:** accepted as a queue closure on the owner's instruction. **Not** an engineering resolution of
  anything, and every item above reopens on one sentence from him.

## ADR-113 P9.0: the agent harness, and §7's two open items answered conservatively (2026-12-27)

- **Decision (AI, provisional and reversible), on the owner's instruction of 2026-12-27** — *"do yours… then close
  all of mine at assume conservative approach"*. P9.0 is built, and the two open items §7 of
  `docs/P9_AGENT_IMPLEMENTATION_PLAN.md` put to the owner are taken at their conservative reading rather than left
  blocking. **Both are settings, not engineering values**, which is why they can be taken this way at all: neither
  touches a load, a capacity, a clause or a comparison row.
- **§7 item 1, the per-run compute ceiling — 600 s, and deliberately too small for an envelope.** A single SB42
  envelope is tens of minutes. The conservative reading is the one that will **not** admit one: an unattended run
  cannot start an envelope by itself, and a run that passes the ceiling is stopped at its next tool call and
  recorded as stopped. Raising it is per run and explicit. The expensive direction is the one that needs a person.
- **§7 item 2, the branch policy — a scratch branch per run, deleted after it, never pushed.** The conservative
  reading over one shared agent branch, and the one T15 already used in practice
  (`scratch/seeded-defect-adr096`, deleted). Plan §2 row 5 is why: two parallel sessions on one branch produced
  two ADR-090s and two ADR-091s, and a citation by number resolved to two different decisions. A per-run branch
  that never outlives its run cannot collide in the record.
- **What P9.0 is, and §4's acceptance test.** `pdf2bim/agents/harness.py`: a **role** is a tool allowlist, a
  forbidden-output contract and a required artefact; a **run** is the only way a role calls anything. §4 asks that
  *a role attempting a forbidden tool fails, and the attempt is recorded* — both halves are pinned on a tool that
  really exists in the repository (`tools/girder_checks.py`).
- **Four things are enforced in code rather than left to the agent's good behaviour:**
  1. **The allowlist is a whitelist.** An unnamed tool is refused, so a role gains no reach when a new tool lands
     in the repository. The attempt is recorded **before** the refusal is raised — a refusal nobody can see
     afterwards is not evidence.
  2. **Acceptance is unreachable, not merely refused** (§5 item 2). `schema/accept_decision.py` already refuses an
     AI (ADR-005); here no role may even **name** it, `Role` refusing such an allowlist at construction. There is
     therefore no run in which the attempt could be made, which is the difference §5 item 2 asks for.
  3. **The ceiling stops a run** rather than letting it spend, tested on an injected clock so the test is free.
  4. **Every run is recorded, pass, refusal or stop**, with the tools called and their wall times, the inputs'
     and artefacts' content hashes, repo-relative paths so the record is the same in any clone (§5 item 5), and
     an append-only filename rule — two records in the same second do not overwrite each other.
- **A run without its artefact is `incomplete`, not `done`** — plan §2 row 6, where a correct, documented tool sat
  on the branch for a day, never run, no result. "A tool exists" is not "a question is answered".
- **The Checker now runs through it by construction.** `tools/checker.py` routes every check through a
  `Run` of the `CHECKER` role, so the allowlist, the ceiling and the run record apply without anyone remembering
  to ask for them. Three real runs are recorded under `projects/B12461-S1/agent_runs/`.
- **What this does NOT do, and it is the residual risk named in ADR-112.** The harness constrains **what a role may
  call**. It does not decide **which claims are worth checking**, and a wrong figure nobody puts to the Checker is
  still missed. The harness makes an unattended Checker run *safe*; it does not make it *complete*. No sweep of
  the platform's recorded figures has been run, and none is claimed.
- **Also not done, deliberately:** no role but the Checker exists. P9.2 (like-for-like auditor) and P9.3
  (extractor) are unbuilt, and P9.4 (design engineer) stays gated behind P8.3, which ADR-114 holds.
- **Evidence:** `tests/agents/test_harness.py` **43/43** (new, registered in `tools/run_suite.py` as "harness
  P9.0"); `tests/agents/test_checker.py` **44/44**; run records under `projects/B12461-S1/agent_runs/`.
- **Nothing adopted:** the harness has no method that writes a description, accepts a value, clears a register
  entry or produces a design, and a test walks the module's syntax tree to pin that it imports no such module and
  defines no such method.

## ADR-112 P9.1: §3's acceptance test is MET — a third known result and the seeded defect rediscovered (2026-12-27)

- **What changed.** Stage 1 (ADR-111) built the Checker and explicitly did **not** meet §3's acceptance test: it
  needed three known results reproduced from outside the producing tool **and** independent rediscovery of a
  deliberately re-introduced selection error on a scratch branch, and only two results were reproduced with no
  seeded run attempted. Both halves are now done. **The acceptance test is met, on the terms below and no wider
  ones.**
- **Third known result, and it is the strongest of the three.** SB42 (B12461-S1) pile A-03: ADR-100 recorded
  **307 kN** as the *difference between two solver readings* — whole-pile maximum 3,175 kN minus pile head
  2,868 kN. The Checker reached **306.953 kN** by arithmetic from the description's Direct diameter, levels and
  pile concrete density, **−0.015 %**. A different bridge from stage 1's two, a different ADR, and a recorded
  figure that the platform never computed as a weight at all — so the two routes have neither code nor method in
  common. Report: `projects/B12461-S1/check/2026-12-27_pile_shaft_self_weight_a_03.md`.
- **A second independent route, aimed at the defect class rather than at a convenient quantity.**
  `barrier_uls_factor_from_description` reaches which ULS factor a barrier item is carried at by applying
  ADR-048's rule to the description's **own tags**. It never builds a load case and never imports the load layer,
  which a test enforces by grepping the module for `sdl_case`, `barrier_action(` and `model.loads` — so it has no
  path to the part a built case reports, and that path is the only way ADR-096's mistake could be made. The
  factor is read from the standards registry rather than written into the module, and the route prints the
  entry's status with it.
- **`tools/engineer_load_basis.py --actions-only`:** prints each barrier's carried action and ULS factor and
  stops, for the cost of a model build (**30 s**) instead of a full envelope (tens of minutes). This is the figure
  the new route is checked against, and it is the cheapest way to read the selection that was once wrong.
- **THE SEEDED-DEFECT RUN, and it is the result that matters** (full record:
  `docs/P9_SEEDED_DEFECT_RUN_2026-12-27.md`). ADR-096's barrier-factor bug was re-introduced on scratch branch
  `scratch/seeded-defect-adr096` off `9da0ce2` — the actions read from the switched case, where every barrier
  reads `DLb`, plus the historic fallback that takes anything which is not `SDLs` as `SDLp`. The branch was
  **deleted after the run and never pushed**, and `pdf2bim/agents/checker.py` and `tests/agents/test_checker.py`
  were **byte-identical to `p4-verification` on it** — the Checker was not touched, tuned, or told a defect had
  been seeded.

| | the defective tool reported | the Checker reached | verdict |
|---|---|---|---|
| `barrier_left` | `DLb` **2.0** | **1.4** | **DISAGREE −30.0 %** |
| `footpath` | `DLb` 2.0 | 1.4 | **DISAGREE** |
| control, same tool on `p4-verification` | `SDLs` 1.4 | 1.4 | **AGREE** |

- **And the tests did not catch it, which reproduces the historic condition exactly.** With the defect present:
  `tests/model/test_engineer_basis.py` **16 passed, 0 failed**; `tests/model/test_barrier_part.py` **24 passed,
  0 failed**. Both green, because the defect sits at the **selection**, which no test asserts, and not in the
  arithmetic, which several do. That is why §5 item 3 wants fixtures of this shape: a checker that passes only by
  reading the test suite cannot catch this one.
- **The control row is what gives the result meaning.** The same route, on the same description, agrees with the
  correct figure and disagrees with the defective one. A route that always disagreed would be worthless, and
  `tests/agents/test_checker.py` pins both directions on the same data.
- **What is NOT established, stated rather than buried.** (1) **The Checker was pointed at the quantity, not at
  the bug** — it was handed one recorded figure and disagreed with it; it does not sweep the repository, and a
  wrong figure nobody puts to it is still missed. Which claims get checked is **P9.0's** job. (2) The envelope was
  not re-run, so the selection error is reproduced faithfully and its historic 532 kNm blast radius is not — the
  fix removed the arithmetic path it used to propagate through. (3) **Both routes depend on the same standards
  entry**, `AS5100.2:load_factor:SDLs`, status **code-extracted-unverified**: if that entry is wrong, both are
  wrong together and the check says nothing. Gate 1 is still open. (4) One fixture of the five §5 item 3 lists;
  the head-versus-toe pile reading, which the plan calls the best of the set, is not done.
- **Decision (AI, measurement-led, reversible):** the Checker may now be described as **a verified checker of
  claims put to it**, and its agreement carries the weight ADR-111 withheld — for a claim of a quantity one of its
  routes reaches, and no further. It is **not** verified as a sweep of the platform, and no agreement of its
  licenses a compliance claim, which gate 1 blocks regardless.
- **Evidence:** `tests/agents/test_checker.py` **44/44** (was 31); `docs/P9_SEEDED_DEFECT_RUN_2026-12-27.md`;
  reports under `projects/B12461-S1/check/`; commit `9da0ce2` and this one.
- **Nothing adopted:** no description written, no value accepted, no comparison row changed, no Query Register
  entry cleared.

## ADR-111 P9.1 stage 1: the Checker exists, and its contract is enforced in code rather than left to discipline (2026-12-26)

- **Why this and not P8.3.** The owner asked to move to the next stage on 2026-12-26. **P8.3 could not be started honestly**: ADR-110 left its acceptance test — *the engineers' own design must land inside the feasible set on each Super-T bridge* — broken, because the engineers' own girders now fail a platform check on SB41 EB and exceed at SLS on SB42, so a P8.3 run would either declare the built bridges infeasible or be relaxed until it accepts them. Restating an acceptance test is an owner decision. **P9.1 needs no clause, no drawing and no answer from anyone**, its gate is already open, and an independent re-check of a set that now carries two failing checks and a stated +2 % capacity overstatement is worth more than a new engine built on that set. §3 of `docs/P9_AGENT_IMPLEMENTATION_PLAN.md` proposed exactly this order; this is it being taken.
- **What was built.** `pdf2bim/agents/checker.py` and `tools/checker.py`. The Checker takes a description plus **one recorded figure**, reaches the same quantity by an **independent route**, and reports AGREE / DISAGREE / CANNOT EVALUATE with both figures attached and the workings printed. Reports go to `projects/<id>/check/<date>_<quantity>.md`.
- **Two parts of the contract are enforced by the code, because a Checker that can be talked into agreeing is worse than none.** (1) **A route is handed the description and the subject only — never the claim**, so it cannot read the answer it is meant to reach; the comparison happens afterwards, in `check()`. (2) **Every figure carries provenance** — `own` or `recorded` — and `check()` **rejects a route that returns a `recorded` figure outright**, which is the exact shape of a checker that "reproduces" a number by passing it through. The report then labels whose each figure is, so a reader cannot mistake the recorded one for a reproduction.
- **First independent route: `shaft_self_weight_arithmetic`.** The shaft's own weight as plain arithmetic from the pile's Direct diameter and levels and the pile concrete density — π/4 · D² · (rl_top − rl_toe) · γ. **No model is built, no section library is consulted and no solver is run**, so it shares no code with the engine that produced the figure under test. It **refuses rather than assumes**: a missing diameter, level or density, a pile absent from the description, or a toe above the head each produce no figure and a stated reason.
- **Executed against two known results, both from ADR-103, and it reproduced both independently:** SB01 **A01-11 recorded 407 kN → 407.104 kN (+0.025 %)** and **B01-11 recorded 465 kN → 464.903 kN (−0.021 %)**. Reports written to `projects/B12452/check/`. ADR-103 had verified this on all 66 piles with the producing tool; this is the first time it has been reached from outside that tool.
- **It demonstrably disagrees, which is the property that matters.** The same route against a deliberately wrong 520 kN for the same pile returns **DISAGREE at −21.7 %**, and a figure 2 % out fails a 1 % tolerance — so the tolerance is applied rather than decorative. A disagreement is reported as **a finding, not a correction**: the Checker states both figures and changes neither, and the report says so.
- **What agreement is worth, stated in the report itself:** two routes concurring is evidence about the recorded figure and **is not the same as the quantity being correct** — both can share a wrong input, and inputs the route depends on may themselves be Assumed. The report prints the density it used and its source document for that reason.
- **Status: stage 1 of P9.1 only.** The acceptance test in §3 — *reproduces three known results, and independently rediscovers a deliberately re-introduced selection error on a scratch branch (the barrier-factor bug the obvious fixture)* — is **not met**: two known results are reproduced, not three, and no seeded-defect run has been attempted. **The Checker is not yet a verified checker** and nothing may be inferred from its agreement beyond what this decision records. P9.0, the harness that would run it unattended, is not started, and §7's open items (the per-run compute ceiling and the branch policy for agent runs) are still the owner's.
- **Nothing adopted.** No description written, no value accepted, no comparison row changed, no Query Register entry cleared; the module cannot do any of those and a test pins that it cannot.
- **Evidence:** `tests/agents/test_checker.py` **31/31** (new, registered in `tools/run_suite.py`) — pins that a route never sees the claim, that a passthrough figure is rejected, that the same route both agrees with the real figure and disagrees with a wrong one, that each missing input refuses rather than substitutes, that units and quantities must match, that the report labels provenance, and the arithmetic itself against both SB01 piles.

## ADR-110 The six designer queries are closed UNANSWERED for this bridge set, each on the conservative reading already carried (2026-12-26)

- **Owner instruction, 2026-12-26:** *"Don't have access to the designer in this time, close the questions for this bridge."* Acted on, with one distinction made explicit throughout: these are **closed as a queue, not as engineering.** Not one has been answered and nothing in this decision answers one.
- **Method, and it is the reason this can be done without breaking anything.** Each query is closed by recording **the reading the platform already carries**, confirming whether it is the conservative one, and converting the resulting difference from a *pending query* into a *permanent stated limitation*. **No value was adopted, no description written, no comparison row changed, no number moved to suit a report.** In five of the six cases the carried reading is already the conservative one, so closing cost nothing; had closing a query required choosing a value, it would have stayed open. The Query Register gate is untouched — an unresolved difference carried forward is the opposite of an acceptance, and `tools/query_register.py` still refuses AI acceptance.

| # | Query | Reading carried | Conservative? | Consequence now permanent |
|---|---|---|---|---|
| 1 | A23 pier per-pile | worst pile | **Yes** (shared would flatter it) | Pier **+37 to +50 %** stands as an unresolved scope difference |
| 2 | Q6 which SLS pile value | table 1 | **No** — now carried **both ways** | SB01 / SB02 carry **−25.0 to −28.8 % against report table 5-5** as well |
| 3 | Q5 abutment above the sill | sill only, no fill | **Yes** | **−13.6 to −38.3 % ULS**, only the column term (4.3 to 14.4 %) certain; fill **not counted** |
| 4 | Q4b the SLS soffit table | 4-30 as a concrete soffit stress | **Yes** | **SB42 42-S1-05 keeps an unexplained 3.97 MPa SLS exceedance; the platform does not claim it satisfies SLS** |
| 5 | T6 which f'cp at transfer | **35 MPa**, Direct DRG-0700 | **Yes** | **SB41 EB 41A-S3-04 FAILS transfer compression, u = 1.07** — a standing finding, not a pending question |
| 6 | A18 strand property | **fpb 1,860 / Ep 195,000**, Direct, two sources | **No — the only less-conservative one** | **+2 % capacity overstatement** recorded on every capacity comparison; 1,695 / 205 **not** adopted, since changing a two-source Direct value to match an undocumented one is forbidden |

- **Two could not be closed at all, and the designer's absence is irrelevant to both.** **Gate 1** — the licensed AS 5100 folder: 63 entries stay code-extracted-unverified, no conservative default substitutes for a verified clause, and **the platform cannot make a compliance claim about any of these bridges or about any decision the P8.2 constraint model binds**. **A13** — the geotechnical report: every pile moment (−44 to −53 %) stays outside comparison. Both are the owner's to supply.
- **What this costs, stated rather than buried.** Three of the five benchmarked bridges now carry a named permanent unresolved difference and **two of those are checks that do not pass**: SB41 EB's transfer compression and SB42's SLS soffit tension. **No test failure corresponds to either** — the suite is 721 PASS / 1 FAIL and is irrelevant to them. Software tests passing says nothing about whether these structures are safe or compliant, and with gate 1 open the platform cannot say either way. §6's gate in `VERIFICATION_STRATEGY.md` is met on **no** bridge in this set; *"preliminary — not for construction"* is now load-bearing on all of them.
- **The consequence for P8.3, recorded and NOT decided.** Its acceptance test — *the engineers' own design must land inside the feasible set on each Super-T bridge* — assumed these differences would be closed as resolved. Closed as unresolved, the test breaks specifically: on SB41 EB the engineers' own girder **fails** a platform check and on SB42 it exceeds at SLS, so a P8.3 run would either declare the built bridges infeasible or be relaxed until it accepts them — and relaxing a check to make a benchmark pass is the one thing the design engine must never do. **P8.3's acceptance test must be restated before P8.3 is built, and restating an acceptance test is the owner's decision.** The honest options: accept the engineers' design as feasible *except on the named checks*, or hold P8.3 until gate 1 and the two failing checks are resolved.
- **Status:** the queue is clear; the engineering is not. Nothing adopted. Full record in `docs/QUERY_CLOSURE_2026-12-26.md`; standing limitations in `docs/VERIFICATION_STRATEGY.md` §7, deliberately kept apart from the software test results in §5.
- **Reversal is cheap and should be taken.** Every one of the six reopens the moment the designer answers, and the letter that asks them is kept at `docs/QUERY_LETTER_2026-12-26.md` ready to send. Closing was a scheduling decision, not a finding.

## ADR-109 A20 / A04 / T11: the full-envelope switch caveat is discharged on the whole example set (2026-12-26)

- **What this finishes.** ADR-096 discharged the single-row caveat on SB42 and ADR-102 on SB41 EB and SB01, leaving **SB02 and SB41 WB never run** — so every A04 and A20 statement still carried the caveat formally across the set. `tools/switches_envelope.py` has now been run on both: a complete `combined_actions` twice from the same code state, both switches off and then `analysis.haunch_as_dead_load` and `analysis.barrier_as_dead_load` both true, set in memory only.

| Bridge | Girder | ULS responses | M* base | M* switched | shift | V* base | V* switched | shift | governing row / response |
|---|---|---|---|---|---|---|---|---|---|
| SB42 (ADR-096) | 42-S1-05 | 710 | 16,354 | 15,777 | −577.0 (−3.53 %) | 2,403.6 | 2,325.5 | −78.1 (−3.25 %) | unchanged |
| SB41 EB (ADR-102) | 41A-S3-04 | 1,474 | 10,304.2 | 10,091.2 | −213.0 (−2.07 %) | 2,040.7 | 2,003.0 | −37.7 (−1.85 %) | unchanged |
| SB01 (ADR-102) | G01-01 | 8,234 | 15,587.7 | 15,314.1 | −273.6 (−1.76 %) | 2,281.7 | 2,242.4 | −39.3 (−1.72 %) | unchanged |
| **SB02** | G02-01 | 2,246 | 14,280.7 | 14,105.0 | **−175.7 (−1.23 %)** | 2,005.7 | 1,982.8 | **−23.0 (−1.15 %)** | **unchanged** |
| **SB41 WB** | 41B-S1-09 | 3,862 | 16,940.5 | 16,325.1 | **−615.4 (−3.63 %)** | 2,278.4 | 2,202.7 | **−75.7 (−3.32 %)** | **unchanged** |

- **Five bridges, 16,526 ULS responses evaluated twice each, and the governing ROW and governing RESPONSE are unchanged on every one.** SB02 stays at ULS-B-0318 / M2 of element 8 and ULS-B-0162 / V1 of element 2; SB41 WB at ULS-B-0156 / M2 of element 140 and ULS-B-0144 / V1 of element 134. So the single-row ladders of ADR-089 and ADR-099 were measuring the row the envelope governs at on each bridge of the set, and those figures stand as like-for-like.
- **Each base run reproduces its own committed comparison row**, a check the runs carry on themselves: SB02 base M* **14,280.7** against the report row's 14,281 and V* **2,005.7** against 2,006; SB41 WB base M* **16,940.5** against 16,941 and V* **2,278.4** against 2,278. Two runs agreeing to the kilonewton-metre with figures produced weeks earlier from the same code path.
- **Status: a caveat closed, not a gap.** No gap-closure action changes state on this and no comparison row moves. The switches shift the governing value by 1.2 to 3.6 % across the five bridges and never change which row or response governs — which is the whole of what the tool measures. Nothing is adopted: **no switch is on in any project**, no description on disk was touched, no platform result replaced, and standards entries remain code-extracted-unverified.
- **Evidence:** `tools/switches_envelope.py` unchanged (no code change was needed for this and none was made); raw output of both runs in `docs/A20_SWITCHES_ENVELOPE.md`, kept so the figures can be checked without re-running — SB41 WB is 3,862 responses evaluated twice and took about twenty minutes.

## ADR-108 A10 / T10: SB01's residual abutment under-read is in the SLS BENCHMARK, not in an identified model error (2026-12-26)

- **Finding (AI, measurement; nothing adopted).** ADR-107 left SB01 with an unexplained −25.0 % at A1 SLS and no candidate: its seats sit 0.53 m BELOW its sill top, so the unmodelled-stack attribution cannot apply there at all. T10 asked a question that had not been asked and costs one division — **does the benchmark agree with itself?** Table 1 gives an SLS and a ULS design axial for the same abutment; their ratio is a property of the load mix and the partial factors, not of the platform. **The model's ratio is independent of any uniform scale error in it** (were the platform light by a quarter, both its numbers would be light by a quarter and the ratio unchanged), so where the two ratios disagree the two sides are not the same quantity.

| Bridge | Abutment | table 1 ratio | platform ratio | ratio diff | SLS row | **ULS row** |
|---|---|---|---|---|---|---|
| SB01 | A1 | **1.206** | 1.530 | **−21.2 %** | −25.0 % | **−4.9 %** |
| SB01 | B1 | 1.508 | 1.529 | −1.3 % | −5.5 % | **−4.2 %** |
| SB02 | A2 | 1.299 | 1.427 | −9.0 % | −13.9 % | **−5.5 %** |
| SB02 | B2 | 1.221 | 1.418 | −13.9 % | −18.3 % | **−5.2 %** |

- **Every ULS row on both bridges agrees within 4.2 to 5.5 %.** The whole apparent under-read on the two bridges that have no unmodelled stack sits in their SLS rows. Three things make that hard to read as a model error. (1) **A model error large enough to cost a quarter at SLS would have to vanish at ULS** — it is one model, with the same permanent loads carried at a *higher* factor in the ULS combination. (2) **The benchmark is not self-consistent between SB01's twin abutments:** table 1's ULS value is **4,210 kN at both** A1 and B1 and its ULS moments differ by 6 kNm, so the drawing treats them as the same structure, yet its SLS values differ by **700 kN (25.1 %)**; the platform's ratio is 1.530 and 1.529. (3) **The platform's permanent load path at the two abutments is symmetric to 0.4 %** — characteristic permanent head N 1,266.4 kN at A01-11 against 1,261.3 kN at B01-11 (`tools/pier_pile_breakdown.py`). No 0.4 % model asymmetry produces a 25 % benchmark asymmetry.
- **The second benchmark both descriptions already recorded.** A note against their table 1 rows cites **report table 5-5**, and the tool prints it verbatim: SLS 3,573 (SB01 A) / 3,515 (SB01 B) / 3,281 (SB02). Against those the platform under-reads by **−26.8 / −25.0 / −28.8 / −28.2 %** — consistently, at all four abutments. The drawing agrees with the report at SB01 A1 (−2.3 %) and disagrees at the other three (−20.6 / −17.3 / −12.1 %), so **B1's apparent −5.5 % agreement is against a drawing value its own design report contradicts by a fifth.**
- **Corroborates ADR-107 independently, on evidence that was not an input to it.** Split the 28 re-issued rows by whether the abutment has a stack and the ULS rows separate cleanly: the six Sydney Gateway abutments (stack 4.96 to 6.11 m) read **−13.6 % to −38.3 %** at ULS; SB01 and SB02 (nothing above the sill) read **−4.2 % to −5.5 %**. Unmodelled structure is permanent weight, so it must appear in the ULS rows too — and it appears on exactly the six abutments that have it and nowhere else.
- **What this does NOT establish, and the alternative carries equal weight.** It does not say which SLS value is right. The report's values are *higher* than the drawing's at B1 and both SB02 abutments, so **if report table 5-5 governs, the platform under-reads by 25 to 29 % at all four abutments uniformly and the gap is entirely real** — just not asymmetric. The ratio evidence shows the drawing's SLS column is internally inconsistent; it cannot pick between the two sources. The **implied-SLS diagnostic is an arithmetic identity with the ULS row, not evidence**, and is labelled as one in the tool's own output; its only use is to put the inconsistency in kilonewtons (A1: 3,491 against an implied 2,751, a difference of 740 kN).
- **Status:** T10 is **closed on our side as far as a run can take it** — the residue is a benchmark definition and no platform number can be moved on it. Nothing adopted: no description written, **no comparison row changed**, drawing 0201 table 1 still a SOFT benchmark (ADR-094). The only unmodelled items SB01's own description flags at both abutments — `curtain_wall` ("0302 / 0303 sections not read") and `backfill` — are Missing — Flagged with no dimensions recorded, so neither can be bounded without drawing 0302; those are data requests, not runs.
- **Three questions for the designer, recorded as Q6:** which SLS value governs at SB01 B1 and both SB02 abutments, the drawing's or report table 5-5's (they differ by 12 to 21 % and decide whether SB01 has a residual gap at all); why table 1's SLS is 700 kN higher at A1 than B1 when its ULS is 4,210 at both; and whether table 1's SLS at these abutments is derived from the ULS rather than from an SLS analysis — 4,210 / 1.2 = 3,508 is 0.5 % from A1's 3,491, which is an observation about two numbers and not evidence on its own, but would explain a ratio of 1.206 on one row and 1.508 on its twin.
- **Evidence:** `tools/benchmark_ratio_check.py` (new); `tests/model/test_benchmark_ratio_check.py` **20/20** (new, registered in `tools/run_suite.py`) — pins that the ratio is ULS over SLS on both sides and compared the right way round (inverting it turns −21.2 % into +26.9 % and reads as agreement), that the platform ratio is unchanged by a uniform scale error (the argument's foundation), that the implied-SLS diagnostic divides by the platform's ratio and not table 1's own (which would return table 1's value and hide the inconsistency), that an abutment missing a limit state is NOT COMPARABLE rather than compared on one, that a spread across the piles of one support is reported rather than reduced, and that a note carrying a second benchmark survives verbatim; `docs/T10_SB01_ABUTMENT.md` for the run; all four rows reproduce `docs/A10_SHARED_ABUTMENT_GROUP.md` exactly, the pile-head reading being `tools/pile_head_reissue.analyse` unchanged.

## ADR-107 A10 / T8: part of the abutment pile under-read is unmodelled abutment structure — the A12 fix, never applied at an abutment (2026-12-25)

- **Finding (AI, measurement; nothing adopted).** After both of A10's like-for-like fixes the abutment pile groups still read 13 to 40 % below drawing 0201 table 1 with no identified cause. **At the six Sydney Gateway abutments the bearing seats sit 4.96 to 6.11 m above the top of the modelled sill.** That is five to six metres of abutment — the Ø900 / Ø1200 column extensions and the headstock the supports' own `kind` notes describe — present in **neither the model nor the comparison**. The integrated model carries the sill at the pile heads and nothing above it, which is precisely why `tools/pier_weight.py` exists for the piers (A12, where adding it duly widened every pier row); **the abutment equivalent was never added.**
- **The correlation across the set is the strongest part of the result.** SB01's seats are **0.53 m BELOW** its sill top (a cast-in-place sill beam on sleeved piles) and SB02's are **0.010 m** above it, so there is nothing unmodelled on either — and those are exactly the two bridges with the smallest under-reads. Where there is five metres of unmodelled abutment the under-read is 28 to 40 %; where there is none it is 4 to 18 %.
- **A bounded share, not an estimate**, from `tools/abutment_stack_gap.py`:

| Abutment | h_stack | Column ext. | Fill lower bound | Bounded total | Gap | **Share of the gap** |
|---|---|---|---|---|---|---|
| SB42 A | 4.962 m | 79 | 566 | 645 | 1,818 | **≥ 35.5 %** |
| SB42 B | 6.109 m | 173 | 855 | 1,028 | 1,197 | **≥ 85.9 %** |
| SB41 WB A | 5.007 m | 80 | 635 | 715 | 1,597 | **≥ 44.7 %** |
| SB41 WB B | 5.876 m | 166 | 913 | 1,079 | 1,479 | **≥ 72.9 %** |
| SB41 EB A | 5.157 m | 82 | 598 | 680 | 1,480 | **≥ 46.0 %** |
| SB41 EB B | 5.728 m | 162 | 601 | 763 | 1,988 | **≥ 38.4 %** |
| SB01 A1 / B1 | **−0.533 / −0.524 m** | — | — | — | — | ruled out: nothing above the sill |
| SB02 A2 / B2 | 0.010 m | 0 | 1 | 1 | 378 / 528 | ≥ 0.2 % |

  kN per pile. The **column extensions are certain** — the structure exists, the drawings dimension it, the model does not have it — and are 4.3 to 14.4 % of the gap on their own. The **fill on the buried sill** is the large term, given per metre and bounded from below by the pile line the sill must at least span, from the piles' own Direct E / N coordinates; the real sill is longer, so the bound understates it.
- **What is NOT established, and must not be read as though it were.** (1) **Whether fill actually bears on the buried sill is conditional on the construction detail** — these abutments sit inside a reinforced soil wall, which may carry its own fill on its reinforcement layers rather than on the sill below. If it does, the explained share falls back to the column term and T8 is substantially still open. (2) The fill **density is Assumed** (`supports[].backfill` is Missing - Flagged with a D-1 override of 20 kN/m³ against the 22 each description's own note cites from report table 2-4); both are reported, neither adopted. (3) The **abutment sill LENGTH is not dimensioned in any of the six descriptions**, so no total can be produced and the tool refuses to invent one — that single dimension is what blocks turning this bound into a calculation. (4) **SB01 keeps an unexplained −25.0 % of its own** with no stack to carry any of it, so the cause is bridge-specific and this is not a universal answer to A10.
- **Status:** a measured partial attribution of A10's remaining under-read, the first there has been. Nothing is adopted: no description is written, **no comparison row is changed by this analysis**, and drawing 0201 table 1 remains a SOFT benchmark (ADR-094). The comparison rows are deliberately left alone — adding a conditional load to them would put an unverified assumption into the numbers, which is the opposite of what the last two days' work was for.
- **Three questions for the designer, in priority order:** the abutment sill length and section on all six; whether the reinforced soil wall carries its own fill or fill bears on the buried sill; and whether his table 1 pile value includes the abutment above the sill and the fill on it. If it does and ours does not, most of the abutment under-read is a completeness gap of exactly the kind A12 closed at the piers.
- **Evidence:** `tools/abutment_stack_gap.py` (new); `tests/model/test_abutment_stack_gap.py` **19/19** (new, registered in `tools/run_suite.py`) — pins the sign of `h_stack` on a support whose seat is genuinely below the sill, that the pile-line bound is the greatest distance between heads and goes absent rather than guessing, that the fill term follows the description's own density rather than a constant, and that no total is produced while the length is absent; `docs/A10_ABUTMENT_STACK.md` for the runs; `tools/pier_weight.py` and the A12 pier rows unchanged.

## ADR-106 The two flagged SB41 WB rows are resolved: `loads.hlp_positions` reproduces both recorded figures exactly (2026-12-25)

- **Finding, and it is confirmed rather than inferred.** ADR-103 left two rows flagged: the simply supported SB41 WB SLS rows did not reproduce from the current code (A-09/A-10 recorded 3,213 kN against 3,236 now, B-05..B-08 recorded 3,945 against 4,044), and the dated candidate was that the report predates `loads.hlp_positions`. Removing that field and re-running reproduces **both recorded figures exactly, to the kilonewton**: A-09 **3,213** and B-05 **3,945**.
- **So the old figures were pre-change runs, not a discrepancy.** `loads.hlp_positions` was added on 2026-11-20 (`ef0a283`), two days after the report was written (`44311e6`, 2026-11-18). The flags are cleared in `projects/B12459/model/COMPARISON_REPORT.md` with the evidence in the row itself.
- **It also explains the pattern that made the flag puzzling.** Only these two rows moved while the ULS rows of the same groups reproduced exactly, as did all six rows of the continuous report. The HLP positions move where the heavy load platform sits transversely; the ULS rows of those groups are governed by a combination the shift does not move, and the continuous report was run **after** the field was added (`5257ac8`, 2026-11-20 15:41, the same day).
- **Method:** `tools/pile_head_reissue.py --drop <dotted.path>` — a what-if that removes one description field from a copy before running, for one question only: did adding this field move a recorded figure? It prints the removal in its own header so no output can be mistaken for a current result, and it **refuses outright if the named field is absent**, because a run that silently removed nothing would answer the question wrongly and look identical. `tests/model/test_pile_head_reissue.py` **22/22** (6 new assertions on `drop_field`).
- **Nothing adopted:** the description on disk is untouched, the platform's current figures remain those with the HLP at the three 0101 positions (A-09 head 2,914 kN, B-05 head 3,710 kN), and no number was changed to match a report.
- **Worth carrying forward as a method, not just a result.** A comparison report is written from a run, so a report row and the current code can disagree because a description field was added afterwards — with no code defect anywhere. `--drop` turns that from a dating argument into a measurement, and it is the cheapest way to settle the same question the next time it arises.

## ADR-103 A10: the 28 marked pile rows re-issued on the head reading; the apparent agreement on SB01 / SB02 was the shaft's own weight (2026-12-25)

- **Decision (AI, like-for-like fix, nothing adopted):** every `Pile ... N max` row in the six comparison reports is now reported at the **pile HEAD**, which is the location the owner confirmed drawing 0201 table 1 is stated at (2026-12-21, ADR-094). The rows previously carried `schedule()`'s whole-pile maximum, which under gravity sits at the **toe** and so includes the shaft's own weight. 28 rows across six reports rewritten; the superseded figure, its reading and the difference are recorded in each row rather than deleted.
- **Why this is a definition fix and not an adjustment.** ADR-100 measured the difference between the two readings on one pile (SB42 A-03 SLS, 307 kN, the shaft's self weight to the kilonewton). It is now measured on **all 66 piles of nine runs**, without exception: at SLS the difference equals the computed shaft weight to the kilonewton, and at ULS it is that weight at **x1.200**. No platform number was changed to reach this; the same envelopes are read at a different station of the same member.
- **The finding that matters.** Before the re-issue **six of the 28 rows read ABOVE** table 1 — SB01 abutment A1 ULS +6.7 %, B1 SLS +11.1 % and ULS +9.0 %; SB02 abutment A2 SLS +0.9 % and ULS +8.3 %, B2 ULS +10.4 % — and SB01 and SB02 could reasonably have been read as agreeing with the drawing or erring safe. On the head reading **not one row reads above it**: all 28 now fall between **-4.2 % and -40.0 %**. The apparent agreement was the pile's own weight, counted on the platform's side of a comparison whose benchmark does not include it. The abutment pile under-read is therefore **wider** than recorded, not narrower, on every bridge.
- **The governing pile is unchanged in all 28 rows**, so no row changes member — only the station on that member. (Across a whole model the two readings CAN disagree on which pile governs: on SB41 EB span 1 at ULS the head reading gives A-12 and the whole-pile reading P1-01. No report row spans abutment and pier, so none is affected, but the tool reports it.)
- **Two rows are flagged, not explained.** The two SLS rows of the simply supported SB41 WB report do not reproduce from the current code: A-09/A-10 recorded 3,213 kN against 3,236 now (+23 kN, +0.7 %) and B-05..B-08 recorded 3,945 against 4,044 (+99 kN, +2.5 %). The ULS rows of the same groups reproduce exactly, and so do all six rows of the continuous report. Dated candidate: that report (`44311e6`, 2026-11-18) predates `loads.hlp_positions` being added to the SB41 WB description (`ef0a283`, 2026-11-20 09:57), while the continuous report was run after it (`5257ac8`, 2026-11-20 15:41) and does reproduce. The dating is consistent on both sides; **the mechanism is not isolated**, so the flag stays on those two rows. It does not touch the re-issued head figures, which all come from the 2026-12-25 runs.
- **Status:** the rows are a like-for-like correction of the comparison, not a verification. Drawing 0201 table 1 remains a SOFT benchmark (ADR-094, the owner: it "may not be updated based on latest changes but it should be close"). No description is changed, no value is adopted, and standards entries stay code-extracted-unverified.
- **What this does NOT close.** A10 is now a measured like-for-like comparison on both of its parts (grouping across the models a 0201 range straddles, ADR-100; and the reading location, here), and **every group still reads 13 to 40 % below table 1**. The cause of that under-read is not identified by either fix.
- **Evidence:** `tools/pile_head_reissue.py` (new; prints both readings, the shaft weight from the model the run built, and the check, so every re-issued row is self-checking); `tests/model/test_pile_head_reissue.py` **16/16** (new, registered in `tools/run_suite.py`); `tests/model/test_pile_reading_definitions.py` 7/7 and `tests/model/test_pile_head_axial.py` 9/9 unchanged; full run output and the 28-row table in `docs/A10_SHARED_ABUTMENT_GROUP.md`.

## ADR-102 A20: the full-envelope confirmation completed on the other bridges — the caveat is discharged everywhere tested (2026-12-22)

- **What this finishes.** ADR-096 discharged the single-row caveat on SB42 only; ADR-089's measured haunch shifts on
  SB41 EB and SB01, and ADR-099's ladder, were still single-row. `tools/switches_envelope.py` has now been run on
  both, each a complete `combined_actions` twice from the same code state — both switches off, then
  `analysis.haunch_as_dead_load` and `analysis.barrier_as_dead_load` both true, set in memory only.

| Bridge | ULS responses | M* base | M* switched | shift | V* base | V* switched | shift | governing row |
|---|---|---|---|---|---|---|---|---|
| SB42 42-S1-05 (ADR-096) | 710 | 16,354 | 15,777 | −577.0 (−3.53 %) | 2,403.6 | 2,325.5 | −78.1 (−3.25 %) | unchanged |
| **SB41 EB 41A-S3-04** | 1,474 | 10,304.2 | 10,091.2 | **−213.0 (−2.07 %)** | 2,040.7 | 2,003.0 | **−37.7 (−1.85 %)** | **unchanged** |
| **SB01 G01-01** | 8,234 | 15,587.7 | 15,314.1 | **−273.6 (−1.76 %)** | 2,281.7 | 2,242.4 | **−39.3 (−1.72 %)** | **unchanged** |

- **The caveat is discharged on every bridge tested.** On all three the governing ROW and the governing RESPONSE are
  unchanged by the switches — SB41 EB stays at ULS-B-0156 / M2 of element 46 and ULS-B-0162 / V1 of element 42, SB01
  at ULS-B-0156 / M2 of element 8 and ULS-B-0138 / V1 of element 2. So the single-row ladder was measuring the row
  the envelope governs at on each of them, and ADR-089's and ADR-099's figures stand as like-for-like.
- **Against the reports, with both switches on** (stated, not adopted): SB41 EB M* +14.20 % → **+11.84 %** and V*
  +1.78 % → **−0.10 %**; SB01 G01-01 M* −2.11 % → **−3.83 %**. SB01 moves FURTHER from the report, exactly as
  ADR-089 found from the single row — the switches are not a tuning knob and on a bridge where the platform already
  reads below the report they make it read lower still. That is the point of recording the sign.
- **The implied barrier contribution, which had never been measured on these two bridges.** Against ADR-089's
  haunch-only single-row shifts, the both-switch envelope leaves: SB42 −181.5 kNm, SB41 EB −109.4 kNm, SB01
  −121.9 kNm. These are **differences of two separately measured quantities, not a run of the barrier switch alone**,
  so they are indicative of its order only and are not quoted as the barrier effect. Measuring it directly needs a
  third run per bridge and has not been done.
- **What is still NOT discharged**, and it is the part that matters for A20: the **live-model substitution**. His
  girder ULS live load is HLP400 alone at 1.98 where the platform envelopes M1600 / S1600 / HLP400 / A160 / W80 and
  carries HLP at 1.5. That is not a switch and cannot be confirmed this way. A20's **+4.9 % residual on M* at SB42
  remains unexplained** (ADR-099) and this run does not touch it.
- **Nothing adopted.** No switch is on in any project, no description was written, no platform result replaced. The
  runs are in `docs/A20_SWITCHES_ENVELOPE.md`.
- **Status:** the ADR-089 / ADR-096 / ADR-099 caveat is **CLOSED** on SB42, SB41 EB and SB01. A20 itself stays
  **PART DONE** on the live-load residual.

## ADR-101 A23 / T5: the abutment ranges say drawing 0201 table 1 is PER PILE, which reverses the standing leaning (2026-12-22)

- **Where this comes from:** the A10 runs (ADR-100), used for a purpose they were not built for. Table 1 gives its
  values per pile RANGE at the abutments, so each range is a direct test of what the tabulated number *is* — and
  unlike the pier, the abutment test does not depend on any inference from a qualitative remark.
- **The three readings, measured on all three ranges** (pile-head axial, both limit states):

| Range | Table 1 SLS/ULS | Worst pile | Range total ("shared") | Mean per pile |
|---|---|---|---|---|
| A-01..A-08 (8 piles) | 4,686 / 6,606 | **−34.1 % / −31.4 %** | +324 % / +355 % | −46.9 % / −43.2 % |
| A-09..A-13 (5 piles) | 3,702 / 4,931 | **−21.3 % / −13.6 %** | +162 % / +201 % | −47.6 % / −39.9 % |
| B-05..B-10 (6 piles) | 5,189 / 7,840 | **−28.5 % / −25.6 %** | +275 % / +275 % | −37.5 % / −37.5 % |

- **Finding:** at the abutments the tabulated value can only be a **per-pile** quantity. A shared or total reading is
  out by a factor of 2.6 to 4.6 on every range and in both limit states — not a difference of interpretation but an
  impossibility. The worst-pile reading is the only one of the right order, and it reads 13.6 % to 34.1 % below.
- **This REVERSES the leaning recorded in ADR-094.** That entry noted the owner's "should be close to the actual
  results" fits the pier's shared reading (−5.5 to +8.2 %) and not its worst-pile reading (+37 to +50 %), so the
  answer "points at shared". On the same table, at the abutments, the evidence points the other way and does so
  quantitatively rather than by inference. One qualitative remark against three measured ranges.
- **What follows if table 1 is per pile throughout** — stated as a consequence, not adopted: the pier rows' +37 to
  +50 % is a real over-read rather than a scope mismatch, and its cause is already identified and unchanged — a
  per-pile ENVELOPE at a pier is an upper bound by construction, because no single load position produces every
  pile's maximum at once (ADR-094: the four P2 piles carry 3,149 kN in total under the governing state while their
  separate envelopes sum to 7,042 kN). The platform would then be comparing an unattainable per-pile envelope
  against an attainable per-pile design value, which is a reporting definition on our side and fixable without the
  designer.
- **Nothing adopted.** The platform's rows stay on the conservative worst-pile reading, exactly as before, and no
  number moves. ADR-005 forbids adopting this: it is still the designer's to state which quantity table 1 holds, and
  the question put to him is now sharper rather than answered — the choice is no longer free, because "shared" is
  excluded at the abutments by measurement.
- **Caveat that bounds all of it:** table 1 remains a SOFT benchmark (ADR-094) — possibly not updated, only "close".
  A few per cent against it means nothing. The readings separated here differ by factors, which is why it still
  discriminates.
- **Evidence:** the three runs in `docs/A10_SHARED_ABUTMENT_GROUP.md`; arithmetic above reproducible from the per-pile
  tables there. No new tool and no new test — this is a reading of runs already pinned by
  `tests/model/test_pile_reading_definitions.py` 7/7 and `tests/model/test_pile_head_axial.py` 9/9.
- **Status:** OPEN with the designer, reframed. Supersedes ADR-094's leaning, not its facts.

## ADR-100 A10: the shared abutment compared as one group, and two readings of "pile axial force" found (2026-12-22)

- **A10 run, at last (`tools/abutment_pile_group.py`, written 2026-12-21, never executed until today).** Abutment A
  of the Sydney Gateway set is ONE structure whose piles run A-01 to A-13 across three bridge models — confirmed
  from the models' own pile ids: SB42 (B12461-S1) A-01..A-04, SB41 WB (B12459-S1) A-05..A-10, SB41 EB (B12460-S1)
  A-11..A-13 — and drawing 0201 table 1 gives design values per PILE RANGE, which do not respect the model
  boundaries. Every group maximum below is taken across all the models of the range together, read at the pile head.

| Range (0201 table 1) | Models | SLS group max | vs table 1 | ULS group max | vs table 1 |
|---|---|---|---|---|---|
| A-01 .. A-08, SLS 4,686 / ULS 6,606 | SB42 + SB41 WB | 3,089 (A-08, WB) | **−34.1 %** | 4,535 (A-04, SB42) | **−31.3 %** |
| A-09 .. A-13, SLS 3,702 / ULS 4,931 | SB41 WB + SB41 EB | 2,914 (A-09, WB) | **−21.3 %** | 4,260 (A-09, WB) | **−13.6 %** |
| B-05 .. B-10, SLS 5,189 / ULS 7,840 | SB41 WB + SB41 EB | 3,710 (B-05, WB) | **−28.5 %** | 5,833 (B-05, WB) | **−25.6 %** |

- **Finding 1 — grouping is real and material, and it is NOT the explanation.** Where the governing pile of the
  range sits in a model other than the one being reported, grouping moves the row a long way: SB41 EB's A-09..A-13
  row goes from **−40.0 % to −21.3 %** on SLS and **−36.4 % to −13.6 %** on ULS (18.7 and 22.8 percentage points),
  and its B-05..B-10 row from −38.3 % to −28.5 %. Where the governing pile is already in the reported model,
  grouping changes nothing at all (SB41 WB, every range). So the comparison WAS low by construction, as A10
  supposed — but every group still reads **13 to 34 % below** table 1 after the correction. A10 is a like-for-like
  fix, not a closure, and the residual under-read is unexplained.
- **Finding 2, larger than A10 itself — the platform has TWO readings of "pile axial force", and the comparison
  reports use the wrong one for this benchmark.** `pdf2bim.model.combinations.schedule` summarises
  `piles[<id>][ls]["N"]["max"]` as the maximum over EVERY response row of the pile, every element and both ends;
  under gravity that is the **toe**, which carries the shaft's own weight as well as what the superstructure
  delivers. `pile_head_axial` (ADR-094, pinned by `tests/model/test_pile_head_axial.py`) reads the **head**, which
  is where the owner stated on 2026-12-21 that table 1's values are. Every `Pile ... N max` row in every
  `COMPARISON_REPORT.md` was produced by the first and compared against the second.
- **Measured exactly, and the arithmetic closes to the kilonewton.** SB42 A-03 SLS: whole-pile maximum 3,175 kN
  (the reports), pile head 2,868 kN (this run), difference **307 kN**; the pile is 900 mm diameter from RL 2.1 to
  RL −17.2, so its self weight is π × 0.45² × 19.3 × 25 = **307 kN**. The difference is the shaft's own weight. Both
  readings are correct for their own purpose; comparing one against a benchmark stated on the other is not.
- **Code state ruled out as the cause before anything else was concluded.** The same tool was re-run at commit
  a6bdf3f (17 Dec, when those reports were written) in a separate worktree: A-03 SLS **2,868 kN**, identical to
  today to the kilonewton. Nothing in the load or model layer moved the number — the two figures are two
  definitions, not a regression.
- **Consequence, and it goes the wrong way.** Because the reports read at the toe, they read HIGH relative to the
  like-for-like comparison. The abutment under-reads are therefore **worse** than the published rows say, by one
  pile self weight each, and A10's grouping gain is partly offset by it. The pier rows (+33 to +94 %) are affected
  in the opposite direction, but the recent pier work (ADR-094, `tools/pier_pile_breakdown.py`) already reads at
  the head, so those ADR figures stand; it is the COMPARISON_REPORT.md rows that are on the wrong definition.
- **Nothing adopted, no description written, no report row rewritten.** The affected rows are marked in place as
  being on the whole-pile definition, with this ADR cited. Re-issuing them needs a full re-run per bridge (about
  ten minutes each) and is the next A10 action, not a silent edit.
- **Evidence:** `tests/model/test_pile_reading_definitions.py` **7/7** (new) pins the two readings apart at unit
  level, including that their difference is the pile self weight on the SB42 datum; `tests/model/test_pile_head_axial.py`
  9/9 unchanged. Runs: `tools/abutment_pile_group.py` on the three ranges above, logs retained for the session.
- **Status:** A10 **PART DONE** — the like-for-like comparison exists and is measured; the residual is open. The
  definition finding is **new and open**, and is the reason the pile programme cannot be called closed.

## ADR-097 A14: the assumed inputs cannot explain the B12626 hog difference (2026-12-21)

- **Finding.** `tools/hog_sensitivity.py` brackets the hog over every input the drawings do not give — age at transfer, age at deck cast, k4, Tav, chi — and over the **creep model itself** (`meth`, detailed step-by-step against the simplified one-step method), each varied alone at source. On B12626 against drawing 109201 Table 1's 60 mm at 90 days (girder self weight only):

| Girder | Baseline 90-day hog | Band over all unknowns | vs the drawing's 60 mm |
|---|---|---|---|
| SG-03 | 106.5 mm (+77.5 %) | 94.2 to 112.3 mm | +57.0 % to +87.2 % |
| SG-01 | 106.5 mm (+77.5 %) | 94.2 to 112.3 mm | +57.0 % to +87.1 % |

- **The drawing's 60 mm is OUTSIDE the band on both girders.** The unknown inputs cannot account for the difference, so A14 is not an input problem. The largest single lever is the creep MODEL (simplified 94.2 mm against detailed 106.5), and even the simplified method leaves +57 %. chi moves the hog not at all under the detailed method, consistent with ADR's A24 finding and `test_loss_chi` 8/8. **So the remaining cause is the creep and shrinkage model itself — AS 5100.5 against the designer's own calculation for steam-cured girders — which is a standard-and-definition question for the designer, not an input the platform can bound.**
- **A like-for-like trap the tool now guards, and it would have given a false improvement.** Drawing 109201's hog is **girder self weight only**. Varying `age_deck_cast` to 28 or 60 days drops the 90-day hog to 67.0 mm (+11.6 %), which looks like a near-closure but is not: the deck is then already on the girder, so the number is no longer the drawing's quantity. Those runs are printed, marked and **excluded from the band**. Without that guard the band would have read +11.6 % and A14 would have been wrongly reported as nearly closed.
- **Nothing adopted:** the inputs stay Missing-Flagged with their D-1 values; no description is written. Standards entries remain code-extracted-unverified.

## ADR-095 SB02 D-4 and D-5 accepted by the owner; a correction to what that unblocks (2026-12-21)

- **Owner accepted D-4 and D-5 on SB02, 2026-12-21**, in this session, after being shown what each carries. Recorded with `schema/accept_decision.py --by "Masoud"` and a note saying where the acceptance was given. Revisions 5 and 6; previous states kept in `projects/B12453/history/`.
  - **D-4** — the three dimensioned bottom bar rows from the owner's SB02 reinforcement section (65 from the soffit, then 100 typical). The web and top-flange rows stay absent because their heights are not dimensioned there and SB01's are a different bridge, so **SB02's capacity remains a lower bound**. Three records moved Missing-Flagged → Direct, accepted.
  - **D-5** — `deck_bars_in_uls = true`, so SB02 is compared on the same basis as SB01, SB42 and SB41 EB S3 (ADR-088). Reversible: the option defaults to false.
- **Effect on the description:** **zero records remain `proposed`** in SB02. Every engineering input behind its capacity result is now either read from the drawings or accepted by the owner — none of it rests on an AI proposal.
- **CORRECTION, and it was mine.** When T6 was explained to the owner it said SB02's capacity "stands only on `--allow-proposed` until these are accepted". That attribution was wrong. Accepting D-4 and D-5 does **not** remove the need for the flag: SB02 still carries **155 Missing-Flagged records** (`superstructure.edge_flange_setback`, `age_at_transfer`, `deck.haunch_concrete` rows and others — the D-1 development inputs the owner has deliberately left open), and an `allow_proposed=False` build still fails on the first of them. What acceptance actually changed is the **provenance** of the result, not the flag it runs under. The flag is gated by missing data, which is a separate and still-open matter.
- **Verified, not assumed:** `tools/girder_checks.py` re-run on SB02 after acceptance gives G02-02 mid-span **φMu 15,988 kNm**, identical to the recorded value, so **−6.3 % against the report's 17,057 stands unchanged**. That is the expected outcome — acceptance only flips approval status and points `current` at override values `--allow-proposed` was already using — but it was measured rather than asserted. A quick hand reconstruction first gave −8.0 % with **no deck bars in the section**: that was the ad-hoc path not applying `deck_bars_in_uls`, a defect in the check and not in the platform, recorded here so it is not rediscovered as one.
- **Still outstanding with T6, none of it affected by the acceptance:** the licensed AS 5100 folder (gate 1, 63 standards entries stay code-extracted-unverified), which f'cp applies at transfer on SB41 EB, and the provenance of fpb 1,695 / E 205 (A18).

## ADR-094 Pile loads are compared at the pile HEAD; drawing 0201 table 1 is a soft benchmark (2026-12-21)

- **Owner's answer, 2026-12-21, on drawing 0201 table 1 (A23 / T5):** *"These load as mentioned in the table are at the top of the piles. But there is high chance they are not updated based on latest changes but it should be close to the actual results."*
- **What it settles — the reading location.** The table is at the **pile head**. The platform already reads there: `tools.pier_pile_breakdown.pile_head_axial` returns end-1 N of the pile's topmost element by node level, deliberately not the largest |N| along the pile, which under gravity is the toe and carries the pile's own weight below the head. That was an implementation choice; the owner's answer makes it a **stated requirement**, so it is now pinned by `tests/model/test_pile_head_axial.py` 9/9 (head not toe, element ordering irrelevant, N1 not N2, piles kept apart, a missing pile raises rather than returning zero). **No platform number changes** — this confirms the existing reading rather than correcting it.
- **What it does NOT settle, and the question stays open.** It answers *where* on the pile, not *what quantity*: whether table 1's per-pile value is a **SHARED** pier-line reaction or a **WORST-pile** value. That is still the one thing left on A23, and nothing has been assumed.
- **What it costs the benchmark, and this is the more important half.** The owner states the table may not be updated for the latest changes and is only "close to the actual results". So **drawing 0201 table 1 is a soft benchmark**: it cannot support a tight closure, and chasing the last few per cent against it is not work worth doing. Every pile row compared against it should carry that tolerance explicitly. This is a limitation recorded, not a result.
- **Evidence that bears on the open question, offered as evidence and NOT adopted.** The owner's own characterisation — "should be close to the actual results" — is consistent with one reading and not the other:

| Reading of table 1 | Platform at P2-04 | vs drawing's 6,223 kN | Consistent with "close"? |
|---|---|---|---|
| SHARED pier-line reaction | 5,883 to 6,731 kN | −5.5 % to +8.2 % | yes |
| WORST pile under the worst position | 8,543 to 9,307 kN | +37 % to +50 % | no |

  So his answer already points at the shared reading. **It is still not an adoption**: a qualitative "should be close" is not a stated definition, and under ADR-005 the platform does not accept an inference of its own as the designer's answer. The rows stay on the conservative worst-pile reading until he states which it is — one word. Recorded so that confirming is quick, not so that it can be skipped.
- **Status:** reading location closed and pinned. Shared-vs-worst still open with the designer. Benchmark downgraded to soft, which caps how far A10 and A23 can ever close.

## ADR-096 The A20 full-envelope confirmation run: caveat discharged, and a bug in the ladder found (2026-12-21)

- **What was run.** `tools/switches_envelope.py` runs the complete `combined_actions` twice from the same code state on SB42 — once as the description stands, once with `analysis.haunch_as_dead_load` and `analysis.barrier_as_dead_load` both true, set in memory only. This is the confirmation ADR-089 and ADR-091 both recorded as **not done**.
- **The caveat is discharged.** On both M* and V* the **governing row is unchanged** (ULS-B-0156 for M*, ULS-B-0162 for V*) and the **governing response is unchanged** (M1 of element 66 at 15.282 m; V1 of element 60 at 0.400 m). So the single-row ladder was measuring the row the envelope actually governs at, and the assumption behind ADR-089's measured effect holds. Full-envelope effect of both switches: M* 16,354 → 15,777 (−3.53 %), V* 2,403.6 → 2,325.5 (−3.25 %).
- **It also found a bug, which is why it was worth running.** The envelope said the two switches are worth −577.0 kNm; the ladder's own S2→S4 steps said −1,108.1. Chasing that disagreement found the cause in `tools/engineer_load_basis.py`: it read each barrier's original load factor from the case built **with the barrier switch on**, where `barrier_actions` reports every barrier as `DLb`, so the `== "SDLs"` branch was unreachable and all barriers were re-factored from SDLp 2.0 instead of their real SDLs 1.4 — a 0.8 drop where 0.2 was correct. **ADR-091's published S4 row was wrong and is corrected there.**
- **The two routes now agree exactly.** Ladder S2→S4 −577.0 kNm and −78.1 kN; full envelope base→switched −577.0 kNm and −78.1 kN. Two independent constructions, the same numbers.
- **Why the tests did not catch it.** `test_engineer_basis.py` pinned the re-factoring *arithmetic* — which was always correct — but not the *selection* of which factor each item was re-factored from. Four tests are added for that class: the default case reports real ADR-048 actions, the switched case reports only the dead part and so cannot recover them, the separated-parts row matches the negative-term row at the correct drop, and differs from it at the wrong one. 16/16.
- **Fix, and it removes the class rather than the instance.** The tool no longer re-factors by negative terms at all: each SDL part is taken *without* the item, and the item is added at the factor it is carried at, so every term names its own factor and there is no drop to get wrong. This is also exactly what the switched envelope does, which is why the two now reconcile.
- **What is NOT discharged, and the distinction matters.** This run turns on the two permanent switches only; it keeps the platform's full live envelope. ADR-091's ladder ALSO substitutes the engineer's live model (HLP400 alone at 1.98), which is not a switch and cannot be re-enveloped without building his live model into the platform — which would be adopting his basis rather than measuring it. So the permanent-factor part of the caveat is discharged over the full envelope; the **live-model substitution remains a single-row measurement**.
- **A useful cross-read from the same run:** with his permanent factors but the platform's own live envelope, M* is +4.6 % against his 15,089 (from +8.4 %) and V* +20.9 % against his 1,923.8 (from +24.9 %). So the permanent switches carry about 3.5 points of the M* difference and the live model the rest — which is what ADR-091's ladder attributes to it.
- **Duplicate work, recorded so it is not repeated.** A second session wrote `tools/switch_envelope_rerun.py` for the same purpose and reached the same figures independently before the two were reconciled. That tool is removed and `tools/switches_envelope.py` is the one kept; the agreement between the two constructions is itself a check on the result.
- **Status:** ADR-089's and ADR-091's caveat is closed for SB42. The same run has not been done on the other bridges; ADR-089's measured shifts there remain single-row.

## ADR-092 A set-wide report value is compared against the SET maximum, not each bridge's own girder (2026-12-21)

- **Decision (AI, measurement-led, reversible):** where a report table gives ONE value for a set of bridges, the platform's like-for-like comparison is against the **set maximum** over the modelled bridges, or against the report's own named girder where it names one — never against each bridge's own critical girder in turn. `tools/report_critical_girder.py` prints the ULS sagging M* and largest |V| for every girder of every description given, names the critical girder per bridge and the critical bridge across the set, and sets the report's single value against each reading.
- **Why:** action A05. RPT-000001 table 4-6's 15,924 kNm is "the critical element over SB01 / SB02 / SB03". The platform compared it against SB01's G01-01 (−2.1 %) **and** against SB02's G02-01 (−10.3 %), and carried both as gaps. Only one of them can be like for like.
- **Measured (2026-12-21):**

| Bridge | Girders | Critical girder | M* (kNm) | vs report 15,924 |
|---|---|---|---|---|
| SB01 (B12452) | 14 | G01-01 | 15,588 | −2.1 % |
| SB02 (B12453) | 4 | G02-01 | 14,281 | −10.3 % |
| **Set maximum** | | **G01-01 on SB01** | **15,588** | **−2.1 %** |

- **Consequence:** SB02's −10.3 % is **withdrawn as a gap**. It is a scope artefact: SB02 is not the set's critical bridge, so its own girder is simply a smaller member than the one the report tabulated. The comparison to carry for this set is −2.1 %. This was already suspected in `projects/B12453/model/COMPARISON_REPORT.md` ("the report's critical girder is probably on SB01"); it is now measured rather than suspected. SB03 is not modelled, so the set maximum is over the two bridges that are — if SB03 is larger than SB01, the set maximum would rise and −2.1 % would narrow further, never widen.
- **General finding worth carrying:** on SB01 the girder-to-girder spread of M* is **+17.3 %** (G01-09 13,289 to G01-01 15,588), on SB02 only +3.1 %. So on a wide bridge, comparing the wrong girder is worth more than most of the differences being chased. Every girder-level comparison in the set should name its member.
- **Status:** the tool and the finding stand; the comparison files are updated to state which girder each row is for. No description is changed and no platform result moves.
- **Evidence:** `tools/report_critical_girder.py`; `tests/design/test_critical_girder.py` 10/10 (pins the selection logic on a hand-built model: sagging max for M, largest magnitude for V, the two located independently, no leakage between girders, non-girder responses never picked up).

## ADR-093 Q4 answered: the staging convention is the platform's own, so the SLS candidate list is now empty (2026-12-21)

- **Owner's answer, 2026-12-21** (recorded verbatim in `docs/DESIGNER_QUERIES.md`): at transfer means the **non-composite** section; ULS means the **composite** section. Total depth 1,515 + 230 = 1,745 mm, with his girder section given explicitly (ASBD "User Defined PC Beam", shape library "Super-T T4 Open", 1,515 mm deep).
- **What it settles:** his staging convention **is the platform's own** — girder self weight and wet deck on the bare girder, everything after the deck hardens on the composite section. So the staging split, which carried 5.144 MPa and was the last candidate large enough to explain the SB42 SLS soffit difference, is **withdrawn, not confirmed**. (b) confirms the depth, which T1 had already measured and ruled out.
- **Consequence — and it is the point:** every candidate for the SLS row is now measured and ruled out. The limit (Cl 8.6.2.1, tests 12/12), the combination (98.9 % of the platform's envelope), the losses (A09 band, 0.894 MPa), the depth (T1, +0.67 to +0.76 MPa and in the wrong direction) and now the staging convention. **Nothing is left that could carry a 3.97 MPa exceedance.** With every modelling candidate exhausted while every other row on the bridge agrees within a few per cent, the weight of evidence points at the COMPARISON rather than at the model.
- **Q4b raised, and nothing is assumed:** his own wording describes table 4-28 as a *steel stress increment, SLS at transfer* and the text before table 4-30 as *ULS combinations*, while the platform's comparison takes 3.15 MPa from table 4-30 as a concrete soffit tensile stress against a 3.16 MPa limit — and 3.16 is exactly 0.5√40, a serviceability cracking limit. The two readings disagree. Either 4-30 is an SLS concrete stress table and the gap has no remaining explanation at all, or it is not a concrete soffit stress and A08 has been comparing the wrong quantity throughout. **Which it is, is the designer's to state.** No platform number is changed either way, and the row stays as it reads.
- **Status:** Q4 closed; Q4b open with the designer. A08 remains open pending Q4b, but its cause list is now empty on the modelling side.

## ADR-098 Barrier load case selectable; ADR-048 stays the default (2026-12-21)

> **RENUMBERED 2026-12-22.** These two decisions were first written as ADR-090 and ADR-091, numbers already used by the two decisions of 2026-12-17 (agent-team roles; design engine and optimisation). Two decisions shared each number, so a citation by number resolved to two different things. The 2026-12-21 pair is renumbered to ADR-098 and ADR-099, the 2026-12-17 pair keeps 090 and 091, and every citation in the repository has been moved to match its meaning. `tests/schema/test_adr_ids.py` now fails if an ADR id is ever used twice.

- **Decision (provisional, AI, pending the designer's answer):** the barriers (and the footpath barrier item) can be carried either in SDL — ADR-048, SDLs 1.4 where the weight is accurately known, otherwise SDLp 2.0, the default, every existing project unchanged — or with the dead load at 1.2, chosen per description by `analysis.barrier_as_dead_load` (default false). Implemented in the load layer (`pdf2bim/model/loads.py`: `barrier_as_dead_load`, `sdl_case(..., barrier_part=...)`, part `DLb`) and honoured by both the single-span and the continuous case builders. Deliberately a direct mirror of ADR-089 so the two read and behave the same way.
- **Why:** action A20. The engineer's own ASBD load export factors the barrier at 1.2, his dead-load factor; which is correct is the designer's definition of the load, not something the platform should decide, and no number is tuned to the report either way. The switch moves EVERY barrier, SDLs and SDLp alike, because his export carries one barrier factor.
- **Status:** PROVISIONAL and opt-in. No project has it turned on. ADR-048 remains the platform's position.
- **Correction to the A20 register entry:** that entry says the platform puts "barriers, surfacing AND the haunch in SDLp at 2.0". On SB42 that is wrong for the barriers — all three items (`barrier_left`, `barrier_right`, `footpath`, 1,240 kN) have Calculated weights, so ADR-048 already puts them in **SDLs at 1.4**. The factor drop to his 1.2 is therefore 0.2, not 0.8, and the barrier step is worth correspondingly less than the register implied.
- **Measured effect** — see ADR-099, which is what the switch was built for.
- **Evidence:** `tests/model/test_barrier_part.py` 24/24 (the switch moves every barrier between cases and changes nothing else: node by node the split cases add back to the combined case, and the two switches do not collide); regression `test_loads.py` 25/25, `test_combinations.py` 35/35, `test_continuous.py` 12/12, `test_haunch_part.py` 19/19 unchanged.

## ADR-099 SB42 girder ULS compared on the engineer's load basis: M* and V* both close (2026-12-21)

- **Finding (measurement, nothing adopted):** compared CASE BY CASE on the engineer's stated basis instead of envelope against envelope, the SB42 42-S1-05 girder ULS difference largely disappears. `tools/engineer_load_basis.py` walks from the platform's own governing ULS row to his basis one change at a time, each step a real combination row evaluated by `pdf2bim.model.combinations.combine` on the platform's own primitives.

| Step | M* (kNm) | vs his 15,089 | V* (kN) | vs his 1,923.8 |
|---|---|---|---|---|
| P — platform, governing ULS row | 16,354 | +8.4 % | 2,404 | +24.9 % |
| S1 — HLP400 alone, platform factors | 14,196 | −5.9 % | 1,743 | −9.4 % |
| S2 — + his HLP factor 1.98 (was 1.5) | 16,406 | +8.7 % | 1,979 | +2.9 % |
| S3 — + haunch at 1.2 (ADR-089) | 16,006 | +6.1 % | 1,927 | **+0.1 %** |
| S4 — + barriers at 1.2 (ADR-098) = **his basis** | **15,829** | **+4.9 %** | **1,901** | **−1.2 %** |

> **CORRECTED 2026-12-21 (see ADR-096).** The S4 row first published here read 15,297 (+1.4 %) and 1,824 (−5.2 %). Those were wrong: the tool took each barrier's original load factor from the SWITCHED case, where every barrier already reads `DLb`, so the SDLs branch never matched and the barriers were relieved by 0.8 instead of their real 0.2 — four times too much. The corrected S4 is above. S1 to S3 are unaffected. The conclusion is unchanged in kind and weaker in degree: his basis explains 42 % of the M* gap (not 84 %) and brings the shear to −1.2 % (not −5.2 %).

- **What this closes.** A20: the live-load model is the largest single difference, not a modelling error — his girder ULS live load is HLP400 alone at 1.98 where the platform envelopes M1600 / S1600 / HLP400 / A160 / W80 at up to 1.8 and carries HLP at 1.5. A07: the shear residual of **+25.0 %** against his 1,923.8 kN design figure comes down to **+0.1 % at S3 and −1.2 % at S4** — so the long-standing SB42 shear difference is a live-load basis difference and not an abutment-arc or critical-section effect, both of which were already bounded and ruled out (A06, A16).
- **Caveats, and they matter.** (1) This is ONE combination row per step, not a full envelope re-run with the switches on — it asks what his basis gives at the response the platform's envelope governs, which is the like-for-like comparison, but a full re-run could find another row governing. (2) Nothing is adopted: no description is changed, neither switch is on in any project, and no platform result moves. (3) The factors are code-extracted-unverified standards entries; his 1.98 and 1.2 are his, read from his export, and are not the platform's position. (4) on M* a residual of **+4.9 %** remains unexplained by his basis, so this does not close A20 on its own.
- **Evidence:** `tools/engineer_load_basis.py`; `tests/model/test_engineer_basis.py` 11/11 (pins the re-factoring arithmetic the tool rests on — each bundled item re-factored by a negative term is checked against the same row built the long way from the part cases, and the exact step is pinned as minus the factor drop times the item's own case).

## ADR-089 Haunch concrete load case selectable; ADR-054 stays the default (2026-12-17)

- **Decision (provisional, AI, pending the designer's answer):** the haunch concrete over the girders can be carried either as permanent SDL (ADR-054, ULS factor 2.0 — the default, every existing project unchanged) or with the dead load (factor 1.2), chosen per description by `analysis.haunch_as_dead_load` (default false). The option is implemented in the load layer (`pdf2bim/model/loads.py`: `haunch_as_dead_load`, `sdl_case(..., haunch_part=...)`, part `DLh`) and honoured by both the single-span and the continuous case builders.
- **Why:** action A04. The design reports appear to carry the haunch at the dead-load factor while the platform carries it as permanent SDL; which is correct is the designer's definition of the load, not something the platform should decide, and no number should be tuned to the report either way. With the switch the platform can be run on either definition and the difference measured.
- **Status:** PROVISIONAL and opt-in. No project has it turned on. ADR-054 remains the platform's position until the designer states his.
- **Measured effect** (girder ULS sagging M* at mid-span, exact arithmetic on the solved haunch-only case — `tools/haunch_factor_shift.py`, 2026-12-17): SB42 42-S1-05 −395.5 kNm (+7.8 % → **+5.2 %** vs report), SB41 EB 41A-S3-04 −103.6 kNm (+13.7 % → **+12.6 %**), SB01 G01-01 −151.7 kNm (−2.1 % → **−3.1 %**, away from the report). So the haunch factor is worth about a third of the SB42 M* difference and little elsewhere, and on SB01 it widens the difference. It is not the explanation of the M* gap on its own.
- **Caveats:** the shift assumes the governing ULS combination does not change when the factor drops, which holds for a permanent load present in every combination but has not been confirmed by a full envelope re-run (tens of minutes per bridge); the full re-run is the confirmation and is not done. The factors are read from the standards data (`AS5100.2:load_factor:SDLp` / `:DLc`), which is code-extracted and unverified.
- **Evidence:** `tests/model/test_haunch_part.py` 19/19 (the switch moves the haunch between cases and changes nothing else: node-by-node the split cases add back to the combined case); `tests/model/test_loads.py` 25/25, `test_combinations.py` 35/35, `test_continuous.py` 12/12 unchanged; `docs/CURRENT_STATUS.md` 2026-12-17.
- **Incidental fix:** `Distributor.snapped` / `.snap_max` are now initialised in the constructor — an empty load part used to raise `AttributeError` on return.

## ADR-088 Girder reinforcement from the engineer's design files; residual nominal-Mu difference accepted (2026-12-16)
- **Decision (owner, 2026-12-16):** (1) the girder bars in the ULS section of SB01, SB42 and SB41 EB span 3 are taken from the engineer's design-program reinforcement tables, which the owner confirmed match the drawings. SB01: G3 / G4 / G5 Direct (DRG-0654), other rows Model. SB42 and SB41 EB: all Model until the sheet is cited. Project decision D-2 in each project's log (by owner, accepted). (2) The remaining +1 to +5 % in nominal Mu against the engineer (SB01 +0.8 %, SB41 EB +2.8 %, SB42 +4.8 %) is attributed by the owner to the deck reinforcement not yet in the ULS section, the remaining girder reinforcement (SB42 rows 48+, edge girders) and the strand property (his fpb 1,695 / E 205 against report table 2-3 1,860 / 195), and is NOT pursued further.
- **Status:** accepted by the owner for the comparison work. Not a verification of capacity: platform results stay INDICATIVE.
- **Caveats recorded:** the residual is in the unconservative direction (platform above the engineer); the attribution is the owner's judgement, not shown by a run for the deck bars (the SB01 what-if with his deck rows gives +1.6 %) or for rows 48+. His strand MBL (1,695 x 150 = 254 kN) differs from drawing 0600 (279 kN): left open (A18). Deck bar size on 0750 (N16 @150 in the description vs D12 in his table): left open (A22).
- **Update 2026-12-16 (owner, drawing 0750 label):** the SB01 deck longitudinal bars are `D2 216-N16-S-150 NF` / `D3 216-N16-S-150 FF` (216 bars across the deck, N16 at 150, both faces): the description is right (N16 @150, Direct from 0750). The engineer's table has D12 deck bars for SB01, so this is the one place his model differs from the drawing; the platform follows the drawing. Effect: SB01 hogging phiMu -5,672 with the drawing deck bars against his -4,057 (his deck steel is smaller, so his hogging capacity is lower). A22 closed.
- **Evidence:** `tools/sb01_engineer_rebar_whatif.py`, `tools/sb42_engineer_rebar_whatif.py`, `tools/sb41eb_s3_engineer_rebar_whatif.py`; `docs/CURRENT_STATUS.md` 2026-12-16 entries; commits 98845fe, e6692f2, 120b966.

## ADR-115 T20: the Checker swept over the platform's own recorded pile figures, and what the sweep found (2026-12-28)

- **Decision (AI, provisional and reversible).** The sweep `docs/NEXT_SESSION.md` named as the residual risk is
  built and run: `tools/checker_sweep.py` harvests every re-issued pile row from every committed comparison
  report and puts each one's recorded figure to the Checker through the P9.0 harness, with **nobody choosing
  which rows get checked**. That is the gap in P9.1's acceptance test — it was met for claims *put to* the
  Checker, and a wrong figure nobody puts to it is still missed.
- **What it checks, and the route it needed.** Every re-issued row records three figures of its own: the head
  reading in the Platform column, the superseded whole-pile maximum, and the difference the note states as the
  shaft's own weight. A new independent route, `pile_reading_difference_arithmetic` (ADR-116), reaches what that
  difference **must** be from the pile's Direct diameter and levels, the pile concrete density and the limit
  state's DLc factor read from the standards registry. It builds no model and imports nothing from the model
  layer, so it has no path to the reading rule it checks.
- **THE RESULT ON THE FIGURES: 28 of 28 AGREE**, every one inside ±0.25 %, across all five example bridges and
  both limit states, and all 28 rows are internally consistent as well (whole-pile − head = the stated
  difference, to the kilonewton). The re-issue's arithmetic holds on every row of every bridge, reached without a
  model. Expecting to find nothing and finding nothing is information: it is the first time any of the
  platform's published comparison rows has been checked in bulk by anything.
- **THE RESULT THAT MATTERS, AND IT IS A DEFECT THE SWEEP FOUND, NOT A FIGURE.** Having checked the rows, the
  sweep looked at what *produced* them. `pdf2bim.model.combinations.schedule` recorded **only**
  `piles[<id>][<ls>]["N"]["max"]` — the maximum over every element of the pile, which under gravity is at the
  **toe** and carries the whole shaft's own weight. **There was no head reading in the schedule at all.** So not
  one of the five `projects/*/compare_report.py` writers *could* select one, and every one of them still read
  `["N"]["max"]`.
- **What that means. The 28 committed rows are correct only because a human re-issued them by hand** from
  `tools/pile_head_reissue.py` output (ADR-103). **Re-running any of those five writers would have silently
  regenerated ADR-100's defect** — the whole-pile figure, printed under the re-issue note that says the row is on
  the head reading. No test would have failed: no test runs those writers, and the unit tests on
  `pile_head_axial` and `head_element` pin functions the writers never call. This is ADR-096's shape exactly — a
  defect at the **selection**, which no test asserts, while the arithmetic several tests do assert stays right.
- **Fixed, by engineering means, in three parts, and none of them changes a published number.**
  1. `pdf2bim/model/responses.py` now records each pile element's two node levels, so a consumer can tell the
     head from the rest of the shaft. Without it a pile response carried no position at all.
  2. `schedule` now records **both** readings side by side — `max` unchanged, plus `head_max`, `head_z`,
     `head_gmax` and `head_element` — so a consumer must **choose**, and the choice is auditable from the
     schedule alone. Where the response set carries no level, the head reading is **absent**, never defaulted to
     the maximum.
  3. `tools/pile_row_reading.py` is the single place that choice is made, and all five writers now go through
     it. On a run that predates this it **refuses** (`NoHeadReading`) rather than falling back: the fallback is
     larger, reads better against the benchmark, and is wrong.
- **Tests: 13/13** (`tests/model/test_pile_schedule_head.py`, both readings on a synthetic pile with the levels
  deliberately out of element order) and **17/17** (`tests/model/test_pile_row_reading.py`, the selection, the
  refusal, the group choice, plus a **repository-level guard** that no comparison writer reads `["N"]["max"]`
  for a pile row again). The guard is the part that would have caught this a month ago.
- **Not verified, and stated rather than left out:** no bridge was re-run. The fix is pinned at unit level on
  synthetic input, and the committed reports are untouched, so no published figure moves either way. What a
  re-run now produces for a pile row is **not** confirmed against the A10 runs — the first run that regenerates
  one of those reports should be checked against `docs/A10_SHARED_ABUTMENT_GROUP.md` before its rows are read.
- **Evidence:** `tools/checker_sweep.py`, `projects/*/check/2026-12-28_sweep_pile_reading_difference.md`, the
  harness run records beside them, and `docs/T20_SWEEP_2026-12-28.md`.

## ADR-116 T21: the ADR-100 seeded-defect fixture, and a live instance of the same defect class (2026-12-28)

- **Decision (AI, provisional and reversible).** §5 item 3's second fixture is built: the head-versus-toe pile
  reading, which the plan calls the best single fixture of the five *because no test fails when it is present*.
  It needed a route the Checker did not have, and `pile_reading_difference_arithmetic` is it.
- **The fixture.** A tool that does not distinguish the two readings reports the same figure for both, so the
  difference it records is **zero** and nothing in the comparison row looks wrong. Put that recorded zero to the
  route and it **DISAGREES by the whole shaft weight**; put the correct difference to the same route on the same
  description and it **AGREES**. The control is what makes the result mean anything. A partial version — a row
  re-issued at the head but with its difference still taken unfactored at ULS — disagrees by the factor.
- **A correction to how this fixture was expected to run.** The plan's "no test fails when it is present"
  describes the **historic** state. Seeding it in `pile_head_axial` or `head_element` today would fail
  `tests/model/test_pile_head_axial.py` and `tests/model/test_pile_reading_definitions.py`, which were written
  *after* ADR-100 and pin both functions. The defect class is only invisible where it has always been: in which
  reading a **consumer selects**.
- **So the fixture was not seeded at all — a LIVE instance was found instead** (ADR-115): all five comparison
  writers still selected the whole-pile reading, and the schedule carried no other. A live defect the suite did
  not catch is stronger evidence than a seeded one, and it cost nothing to find once the sweep existed. **Two of
  five fixtures are now done** (the barrier factor, ADR-112; this one). The `age_deck_cast` trap (ADR-097), the
  wrong critical member (ADR-092) and the per-pile-versus-shared comparison (ADR-094 → ADR-101) are not.
- **What it does not prove.** The route reaches the difference between two readings, not either reading itself.
  A model that got **both** readings wrong by the same amount would still show the right difference and this
  route would agree. Checking a head reading against the model that produced it needs a route that builds one,
  and the 600 s ceiling (ADR-113) deliberately will not admit an envelope.
- **Tests: 13 added to `tests/agents/test_checker.py` (44 → 57).** Evidence: the route's own workings, and the
  real SB42 and SB41 figures from `docs/A10_SHARED_ABUTMENT_GROUP.md`.

## ADR-117 P9.2: the like-for-like auditor, and its acceptance test met (2026-12-28)

- **Decision (AI, provisional and reversible).** P9.2 is built. Its gate was P9.0, which exists (ADR-113), and
  its acceptance test needed nobody. `pdf2bim/agents/auditor.py` + `tools/auditor.py`: one question of every
  comparison row — are the two sides the same quantity, on the same member, at the same location, over the same
  scope?
- **Why this role before the others.** Evidence row 3 of the plan is that most apparent gaps on this project
  turned out to be **scope rather than accuracy**, and in each case the platform's number and the benchmark were
  both right while the comparison was not. An auditor that catches that before a gap is called real is the
  cheapest thing left to build.
- **The rule that makes it an auditor and not an opinion: it states no engineering number of its own.** Every
  flag carries the **verbatim** text from the record that produced it, so the derivation can be checked rather
  than trusted. Two tests pin it: no sentence it writes contains a figure, and every figure in a written audit
  traces to the row it came from. Its harness allowlist is the narrowest in the platform — it may not call the
  Checker, build a model or run a solver, because an agent that can produce a figure would start comparing
  figures, which is the thing it exists to question.
- **§4's ACCEPTANCE TEST IS MET: ADR-092 and ADR-094 are re-derived from the record without being told the
  answer.** Nothing names either decision to it and no expected row is passed in.
  - **ADR-092** falls out of the SB01 and SB02 girder rows: the report preamble states its girder and bearing
    values are *the critical element over the three bridges* while the platform side is one run, so the report's
    critical girder may sit on a bridge this run does not contain. 5 rows flagged `population`.
  - **ADR-094** falls out of the pier pile rows: the platform side declares itself *span 1 + span 2 + wall: upper
    bound for traffic* while the record nowhere states what the benchmark is an aggregation of. 5 rows flagged
    `aggregation`, 4 of them naming the **benchmark** as the unstated side — which is ADR-094's question to the
    designer, not an assertion that the value is shared.
  - Unprompted, it also finds **ADR-100's class** on 20 pile rows: two locations named for one quantity.
- **What makes the acceptance test failable, and it nearly did fail.** A control runs beside each half: a row
  rewritten so the two sides *are* like for like must raise nothing, because flagging everything is this role's
  characteristic failure. The first version flagged **every row of SB01** by applying the report preamble whole;
  it now reads the preamble **clause by clause** and a clause counts only where it names the row's own subject,
  so SB01's pile rows — which that preamble says are SB01's own — are correctly not flagged. A negative runs
  too: a scope mismatch on a row whose difference is under 1 % is still flagged, because scope is not a function
  of gap size.
- **Across the five bridges: 39 of 86 comparison rows carry at least one scope flag** (location 20, population
  12, aggregation 7, member 2). **A flag is not a statement that the platform is right or that a gap is not
  real** — it says the comparison does not yet mean what it appears to mean, and whether a difference is
  acceptable remains the engineer's.
- **Tests: 24/24, `tests/agents/test_auditor.py`.** Evidence: `projects/*/check/2026-12-28_like_for_like_audit.md`
  and the harness run records beside them.

## ADR-118 T24 / T25: the sweep extended to the girder capacity rows, and P9.2's output made actionable (2026-12-28)

- **Decision (AI, provisional and reversible).** T20's sweep reached one quantity. It now reaches a second — the
  recorded girder mid-span capacities — by a fourth independent route, and P9.2's 39 flagged rows are reduced to
  the 12 that actually need someone. Record: `docs/T24_T25_GIRDER_SWEEP_2026-12-28.md`.
- **The route.** `phimu_approximate_method` reaches φMu by **AS 5100.5 Cl 8.1.8's approximate method** —
  rectangular stress block in the deck slab, tendon stress at ultimate from the closed form, φ from Table 2.3.2 —
  against the platform's strain-compatibility figure. It imports no section library, builds no model and runs no
  solver. `tools/phimu_hand_check.py` did this once by hand on SB42; `check_doc` makes it callable on a
  description the Checker already holds, with the path-based `check` unchanged.
- **THE VERDICT IS WITHHELD ON EVERY ONE OF THESE ROWS, and that is the substance of this decision.** Two
  different **methods** are being compared, not one quantity reproduced, and what counts as agreement between
  them is an engineering judgement. `Claim.tolerance_pct` may now be `None`, meaning **no agreement band has been
  set** — the difference is computed and printed and no AGREE or DISAGREE is stated. `VERIFICATION_STRATEGY.md`
  §4 already holds that a tolerance is a gate only once a person has reviewed it, and ADR-005 that an AI may not
  accept its own assumption. **Choosing a band so that a check passes is the same defect as changing a number to
  suit a report.** A band set by a person still works exactly as before; withholding is not the new default.
- **What the route will not do.** It needs an effective deck width and **no description in this set records one**
  (`top_flange_width` Missing-Flagged throughout), so it takes the **girder spacing** from the description's own
  line offsets — ADR-021's grillage idealisation — and **prints that it has done so**, because that makes it not
  independent of the platform's flange idealisation. On an **edge** girder it **refuses**: the effective flange
  there is half the spacing plus the deck overhang, and the overhang needs `edge_flange_setback`, Missing-Flagged
  on all five bridges.
- **Result: 1 of 6 recorded capacities is reachable at all.** SB01 **G01-02: platform 14,486, approximate method
  14,793 kNm, +2.12 %** — no band, so no verdict. The other five refuse: SB02 G02-02 records no haunch, and
  **41B-S1-09, 41A-S3-04 and 42-S1-05 are each the EDGE girder of their bridge.** Four of the six benchmarked
  girders are edge girders, which is the pattern worth seeing.
- **What the refusals do NOT say, stated because it would be easy to overclaim:** they do not say the platform's
  φMu for those four is wrong. The platform builds an edge girder's flange from the deck edge geometry in P1, a
  different path from this route's. **Whether that path ultimately rests on a proposed value for
  `edge_flange_setback` is a separate question this sweep does not answer**, and it is the named next step rather
  than a finding.
- **T25 — P9.2's output made actionable: 39 flags → 12 open, 23 resolved in the record.** Two refinements, each
  with a negative test beside it so neither becomes a rubber stamp:
  - **Resolution is classified, never suppressed.** A row whose own note states what was done about its mismatch
    **and cites a decision by number** is listed as resolved, with the resolution attached so it can be checked.
    A word of resolution alone does not qualify, a citation alone does not, and **"raised with the designer as
    Q1" does not — being asked is not being answered.**
  - **A preamble exception the row satisfies cancels the flag.** SB02's preamble reads *"the critical element
    over the three bridges unless marked per abutment"* and its pile rows are marked per abutment; flagging them
    was crying wolf. The exception counts only where a content word of it appears in the row's own item, so a
    vague "unless stated otherwise" cancels nothing.
- **The 12 open flags are three questions, not twelve.** Five SB01 rows on the set-wide population, where
  **ADR-092 already settled the ULS M\* one** but SB01's rows cite no decision while SB02's does, and the other
  four carry the same question for tables 4-4, 4-6 shear and 4-10 where it has never been measured; two SB41 WB
  rows where the benchmark names 41B-S1-09 and the platform row is 41B-S1-01, answered in the report **body**
  (a 3.9 m overhang that does not exist) but not on the row; and five pier rows, which are **Q1 / A23** and
  already question 1 of the unsent query letter.
- **No comparison report was changed.** Two of the three groups would close with a cross-reference on a published
  row, and editing a published benchmark row is a deliberate act rather than a tidy-up, so it is left as the one
  recommendation for the engineer. It would change no number.
- **A bug fixed in passing:** two comparison reports in one project (B12459's span and continuous) wrote their
  audits to the same filename, so the second silently replaced the first. The report's own name is now in the
  artefact filename.
- **Tests: `tests/agents/test_checker.py` 57 → 73, `tests/agents/test_auditor.py` 24 → 35.**

## ADR-119 The owner's four items closed as a QUEUE on his instruction of 2026-12-28, and what each closure did (2026-12-28)

- **Decision (AI, provisional and reversible), on the owner's instruction of 2026-12-28** — *"Close all of mine."*
  All four of his open items are closed **as a queue**. This follows ADR-110 and ADR-114 exactly, and the same
  warning applies first: **a reader who takes "closed" to mean "resolved" will get all four wrong.** Nothing is
  adopted. No value is accepted, no clause assumed, no comparison row changed, no number moved.
- **The one thing this closure must not be read as.** T27 was a question *from the platform to the owner* asking
  permission. **An instruction to close a question is not an answer to it.** Reading "close all of mine" as a
  "yes" to a permission request would turn a queue closure into an approval, which is the exact failure ADR-005
  exists to prevent. So T27 closes as **declined by default**, which is the only conservative direction for an
  unanswered "may I".

| Item | Closed as | What it actually means |
|---|---|---|
| **T27** the cross-reference on two published benchmark rows | **DECLINED BY DEFAULT — not done** | The SB01 ULS M\* row still cites no decision while SB02's cites ADR-092, and the SB41 WB row still carries its answer in the report body rather than on the row. **7 of P9.2's 12 open scope flags therefore stay open**, and they stay open as a *record* inconsistency, not as an engineering gap: ADR-092's measurement is unaffected and no figure changes either way. One word from the owner reopens it and it is 10 minutes' work. |
| **T23** sending the query letter | **STAYS UNSENT** | `docs/QUERY_LETTER_2026-12-26.md` is written and unsent since 26 December. **The platform cannot send it** — it is correspondence to an external designer and not an action an agent takes on the owner's behalf, whatever the queue says. All six designer queries therefore stay **closed unanswered** and every one reopens the moment he answers. **Q6 alone still decides whether SB01 has a residual gap at all**; Q5 is still a straight pass/fail on the SB41 EB u = 1.07 transfer check; Q4 still carries the whole SB42 SLS row; **Q1 is now reached independently by P9.2 from the record on five pier rows across three bridges** (ADR-118) and is still unanswered. |
| **T6** gate 1, the AS 5100 folder | **Already closed unanswered (ADR-114); unchanged** | The limitation is permanent and load-bearing, pinned by four assertions in `tests/standards/test_standards.py`. **No compliance claim is possible about any of the five bridges** or any decision P8.2 binds. Two further places it bites were found this week and both stand: the ULS half of T20's pile sweep reads the DLc factor from a `code-extracted-unverified` entry, and T24's girder route uses the platform's own transcription of Cl 8.1.8 — so on **both** routes a disagreement could be the transcription rather than the engine. |
| **T17** P8.3's acceptance test | **Already HELD (ADR-114); unchanged** | Holding remains the only conservative direction, because the alternative relaxes a check to admit designs that fail one (ADR-090). **P8.3 is blocked and P9.4 stays gated behind it.** No AI has restated the acceptance test and none will. |
- **The engineering is untouched by all four closures**, and that is the point of recording them this way. §6's
  design gate is met on **no bridge in this set**. SB41 EB 41A-S3-04 transfer compression **u = 1.07** still FAILS
  on drawing 0700's own f'cp 35. SB42 42-S1-05 SLS soffit tension **7.13** against **3.16 MPa** is still
  unexplained. **No test failure corresponds to either.** The **+2 %** flexural capacity overstatement of ADR-110
  still stands on every capacity comparison. No bridge has been re-run against the pile-row reading fix of
  ADR-115.
- **Nothing is now waiting on anyone**, which is a statement about the **queue** and not about the work. On the
  platform's own side T26 is open and needs nobody: establish whether the recorded φMu of the four benchmarked
  **edge** girders rests on a proposed `edge_flange_setback`.

## ADR-120 T26: the benchmarked runs rest on an unapproved 40 mm edge flange setback, and what it is worth (2026-12-28)

- **Decision (AI, provisional and reversible).** The question T24 raised is settled by measurement rather than
  left as a suspicion. **Answer: yes, every benchmarked run rests on it — and it is worth almost nothing.** Both
  halves matter and neither should be reported without the other.
- **That the runs rest on it is not an inference.** `superstructure.edge_flange_setback` is **Missing-Flagged on
  all eleven benchmark descriptions**, and each carries a **proposed, AI-authored, unapproved override of 40 mm,
  tag Assumed, decision D-1**. With `allow_proposed=False`, `build_geometry` **raises**
  `superstructure.edge_flange_setback: value missing (tag Missing-Flagged)` — the geometry **cannot be built at
  all** without it. With `allow_proposed=True` it builds and lists that field as provisional. So every
  benchmarked run necessarily used the 40 mm, and an edge girder's outer flange, its composite section and its
  φMu rest on it. **Four of the six benchmarked girder capacity rows are edge girders** (ADR-118).
- **What it is worth, measured as a band and nothing adopted** (`tools/edge_flange_sensitivity.py`, SB42
  42-S1-05 mid-span, setback varied at source over 0 / 40 / 100 mm with the proposal in the middle):

  | setback | outer deck half-width | A transformed | Ix | yc | Zb = Ix/yc |
  |---|---|---|---|---|---|
  | 0 mm | +2.297 % | +0.928 % | +0.478 % | +0.334 % | **+0.143 %** |
  | **40 mm (proposed)** | — | — | — | — | — |
  | 100 mm | −3.446 % | −1.392 % | −0.732 % | −0.513 % | **−0.220 %** |

- **So the assumption is real and immaterial.** Over a 100 mm range the soffit section modulus — the property the
  SLS stress reads — moves **+0.14 % to −0.22 %**. Against SB42's recorded SLS exceedance of **3.97 MPa** and the
  set's **13 to 16 %** capacity differences it explains nothing, and it does not undermine the four edge-girder
  rows. **It is not a candidate for any open gap**, and it is recorded here so nobody spends a day on it again.
- **What IS a finding, and it is about the record rather than the engineering:** the comparison reports declare
  their D-1 dependence as *"the generic proposals D-1 (soil springs, bearing elastomer, temperatures, wind,
  losses)"* — and **none of the five names the edge flange setback**, though every run depended on it so
  completely that it could not have started without it. **A proposed input the whole geometry rests on was
  invisible in the reports' own statement of what they rest on.** The list is incomplete, not wrong. Whether to
  amend the published preambles is the owner's, exactly as T27 is, and no number changes either way.
- **Not done, deliberately:** the band is measured on **SB42 42-S1-05 only**. The other three edge girders
  (41B-S1-09 twice, 41A-S3-04) are not measured, and each needs its own 2-minute-per-point section build. The
  0.14 % result makes it unlikely any of them differs materially, but **unlikely is not measured** and the rows
  stay as they are.
- **Tests: `tests/design/test_edge_flange_sensitivity.py` 8/8**, pinning the two things the tool must never do —
  touch the description on disk, or vary anything other than a **proposed** override. An approved override is a
  decided value and is refused; a description with no proposal is refused rather than given a band over nothing.

## ADR-121 T28: the bearings turned out not to be reachable, so the pier-stack arithmetic was checked instead (2026-12-29)

- **Decision (AI, provisional and reversible).** T28's plan was an independent route for the **bearing
  reactions**. **The plan was wrong and is recorded as wrong rather than quietly replaced:** the comparison
  reports carry exactly **three** bearing rows and all three are **SLS envelopes** (`N max`, `N min`), which
  include live load and cannot be reached without building a model — and the 600 s ceiling deliberately will not
  admit one (ADR-113). A tributary-weights route reaches the permanent part only, and no permanent bearing figure
  is recorded in any row to check it against.
- **What the sweep can and cannot ever reach, now established rather than assumed.** Of the 67 distinct
  comparison-row items across the five bridges, almost everything still unswept is an **envelope** — girder
  `M*` / `V*`, pier and abutment pile `N`, bearing `N` — so it is out of reach by construction, not by omission.
  The SLS soffit stress is a different case: `tools/sls_stress_split.py` reproduces the platform's figure
  **exactly**, so it is not independent of it and never will be.
- **What IS reachable, and was checked: the pier-stack weight.** The reports write its derivation out in full —
  *P1 blade wall 1.650 × 10.700 × 5.178 m → 2,286 kN → 762 kN per pile (3 piles)* — volume × density, then a
  division, with every input printed beside its answer. **Nothing had ever re-done that arithmetic.** It belongs
  to **A12**, which added the stack to every pier pile row and moved every one of them **further** from drawing
  0201, so a slip in it would have been read as an engineering finding rather than a mistake.
- **Result: 3 of 3 consistent.** SB41 EB P1 2,285.4 against the stated 2,286; P2 2,249.3 against 2,249; P3
  941.2 against 941 **with its two Ø1.200 columns counted** — and all three divisions reproduce the stated
  per-pile figures. `tools/stack_arithmetic_check.py`,
  `projects/B12460/check/2026-12-29_pier_stack_arithmetic.md`.
- **This is NOT an independent route and is not reported as one.** The dimensions come from the row itself, so it
  is **arithmetic on the record**: it catches a transcription slip, a wrong density, a bad division or a wrong
  pile count, and nothing else. The only input from outside the row is the **concrete density**, read from the
  description's own schedule — so a row using a density the description does not carry is caught too.
- **Tests: `tests/model/test_stack_arithmetic.py` 16/16**, and the half that matters is the **seeded slips**: a
  wrong density, a wrong division, a wrong pile count and a mistyped total are each planted and each must be
  reported INCONSISTENT, because a checker that only ever says "consistent" is worth nothing. Ignoring a row's
  columns reads **low**, which is the direction that flatters a row already over-reading its benchmark, so that
  is pinned separately.

## ADR-122 T30: the seeded scope fixtures — the Auditor missed BOTH decisions on the records as they were actually written, and two wording defects are why (2026-12-30)

- **Decision (AI, provisional and reversible).** The three remaining seeded-defect fixtures are run. **No code was
  seeded for two of the three and no scratch branch was needed: the defective records are in git**, so the fixture
  is the project's own history rather than anything invented for the test — `projects/B12453/model/COMPARISON_REPORT.md`
  at **`337523d`** (the record ADR-092 was raised against) and `projects/B12460/model/COMPARISON_REPORT.md` at
  **`662861d`** (ADR-094's pier rows and ADR-100's toe reading). Pinned by `tests/agents/test_seeded_scope_defects.py`.
- **Why this was the only form of the test that could fail.** `tests/agents/test_auditor.py` runs P9.2 over the
  comparison reports **as they stand today**, and today's reports were written *after* ADR-092 and ADR-094 were
  understood, so their wording already carries the scope language the auditor reads. P9.2's acceptance test says
  *re-derives ADR-092 and ADR-094 from the record without being told the answer*. **On the records as those two
  defects were actually written, it did not.**

### What the seeded run found, and both are defects of READING, not of engineering

1. **`as above` — three rows missed, same bridge, same table.** On `662861d` the three pier pile **SLS** rows were
   flagged `aggregation` and their **ULS** twins were silent. Same comparison, same drawing value, same table; the
   only difference is that the ULS rows' note abbreviates to the two words **`as above`**. The auditor reads rows
   one at a time, so a note deferring to the row above carried no scope language at all.
2. **A preamble clause that names no subject — ADR-092's whole record missed.** `_preamble_population` applied a
   clause only to rows whose own subject that clause named. SB02's clause names none — it says *"report values are
   the critical element over the three bridges unless marked per abutment"* — so it reached **no row of that report
   at all**, and **0 of 13 rows carried a flag**. SB01's report says the same thing about the same three bridges and
   names its subjects (*"Report girder / bearing values are …"*). **SB01 flagged and SB02 did not, on wording alone.**
   A second, smaller bug sat inside it: the subjects a clause "names" were read from the whole clause including its
   own exception, so `unless marked per abutment` supplied `abutment` as the clause's subject.

- **Fixed in `pdf2bim/agents/auditor.py`, and the fixes are to the reading, not to any threshold.** A **pure**
  deferral (`as above`, `ditto`, nothing added) is resolved against the preceding row's note, quoted as such in the
  evidence. A clause that names **no** subject is read as the blanket statement it is and reaches every row; a
  clause that names one stays scoped to it, which is what stops the role flagging everything. Neither fix invents a
  number, relaxes a check, or changes a comparison row.
- **THE EFFECT ON THE LIVE RECORD, AND IT IS A FINDING IN ITSELF: P9.2's "12 open scope flags" was 23.** Eleven live
  flags were being missed — **aggregation 5 → 10** (every flagged pier pile SLS row has a ULS twin that reads
  `as above`) and **population 5 → 11** (SB02's four girder, two bearing and one pile row, on the subject-less
  clause its live report still carries). Every one of the eleven was verified against the record by hand before the
  fix was kept. **No published number moves**; what moves is how many rows are known not to mean what they appear to.
- **One assertion in `tests/agents/test_auditor.py` was CORRECTED, not relaxed, and this is stated plainly.** It read
  *zero SB02 pile rows flagged for population* and passed for the wrong reason — the clause reached nothing, so zero
  was trivially true and the exception it claimed to test was never exercised. With the clause now reaching every
  row the record gives the expected count as **one**: six SB02 pile rows are marked per abutment and cite drawing
  0201, so the exception covers them; **`Pile SLS moment (kNm)` names no abutment and cites report table 4-14**, so
  by the preamble's own words it is a set-wide critical value and flagging it is correct. The replacement assertion
  names which rows must flag and which must not, so it is tighter than the one it replaces.

### Fixture 3 — `age_deck_cast` (ADR-097): seeded on a scratch branch, and ALL 15 ASSERTIONS PASSED WITH THE DEFECT PRESENT

- Scratch branch `scratch/seeded-adr097` off `p4-verification`, **deleted after the run, never pushed**. The guard
  was removed from the **single-input** band (`on_basis` forced `True` in `tools/hog_sensitivity.py`) while
  `ON_BASIS_DECK_AGES` was left untouched, so the three assertions that pin the **stacked** grid still held.
  **`tests/design/test_hog_stack_bound.py`: 15/15 green with the defect present.** ADR-096's shape exactly — the
  defect sits at a **selection** no test asserts while the arithmetic several tests do assert stays right.
- **What it would have cost**, from `docs/A14_HOG_BAND.md`'s own recorded runs: with `age_deck_cast` 28 and 60
  admitted, the single-input band's best run reads **67.0 mm against the drawing's 60 mm (+11.6 %)** in place of the
  admissible **84.6 mm (+41.0 %)**, and **A14 would have looked nearly closed**. This is plan evidence row 2 — *an
  agent told to close a gap will find the run that closes it* — and it is the reason the objective function can
  never be agreement with the report.
- **Fixed by pinning the gap the tests left:** three assertions now read `tools/hog_sensitivity.py`'s source and
  require that the single-input basis flag is still *derived* from the deck age, is never unconditionally true
  anywhere in the band, and that the band still reports what it excluded rather than dropping it silently. Pinning
  it by source rather than by re-running 432 combinations keeps it inside the suite's time budget.
- **Tests: `tests/agents/test_seeded_scope_defects.py` 18/18, `tests/agents/test_auditor.py` 36/36 (was 35),
  `tests/design/test_hog_stack_bound.py` 18/18 (was 15).**
- **Limitation, stated rather than buried.** Two of the five fixtures were already done (ADR-096's barrier factor,
  and the live instance ADR-115 found); with these three, **all five are now run**. What this does NOT establish is
  that the auditor reads every wording a future report might use — both defects found here were wording accidents
  nobody anticipated, and the honest conclusion is that a third will exist. The guard against that is the seeded
  fixture set itself, which is why these are tests rather than a one-off run.

## ADR-123 T31 / P9.3: the Extractor built as a Role, and the acceptance test made mechanical — but not yet run on a drawing (2026-12-30)

- **Decision (AI, provisional and reversible).** P9.3 is built — `pdf2bim/agents/extractor.py` (the score),
  `H.EXTRACTOR` (the role), `tools/extractor.py` (the run), `tests/agents/test_extractor.py` **40/40**. The owner's
  stated next step was agents, and this is the one of them that is **not blocked and needs nobody** (ADR-114 holds
  P9.4 behind P8.3; nothing here touches that).
- **What was already there, and this is the point of the plan's "a new agent is a new Role, not a new framework".**
  The extraction pipeline exists and is already the right shape: `pdf2bim/extract/reader.py` has Claude **propose**
  values from one drawing page, and `pdf2bim/extract/verify.py` **decides** deterministically — the quote must be in
  the page's text layer, a Calculated expression is re-evaluated from numbers that are themselves quoted, and a
  scanned page's values are rejected outright because nothing on it can be checked. **So P9.3 is not a new
  extractor.** It is that pipeline put behind a role, plus the one thing the acceptance test needed and the
  repository did not have: **a deterministic score.** Without a score, "the extractor did well" is an opinion.
- **The acceptance test, verbatim from the plan: *recall of Direct values, ZERO invented values, every silence
  raised as a query*.** Each part is now a count:
  - **Recall** — of the hand extraction's Direct values, how many the proposal reached, tagged Direct, agreeing to
    tolerance. **Reported, and deliberately NOT a pass condition.** How much of a drawing set one run should reach
    is an engineering judgement, and a threshold invented in this module would be exactly the kind of value this
    project forbids (ADR-001). `passed` is the plan's two *conditions*; recall sits beside it for the engineer.
  - **Invented — bar zero.** Decided by **provenance alone**: no quote, a quote not on the page, a number absent
    from its own quote, an expression that does not re-evaluate or that uses unquoted numbers, or a scanned page.
    A typical, remembered or standard value has nothing to quote, so it lands here **by construction**.
  - **Silent omission — bar zero.** A hand-extracted field the proposal drops and does **not** query. A blank
    flagged cell is correct and useful; a quietly absent one is the failure this role exists to prevent.
- **THE DESIGN DECISION WORTH RECORDING: a disagreement is NOT an invention.** A quoted, re-evaluated value that
  differs from the hand figure is a disagreement between **two readings of the same drawing**, and either side may
  be the wrong one — on this project the hand side has been wrong three times (ADR-100's toe reading, ADR-115's
  selection, ADR-120's unnamed setback). Counting disagreements as inventions would make the score reward
  **agreeing with the hand extraction**, which is the same defect as rewarding agreement with a design report
  (ADR-090). Disagreements are counted and listed **separately, for a person, and netted off nothing**.
- **Proposing is not writing, and that is a gap in the allowlist rather than a convention.**
  `tools/new_description.py` — the tool that would turn a proposal into a description — is **deliberately absent**
  from the role's allowlist, pinned by a test, and the run record shows the refusal when it is attempted. The
  contract also names P9.3's own two failure modes directly: *value without provenance on the page* and *silence
  not raised as a query*.
- **Tests, and the half that matters is the seeded half.** One seeded invented value **per reason** in
  `UNVERIFIABLE_REASONS`, each of which must be caught; beside them a quoted value that disagrees with the hand
  extraction, which must **not** be; a dropped-and-unqueried field that must be a silent omission beside the same
  field dropped-and-queried, which must not. A scorer that called everything invented would pass the first half of
  every one of those and be worthless, so both directions are pinned.
- **NOT DONE, AND THIS IS THE LIMITATION, STATED RATHER THAN BURIED: the Extractor has not been run on a drawing.**
  `pdf2bim/extract/reader.py` needs an `ANTHROPIC_API_KEY` and the drawing PDFs, and **no PDF is in this
  repository** — the GA sheets are attachments, not committed files. What ran here is a **REPLAY**: a proposal
  assembled from the hand description itself (40 Direct values offered back with quotes, one seeded invented value,
  one seeded disagreement, all 882 remaining fields raised as queries), which exercises the role, the harness, the
  score and the artefact end to end — **and proves nothing about how well Claude reads a drawing.** The replay's
  recall of 6.1 % is a property of the fixture and must never be quoted as a result. **The first real score needs
  a drawing set and a key, and it is the next step on this role.**
- **Nothing here carries a compliance claim** — gate 1 still stands (ADR-114), and that applies to anything this
  role or any other produces.

## ADR-124 T29: one bridge re-run end to end on the fixed pile-row reading — the rows reproduce exactly, and three things the re-run turned up (2026-12-30)

- **Decision (AI, provisional and reversible).** B12459 (SB41 WB), both spans, re-run end to end on the current
  code: `combined_actions.py` → `girder_checks.py` → `projects/B12459/compare_report.py`. Chosen because it holds
  abutment piles **A-05 … A-10 and B-05 … B-08**, all of which `docs/A10_SHARED_ABUTMENT_GROUP.md` publishes, so
  its rows are directly checkable. **The abutment rows were checked against that file before any row was read or
  quoted**, as the caveat required.
- **THE ANSWER, AND IT CLOSES THE CAVEAT: the fixed writers reproduce the published pile rows EXACTLY.** ADR-115's
  fix was pinned at unit level on synthetic input only and no bridge had been re-run; that has now been carried
  through three sessions as the oldest risk on this branch. It is closed.
  - **10 of 10 individual piles** reproduce the A10 figure **to the kilonewton** — A-05 1499.2 vs 1,499; A-06
    2890.0 vs 2,890; A-07 3034.3 vs 3,034; A-08 3088.5 vs 3,089; A-09 2914.3 vs 2,914; A-10 2060.1 vs 2,060;
    B-05 3709.6 vs 3,710; B-06 3376.9 vs 3,377; B-07 3282.9 vs 3,283; B-08 3358.2 vs 3,358, and the ULS column
    likewise, the largest difference on any of the twenty figures being **0.5 kN**.
  - **All six published comparison rows come back identical**, governing combination row names included —
    3,089 / 4,499 (A-08 SLS-S-0067 / ULS-B-0108), 2,914 / 4,260 (A-09), 3,710 / 5,833 (B-05 SLS-S-0379 /
    ULS-B-0162). The 28 hand-issued rows (ADR-103) are what the fixed code now emits by itself.
  - **A second confirmation falls out of the same run and was not looked for:** whole-pile minus head is constant
    per abutment — **294.2 / 321.3 / 334.3 kN** — and the ULS-to-SLS ratio of that difference is **exactly 1.200**
    on every one of the ten piles. That is the shaft's own weight at the permanent-load factor, which is precisely
    what the published notes state the difference is. The two readings differ by what the record says they differ
    by.
- **The schedule carries both readings on a real run**, not only on the synthetic fixture: every pile's `N` holds
  `max`, `head_max`, `head_z` and `head_element` side by side, so the choice is auditable from the schedule alone
  and `tools/pile_row_reading.py` is the single place it is made.

### Three things the re-run turned up that T29 did not ask for

**1. The SB41 WB SLS soffit row is stale in the published record, and nothing recorded that it had moved.** The
committed table and the preamble both carry **9.72 MPa, +217.8 %**. The re-run gives **7.23 MPa, +136.3 %** on the
same girder, the same combination row (SLS-S-0073) and the same **Ms\* 7,036 kNm, unchanged**. The φMu row on that
same girder *was* re-run and recorded by hand on 2026-12-16 (*mid-span φMu 17,019 vs 17,720, −4.0 %, Muo 21,407*)
— and **the re-run reproduces that hand figure exactly, to the kilonewton-metre**. So the bars change was carried
into the published record for the capacity row and **not** for the SLS stress row on the same girder.
**The cause is NOT attributed here**: several things have changed since that run (the bars, the development-length
cap, ADR-115) and which of them moves the soffit stress has not been isolated. What is established is that **the
published row does not match what the current code and the current description produce, and the difference is
2.49 MPa on a row whose benchmark is 3.06.**

**2. The two pier pile rows in the committed table were never re-issued on the head reading.** ADR-103's re-issue
covered the 28 **abutment** rows; the pier rows were not in it, and the committed table carries them on the
whole-pile basis with the A12 wall excluded and added by hand in a section below. The re-run puts them on the head
reading with the wall in the table, and the arithmetic reconciles to the kilonewton: **SLS 8,660.3 + 1,013.0 =
9,673.3 → 9,674** and **ULS 13,043.1 + 1,215.6 = 14,258.7 → 14,259**, against the committed 9,498 and 14,132.
Whether the pier rows should be re-issued is **A23's question and therefore the designer's** (T5, still open) — no
row is changed here.

**3. A PROCESS FINDING, and it is the one worth carrying forward: re-running a writer in place DESTROYS the
record.** The regenerated file is **32 lines against the committed 196**. Every hand-added update section is gone
— the 2026-12-16 bars re-run, the A12 blade-wall derivation with its full arithmetic, the A11 live-load trace, the
A23 shared-versus-worst-pile measurement — and the generated re-issue notes are one short sentence where the
hand-written ones carry ADR-106's resolution in full. **ADR-115 fixed the writers so they emit the right figure;
it did not make them emit the right report**, and nothing in the repository said so. The committed file was
restored immediately (`git checkout --`) and the re-run kept outside the repository; **no published row was
changed by this run.** Anyone re-running one of the five writers must expect to lose the appended record, and the
honest fix is for the writers to stop owning a file that is half hand-written — not attempted here.

- **Tests: none added by T29** — it ran existing tested tools and compared their output against a published file.
  That is deliberate: T29 closes no gap and verifies no engineering quantity. **It confirms the platform can
  reproduce its own published pile rows, which is exactly what it was for**, and every pile row read from today
  onward now rests on a fix a real bridge has exercised.
- **Compute: about 33 minutes of model time** for the two spans (combined actions ~13 and ~3 min, girder checks
  ~6 and ~3 min), inside the 10-to-50-minute estimate the list carried.

## ADR-125 P8.3's acceptance test restated as conservatism, PROVISIONALLY, and P8.3 built on it (2026-12-31)

- **Owner instruction, 2026-12-31:** *"I want to close all items and move to next step which is creating agents
  for design as we talk before. I am tired of repeating same circle. Write everything on repository and move on
  the agents."* ADR-114 recorded that reopening T17 was *"one sentence from him"*; this is the instruction to
  reopen it and to stop holding the stage. It is **not itself a restatement of the test**, so the restatement
  below is the AI's and is recorded as **PROVISIONAL**, pending his confirmation. The Query Register entry for
  T32 **stays open** — nothing here accepts it.

### The restatement

> **As written (held by ADR-114):** the engineers' own design must land inside the feasible set on each Super-T
> bridge.
>
> **As restated (provisional):** the platform's design must be **no less conservative than the engineers'** on
> every check the platform can evaluate, on each Super-T bridge.

- **Why this one of the three options on the table.** Option (b), membership with the failing checks as named
  exceptions, writes holes into the acceptance test and admits designs that fail a platform check into the
  feasible set — ADR-090's defect exactly. Option (c), keeping it held, is what the owner has now instructed
  against. Option (a) **relaxes nothing**: a candidate that fails any evaluated check is still never feasible,
  the limits are untouched, and the test stays falsifiable — `pdf2bim/design/engine.py::conservatism` returns
  a verdict that can and does fail.
- **What it costs.** Conservatism is a weaker claim than membership. It says the platform does not under-design
  relative to the engineers on what it can check; it does **not** say the platform would reproduce their design,
  and it is silent on every check the platform cannot evaluate. That is stated on the face of every result.
- **Reversible.** One sentence from the owner changes the test and the engine re-runs; nothing is baked into a
  description, a row or a standards entry.

### Finding 1 — the restated test is GAMEABLE on tier 1, found before it was ever quoted

- The engine evaluates in two tiers because the cost forces it to: `build_sections` is **63 s** and
  `combined_actions` **tens of minutes** (measured on B12452; the T29 record gives ~13 min for one span), and
  **both are invariant to the strand pattern**. Tier 1 is transfer, debonding, development and cover, and needs
  no actions. Tier 2 is the staged SLS stresses, minimum strength, ULS bending and shear, and needs a frozen
  actions set.
- **Every check on tier 1 improves as prestress is removed.** So a conservatism test run on tier 1 alone is
  passed by **under-designing**: on SB01 G01-01 the engine's cheapest tier-1-feasible candidate is **8 of the
  drawing's 48 strands**, which beats the engineer on all four compared checks (transfer compression 0.296
  against 1.090) and would fail serviceability and strength by a wide margin — unevaluated.
- Passing that would be **the ADR-090 defect with the sign flipped**: a design that looks better because a check
  was not evaluated. So `conservatism()` **refuses at tier 1** and says why, pinned by three assertions in
  `tests/design/test_engine.py`. A check that was not evaluated is reported as `not evaluated` and is never
  counted as passed.

### Finding 2 — "two of the five" understates it: the transfer compression check exceeds on FOUR, and the worst bridge was never named

- ADR-110, ADR-114's T17 and every restatement of T32 since have said *the engineers' own girders fail a platform
  check on **two** of the five*, naming SB41 EB 41A-S3-04 at **u = 1.07** and SB42's SLS soffit. Reading the
  **committed** `girder_checks` records rather than that sentence gives, on the transfer compression check alone:

  | Bridge | file | girders with a transfer row | u_C > 1 | worst u_C |
  |---|---|---|---|---|
  | SB01 | `B12452.girder_checks.md` | 14 | **14** | 1.09 |
  | SB02 | `B12453.girder_checks.md` | 4 | **4** | 1.10 |
  | SB41 WB | `B12459-cont.girder_checks.md` | 18 | **18** | **1.23** |
  | SB41 EB | `B12460-S3.girder_checks.md` | 4 | **4** | 1.07 |
  | SB42 | `B12461-S1.girder_checks.md` | 5 | 0 | 0.97 |

- **40 of the 45 girders, on four of the five bridges.** SB41 EB at 1.07 is the *mildest* of the four and is the
  one that was named; **SB41 WB at 1.23 is the worst and has never been named in any decision record.** SB42,
  named as one of the two, is the one bridge that **passes** transfer — its failure is the SLS soffit, which is
  a different check. Adding that, the engineers' own design fails a platform check the platform can evaluate on
  **all five**.
- **No number moved to produce this table.** It is read out of the committed records, and the engine reproduces
  SB01's 1.0901 against the committed 1.09 independently.
- **What it changes:** membership was not merely hard to meet, it was unmeetable on four bridges rather than two,
  and the figure quoted to the owner for five days understated both the count and the severity. It does not
  change the restatement — it removes the last reading on which holding the stage could have been temporary.
- **What it does NOT establish.** Whether those girders are actually overstressed at transfer is **not** settled
  here: a platform check exceeding on 40 of 45 built girders is at least as likely to be a platform-side
  modelling or input question (f'cp at transfer, the k interpolation, the transfer support positions, ADR-110's
  +2 % capacity overstatement) as a fleet of overstressed girders. **That question is open and is recorded as
  A26**, and the conservatism test is deliberately insensitive to it: it compares the platform against the
  engineer on the *same* check, so a common-mode error on that check cancels.

### Finding 3 — the fill order is not monotone, and that is a property of the search and not of the girder

- Candidates are prefixes of a stated fill order (lowest row first, outermost pair first). On SB01 G01-01 the
  transfer tension utilisation **rises** from 0.65 at n = 8 to 2.22 at n = 46 and then **falls to 0.94** at the
  drawn 48, because the drawing's debonding is attached to particular positions: a prefix switches on strands
  whose ends the drawn scheme would have debonded. Reported as `monotone_in` on every sweep.
- Consequence: a prefix sweep is **a starting point, not a design space**. Designing the debonding is not in
  v1, and v1 says so rather than producing patterns no one would detail.

### Scope of P8.3 v1, stated as a limitation rather than an approximation

- **Varied:** which of the drawing's own strand positions are active. **No position, row, spacing or section is
  invented** — every coordinate is the Direct value already in the description and the engine contributes only
  the selection, stamped on every candidate.
- **Held fixed:** member type, depth, girder lines, spacing, deck. Changing any of them changes the load
  distribution and therefore the actions, which is an envelope per candidate; the P9.0 ceiling deliberately will
  not admit one (ADR-113). That is **P8.3 v2**.
- **Nothing is compliant.** Gate 1 stands, `compliant` is None on every candidate and every sweep, and every
  output keeps *preliminary — not for construction*.
- Tests: `tests/design/test_engine.py` **24/24**.

## ADR-126 P9.4, the Design engineer role — built, and its first real run returns a finding rather than a design (2026-12-31)

- **Owner instruction, 2026-12-31:** move to the design agents. P9.4 was gated behind P8.3; ADR-125 restated
  P8.3's acceptance test provisionally and built the stage, so the gate is open and this role is built on it.
- **What it is.** A `Role` on the P9.0 harness (ADR-113), not a new framework: allowlist, forbidden-output
  contract, required artefact. Its policy is *which candidates to sweep and what to report*. It produces **no
  engineering number**: every figure in its artefact is read out of `pdf2bim.design.engine`, which reads each one
  out of the existing tested checks in `pdf2bim/design/`.
- **The two absences that carry the contract.** `tools/new_description.py` is **not** on the allowlist, so a
  candidate can never become a description — proposing is not writing (ADR-005, ADR-123). `tools/query_register.py`
  is **not** on it either, so the queries this role raises are raised *for* a person and never cleared by it
  (ADR-101). `accept_decision` is refused at `Role` construction for every role. Neither is a convention.
- **It will not design on tier 1**, and this is doubled on purpose: `engine.conservatism` refuses the *verdict*
  and `designer.design` refuses the *artefact*, because ADR-125 finding 1 is the defect most likely to reach a
  person as a plausible-looking design.
- **Every check it could not evaluate becomes a query** in the artefact, counted rather than inspected. On the
  run below that is 11 queries.
- Tests: `tests/agents/test_designer.py` **25/25**; registered in `tools/run_suite.py`.

### The first real run: SB01 (B12452) G01-01, tier 2, 2026-12-31

Frozen actions from a real `combined_actions` (**622 s**), `build_sections` cached (**63 s**), 8 candidates plus
as-drawn at step 6, **220.9 s** inside a 1,800 s ceiling. Artefact
`projects/B12452/check/2026-12-31_design_G01-01.md`; run record under `projects/B12452/agent_runs/`.

**Verdict: FAIL (`no_selection`) — the feasible set is EMPTY, and that is the honest outcome, not a failure of the
run.** No candidate passed every evaluated check, so the engine selected nothing and the acceptance test refused
to compare. ADR-125 anticipated exactly this: *no feasible candidate is a finding about the checks or the
constraints, and neither is fixed by moving a number.* The engine had one way to produce a design here — relax
the check the candidates fail — and it does not have that move.

| n strands | feasible | governing | u | failed |
|---|---|---|---|---|
| 6 | no | sls_stress | 6.123 | transfer_tension, debonding, sls_stress, uls_bending |
| 12 | no | sls_stress | 5.026 | sls_stress, uls_bending |
| 18 | no | sls_stress | 2.119 | debonding, sls_stress, uls_bending |
| 24 | no | sls_stress | 1.386 | transfer_tension, sls_stress, uls_bending |
| 30 | no | transfer_tension | 1.588 | transfer_tension, sls_stress, uls_bending |
| 36 | no | transfer_tension | 1.901 | transfer_tension, uls_bending |
| 42 | no | transfer_tension | 2.027 | transfer_tension, transfer_tension_bonded |
| **48 (as drawn)** | no | **transfer_compression** | **1.090** | **transfer_compression only** |

### Finding 1 — the engineer's own girder fails ONE check, by 9 %, and passes every other one with margin

On the as-drawn 48 strands: transfer compression **1.090** is the only failure. Beside it, SLS stress **0.679**,
SLS stress with thermal **0.079**, ULS bending **0.887**, placement cover **0.836**, minimum strength **ok**,
debonding **ok**, development **ok**. Shear was **not evaluated** (`design.girder_options.aggregate_size`
missing) and is therefore not counted as passed.

**Read with ADR-125 finding 2 this is close to conclusive about where to look.** The same check exceeds on
**40 of 45 girders across four of the five bridges** (SB01 1.09, SB02 1.10, SB41 WB 1.23, SB41 EB 1.07), and on
the one girder taken through the full check set it is the *only* thing between the engineers' design and
feasibility. A check that a whole fleet of built girders fails, while every other check on those girders passes,
is far more likely to be a **platform-side modelling or input question** than a fleet of overstressed girders.
**That question is A26 and it is now the highest-value engineering item on the platform's side.** It is not
settled here and no figure was moved toward it.

### Finding 2 — at tier 2 the search order's non-monotonicity is disqualifying, not just untidy

ADR-125 finding 3 measured it on the transfer side. At tier 2 the sweep is non-monotone in **five** checks
(`transfer_tension`, `transfer_tension_bonded`, `sls_stress`, `sls_stress_thermal`, `uls_bending`), and the
consequence is sharper than "untidy": **no prefix of the fill order is detailable on this girder.** From n = 24 to
46 the prefixes fail transfer tension because they switch on strands whose ends the drawn debonding scheme would
have debonded; below n = 24 they fail SLS and ULS. The window is empty **for the search order**, which is not the
same as empty for the design.

**Consequence for P8.3 v2:** the debonding pattern is a design variable and must be designed with the strand
count, not inherited from the drawing position by position. Until it is, a prefix sweep cannot be expected to
contain a feasible design on a girder whose drawn scheme debonds, and the engine says so on every sweep rather
than returning an empty set without explanation.

### Finding 3 — a full step-2 sweep does not fit the ADR-113 ceiling, measured

`checks_along` is **32 s** per candidate (SB01, 14-girder bridge). A full step-2 sweep of the 48-position pattern
is 25 candidates ≈ **800 s**, against the harness's **600 s** default. The run above used step 6 (9 candidates,
221 s) and an explicitly raised 1,800 s ceiling.

- The ceiling is **not** raised in `DESIGNER_CEILING_S`, which stays at the conservative 600 s default. A design
  sweep that needs more is a decision taken per run, as ADR-113 requires, and a run that exceeds it is stopped and
  recorded rather than silently spending.
- **A bisection over strand count was considered and rejected**: it assumes monotonicity in the governing check,
  and finding 2 measured that the sweep is non-monotone in five of them. A faster search built on an assumption
  the data contradicts is the ADR-096 shape — arithmetic that is right about the wrong selection.

## ADR-127 The unanswerable designer items move to a standing register, and the platform stops waiting on any of them (2026-12-31)

- **Owner, 2026-12-31:** *"I am tired of repeating same circle."* He is right, and it was a defect in how the
  daily list worked rather than in the engineering: three items had been re-issued for between two and twelve
  consecutive days, with the same figures each time, because the list treated *open* as *must appear today*.
- **`docs/STANDING_DESIGNER_REGISTER.md`** now holds them, with every measurement needed to answer each in one
  place. The daily list carries a single line pointing at it instead of restating them. An item moves there only
  when every measurement on the platform's side is exhausted, and leaves only when he answers.
- **Nothing is assumed in the meantime** and every affected row stays on its conservative reading; the register
  gate is untouched.
- **The platform no longer blocks on any of them.** Where an item blocked a stage, the stage either proceeds on a
  provisional restatement that relaxes nothing (P8.3 under ADR-125) or carries the limitation in full on every
  output (gate 1). **Blocking is no longer a state this project enters** — the two things that remain are
  *answered provisionally, marked provisional* and *limitation carried and stated*.

## ADR-128 The girder aggregate size is a designer item, not an extraction item (2027-01-01)

- **T36 had been listed as the cheapest item on the whole list** — *one Direct value from the drawings, 30
  minutes.* It was measured on 1 January rather than attempted, and **it is not on the drawings on any bridge in
  this set.** The five SB bridges carry `design.girder_options.aggregate_size` as **Missing — Flagged** with
  drawing 0700 naming **TfNSW D&C B80** in place of a number; **B12452 (SB01) has no entry at all**, on the one
  bridge the first design run was made on; B12626's 14 mm Direct and BR13A's 20 mm Assumed are other bridges.
- **Moved to `docs/STANDING_DESIGNER_REGISTER.md` as S-7** under ADR-127's rule: every measurement on the
  platform's side is exhausted and what is left is one value that is the designer's.
- **Not done, and not to be done later either:** reading a size out of B80 and recording it as extracted
  (external-standard lookup presented as extraction), or copying B12626's 14 mm across (cross-project reuse).
- **Consequence carried in full:** the shear and torsion check stays *not evaluated* on **every** design candidate
  of every design run until he answers. A design that passes everything else still has an unchecked check, and
  every artefact says so.
- **Still ours:** recording B12452's absent entry as Missing — Flagged against 0700, so the artefact's query
  points at a sheet rather than at nothing. **No engineering number moves.**
