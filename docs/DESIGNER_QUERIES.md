# Queries for the design engineer — Sydney Gateway bridges

Raised 2026-12-15. These are questions about the **design reports**, not about the drawings: each one is a
definition or a model assumption that we cannot settle from the documents we hold, and each one is currently the
largest remaining cause of a difference between the platform's results and the report's.

Every figure below is a measured platform run, recorded in the per-bridge comparison reports under
`projects/<id>/model/`. Nothing has been adjusted to suit a report value.

Reports referred to: **RPT-000001 rev E** (SB01, SB02, SB03) and **RPT-410001 rev D** (SB41 EB, SB41 WB, SB42, SB43).

**Status 2026-12-21: Q4 is ANSWERED (see below), and one short follow-up Q4b is raised from the answer.**

**Status 2026-12-17.** **Q1 is closed** — answered from the engineer's own SB01 program output (the report column is phiMu), and the capacity gap behind it has since closed to within a few per cent on four of the five bridges by adding the girder reinforcement from the drawings. Q1 has been moved to the closed section at the foot of this file and is **not** part of what goes out. **Outstanding: Q2 and Q3** (plus the lower-priority Q4-Q8).

**Owner decision 2026-12-16, still standing: these are not being sent to the design engineer for now — the owner is settling Q2 and Q3 from the report and drawings himself.** A self-check pack was issued to him on 2026-12-16 (Word document, not committed: generated output): every report-vs-platform result in the set, the arithmetic that narrows each query (implied phi, implied nominal at phi = 0.8, the report's own printed utilisation; the 3.16 / 24 MPa limits against f'cp), and the report tables and drawing sheets to open for each. Nothing in it is new engineering — it is the recorded runs plus arithmetic shown in full.

---

## Outstanding

## Q2 — SB42, girder 42-S1-05: is the 1,716 kN shear for this girder at the abutment A end, and how is the curved abutment supported in your model?

**Table:** 4-29 (RPT-410001 rev D).

**Why it matters.** Shear agrees on every other bridge in the set — +5.8 % (SB01), −7.0 % (SB02), +1.8 % (SB41 EB),
+7.4 % / −0.6 % (SB41 WB simply supported / continuous). SB42 alone reads **+40.1 %**: the platform gives 2,404 kN
against the report's 1,716 kN. Because the other four agree, this is not a difference in how shear is reported.

We first assumed the report quoted shear at a critical section some distance from the support. That does not hold.
The platform's 2,404 kN is at the girder end (chainage 559.988, mid-span at 574.4, span about 28.87 m), and taking V
inwards:

| Distance from the support | V (kN) | vs report |
|---|---|---|
| 0 (the end) | 2,404 | +40.1 % |
| 1.0 m | 2,237 | +30.4 % |
| 2.0 m | 2,071 | +20.7 % |
| 4.13 m | 1,716 | 0 |

(Linear fall from the support, approximate — the envelope is not a uniform load.) **Correction 2026-12-16:** the span of 42-S1-05 is 31.279 m (platform bearing chord; the engineer's model has 31.283 m), not the 28.87 m taken from the chainage difference, so the 4.13 m reads about 4.5 m; the fraction of the span (0.14) and the conclusion are unchanged. A critical section one or two
effective depths in still leaves 21 to 30 per cent. V only reaches the report's value 4.13 m from the support,
0.14 of the span.

**What we suspect.** Abutment A is curved (R 154.089 m). The platform models it with a straight support line through
the end bearings, which leaves the middle bearings up to about 80 mm off that line. The concurrent torsion at this
girder end is large (T = 1,571 kNm at chainage 561), so the end region is exactly where two models would diverge.

**Please confirm:** (a) that 1,716 kN is for girder 42-S1-05 at the abutment A end, (b) how abutment A is supported
in your model — individual bearing supports on the arc, or a straight support line — and (c) whether the value
includes a torsion contribution.

---

## Q3 — What SLS combination, and what is the basis of the 3.16 MPa limit?

**Tables:** 4-28, 4-30, 4-32 (RPT-410001); 4-4 (RPT-000001).

**Why it matters.** The SLS soffit stress is the one quantity we cannot compare at all. Against the report the
platform reads −93 % (SB41 EB), +180 % (SB42) and +218 % (SB41 WB simply supported) / −112 % (continuous). Those
swings are too large to be a modelling difference; they say the two are not the same quantity.

Two things are missing from the report for us to reproduce it:

- **the combination** the tabulated SLS stress is taken at — the report does not print it, and the sign and magnitude
  depend heavily on which one it is;
- **the basis of the 3.16 MPa limit** — whether it is a cracking limit, a decompression check, or a permissible
  tension, and against which concrete strength and age.

There is a related open item: on SB41 EB the report's table 4-32 gives a transfer compression limit of 24 MPa, which
is 0.6 × 40, while drawing 0700 gives f'cp = 35 MPa for that girder. We read the limit as 20.9 MPa. **Which f'cp
applies at transfer?**

**SHARPENED 2026-12-22 — this one is a pass/fail, not a provenance footnote.** The platform's transfer compression
on 41A-S3-04 is **22.46 MPa**, and that figure does not move with your answer. The limit does, and it straddles it:

| f'cp | Clause factor | Limit | Platform 22.46 MPa | Verdict |
|---|---|---|---|---|
| **35** — drawing 0700, tagged Direct | 0.6 (triangular) | 21.00 MPa | utilisation **1.070** | **FAILS transfer** |
| **40** — implied by the report's 24 MPa | 0.6 (triangular) | 24.00 MPa | utilisation 0.936 | passes |
| 35 | 0.5 (uniform) | 17.50 MPa | utilisation 1.283 | fails |
| 40 | 0.5 (uniform) | 20.00 MPa | utilisation 1.123 | fails |

So SB41 EB passes the transfer check on exactly one of the four readings — the report's implied f'cp 40 with the
triangular factor — and fails on the value the drawings actually print. One of three things is true and only you can
say which: the drawing's 35 is superseded, or the report's 24 was taken at the wrong strength, or the girder is
genuinely close at transfer and the platform's 22.46 MPa is the number to look at. **Nothing is adopted either way,
and the platform keeps reading 35 from the drawing.**

Note that the clause factor itself (`AS5100.5:transfer:compression_limit`, 0.5 uniform / 0.6 triangular) is a
**transcribed-unverified** standards entry — so this check needs *both* this answer and the licensed AS 5100 folder
(gate 1) before it means anything. The two T6 items are coupled.

**Also relevant to our side.** The platform's prestress losses are still generic development inputs (jacking force,
ages, environment), not the drawings' own values, so some of this difference is ours. We are replacing them with the
printed jacking force and ages where they are given. The combination and the limit basis we cannot derive.

---

## Q4 — SB42, girder 42-S1-05: at what stage does the deck act compositely in your SLS soffit-stress check?

**Tables:** 4-28, 4-30 (RPT-410001); drawings 0700 / 0724.

**Why it matters.** This is now the only term left large enough to carry the SLS difference, and it is a definition,
not a calculation. Measured at mid-span of 42-S1-05 (`tools/sls_stress_split.py`, every figure a run of the same
tested staged-SLS engine that produces the platform's reported value, which it reproduces exactly):

| Term | Soffit stress (tension +) |
|---|---|
| prestress alone | −24.08 MPa |
| + 3,932 kNm of self weight and wet deck, on the **girder alone** | −9.95 MPa |
| + 7,099 kNm of the SLS envelope, on the **composite** section | +6.28 MPa |
| + temperature gradient and deck differential shrinkage | **+7.13 MPa** |
| Cl 8.6.2.1 limit, 0.5 √ min(f'c 60, f'cp 40) | 3.16 MPa |

The soffit section modulus of the composite section is **+43.3 %** on the girder's own (437.5 against
305.3 × 10⁶ mm³), so which stage carries the 3,932 kNm is worth a great deal. Carrying the whole 11,031 kNm on the
composite section gives **+1.13 MPa** (inside the limit); the platform's split gives +7.13; all of it on the girder
alone gives +15.57. The platform sits **5.14 MPa** above the composite-only bound, against an exceedance of
3.97 MPa — so the staging basis alone spans the whole remaining difference.

The two causes already measured and ruled out: the SLS **combination** is not it (your PE + Transient + 0.7 Thermal
gives 98.9 % of the platform's envelope, HLP-only traffic 96.6 %), and the **prestress losses** are not it either —
the full A09 sensitivity band on this girder (1,083.8 to 1,125.7 MPa mean effective strand stress) moves the soffit
stress by only **0.89 MPa**.

**What we need.** In the SLS stress check behind tables 4-28 / 4-30: (a) which load stages are taken on the girder
alone and which on the composite section, and (b) the total depth and section properties you used at mid-span — your
program listing shows 1,745 mm (230 over the girder) where the platform reads 200 deck + 85 haunch = 1,800.

**Update 2026-12-21 — (b) is now measured, and it is not the cause.** `tools/sls_depth_band.py`
(`tests/design/test_sls_depth_band.py` 10/10) re-lays the overlay on the platform's own captured station and
re-runs the same staged-SLS engine. Both readings put the girder at the same 1,515 mm, so the whole difference is
the 55 mm of overlay. Your listing gives the total and the overlay but not how the overlay splits between deck and
haunch, so three readings were run to bracket it:

| Reading of "230 mm over the girder" | Composite Zb (×10⁶ mm³) | Soffit stress | vs the platform |
|---|---|---|---|
| Platform: deck 200 + haunch 85 = 1,800 | 437.47 | +7.129 MPa | — |
| deck 200 + haunch 30 | 419.17 (−4.2 %) | +7.796 MPa | **+0.668** |
| deck 230 + haunch 0 | 420.23 (−3.9 %) | +7.805 MPa | **+0.676** |
| deck 145 + haunch 85 | 413.69 (−5.4 %) | +7.884 MPa | **+0.755** |

A shallower section has a smaller lever arm, so the depth moves the soffit stress the **wrong way**: on every
reading of the split, adopting your depth makes the platform's exceedance **worse**, from 3.97 MPa to 4.63–4.72 MPa.
The band is only 0.088 MPa wide, so the split between deck and haunch barely matters either. **The depth is
therefore ruled out as a cause of the SLS difference** — it is still worth confirming for the record, but it cannot
carry the gap.

That leaves **(a), the staging split, as the only candidate still large enough** — the combination, the losses and
now the depth are all measured and ruled out. Mnc and Ms were held at the platform's values in the table above, so
this isolates the depth effect; a thinner haunch is also slightly less haunch dead load, which would reduce the
tension a little, so the figures are an upper bound in the tensile direction.

The platform's own treatment — girder self weight and the wet deck on the bare girder, everything after the deck
hardens on the composite section — is the conventional one and has not been changed. Nothing here is adopted: the
split is yours to state.

## Q4 — ANSWERED by the owner, 2026-12-21

**His answer, as given (Word document, `Answer2.docx`; the design-file screenshot it carries is a FactorySoft /
ASBD "User Defined PC Beam" dialog, shape library name "Super-T T4 Open"):**

> **(a)** in the report it is stated "The maximum steel stress increment SLS at transfer is presented in
> Table 4‑28". When it is said at transfer that means non composite section.
> Before table 4-30 it is stated: "The critical ULS combinations includes the loads and load factors defined in
> Section 2, with the critical combination PE + road traffic loads + wind load (35m/s) and includes the
> following: …" when it is said ULS it means composite section.
>
> **(b)** In the design file it is used the below [section dialog]. Total depth: 1515 + 230 = 1745 mm.

**What this settles.**

1. **The staging convention is the platform's own.** Transfer on the non-composite section, in-service on the
   composite section, is exactly what the platform does: girder self weight and the wet deck on the bare girder,
   everything after the deck hardens on the composite section. **So the staging split is NOT the explanation of
   the SLS difference** — the candidate that carried 5.144 MPa is withdrawn, not confirmed.
2. **(b) confirms the depth**, 1,515 mm girder + 230 mm overlay = 1,745 mm, and the girder depth matches the
   platform's exactly. T1 had already measured that the 55 mm of overlay is worth +0.67 to +0.76 MPa and moves
   the gap the WRONG way, so this closes (b) with no change to any platform number.
3. His section is given explicitly — coordinates, 1,515 mm deep, top flange tips at ±1,115.5 / +1,123.5 mm — so
   it is available as a Direct comparison against the platform's girder section whenever that is wanted.

**What it opens, and it is now the whole SLS row.** Every candidate is now measured and ruled out: the limit
(settled, Cl 8.6.2.1), the combination (98.9 % of the platform's envelope), the losses (A09 band, 0.894 MPa), the
depth (T1, +0.67 to +0.76 MPa and the wrong way) and now the staging split (his convention is ours). Nothing is
left that could carry a 3.97 MPa exceedance. **That points away from a modelling difference and at the comparison
itself**, and his own wording is what points there: he describes table 4-28 as a *steel stress increment, SLS at
transfer*, and the text before table 4-30 as *ULS combinations*. The platform's comparison file takes 3.15 MPa
from table 4-30 as a **concrete soffit tensile stress** against a 3.16 MPa limit.

### Q4b — the one follow-up, and it is short

**Is table 4-30's 3.15 MPa a concrete soffit tensile stress, and under which combination?**

The two readings of your answer disagree and we cannot settle it from the document:

- the limit beside it, **3.16 MPa, is exactly 0.5√40** — a Cl 8.6.2.1 *serviceability* cracking limit, which is
  what the platform compares against and which is why the row was read as an SLS concrete stress;
- but the text you quote before that table describes **ULS** combinations, and a concrete tensile stress is not
  normally checked at ULS.

So either (i) 4-30 is an SLS concrete stress table and the ULS sentence belongs to a neighbouring table, in which
case the platform is comparing the right quantity and the SLS gap has no remaining explanation at all and becomes
a genuine open question; or (ii) 4-30 is not a concrete soffit stress, in which case **the platform has been
comparing against the wrong quantity for the whole of A08** and the −112 % to +218 % spread is not a gap.

Case (ii) is the more likely reading of a +180 % difference on one row while every other row on the bridge agrees
within a few per cent, but it is yours to state, not ours to assume. **Which table, if any, carries the in-service
SLS concrete soffit stress at mid-span?** Nothing will be changed either way until you say.

## A23 / T5 — PARTLY answered by the owner, 2026-12-21

> These load as mentioned in the table are at the top of the piles. But there is high chance they are not updated
> based on latest changes but it should be close to the actual results.

**Closed by it:** the reading location. The table is at the pile head, which is where the platform already reads
(`pile_head_axial`, now pinned by `tests/model/test_pile_head_axial.py` 9/9). No platform number changes.

**Recorded by it:** drawing 0201 table 1 is a **soft benchmark** — possibly not updated, only "close". So the pile
rows cannot be closed tighter than that, and the last few per cent against table 1 are not worth chasing. ADR-094.

**REFRAMED 2026-12-22 by measurement — and the leaning has reversed (ADR-101).** Yesterday this was put to you as
a free choice between SHARED and WORST-pile, with your "should be close" pointing at shared. The A10 runs
(ADR-100) have since tested the same table at the **abutments**, where it gives its values per pile RANGE, so each
range is a direct test of what the tabulated number is. Three ranges, both limit states, pile-head axial:

| Range | Table 1 SLS/ULS | Worst pile | Range total ("shared") | Mean per pile |
|---|---|---|---|---|
| A-01..A-08 (8 piles) | 4,686 / 6,606 | **−34.1 % / −31.4 %** | +324 % / +355 % | −46.9 % / −43.2 % |
| A-09..A-13 (5 piles) | 3,702 / 4,931 | **−21.3 % / −13.6 %** | +162 % / +201 % | −47.6 % / −39.9 % |
| B-05..B-10 (6 piles) | 5,189 / 7,840 | **−28.5 % / −25.6 %** | +275 % / +275 % | −37.5 % / −37.5 % |

A shared or total reading is out by a factor of 2.6 to 4.6 on every range — not a difference of interpretation but
an impossibility. **At the abutments table 1 can only be a per-pile value.**

So the question to you is no longer "which of the two", and it is still one word:

> **Is drawing 0201 table 1 a per-pile value at the PIER as well as at the abutments — yes or no?**

If yes, the pier rows' +37 to +50 % is a real over-read, and its cause is already identified and is **ours to fix,
not yours**: a per-pile envelope at a pier is an upper bound by construction (ADR-094 — the four P2 piles carry
3,149 kN in total under the governing state while their separate envelopes sum to 7,042 kN). If no — if the pier
rows are tabulated differently from the abutment rows — we need to know that, because nothing else in the set says
so. The rows stay on the conservative worst-pile reading until you answer, and no number has moved.

## Still open from earlier, lower priority

| # | Query | Where |
|---|---|---|
| Q4 | Pile soil springs — the geotechnical appendix has not been supplied, so pile moments (−44 to −53 %) are not benchmarkable at all | all bridges with piles |
| Q5 | SB42 transfer-stress basis | `projects/B12461/model/COMPARISON_REPORT.md` |
| Q6 | MC80 bearing figure that appears to be a typo | RPT-410001 |
| Q7 | SB01 travel-lane widths, for the HLP400 lane-line positions (drawing 000101 shows the diagram but does not dimension them) | SB01 |
| Q8 | SB41 WB stress bar UTS (not on the drawings), and the report's hogging envelope 3.5–10 m from the pier, where we reach a utilisation of 1.90 | SB41 WB |

---

## Closed

### Q1 — Is the girder capacity in the report tables the nominal Mu or the design capacity phiMu? — CLOSED 2026-12-17

**Answer (2026-12-16), from the engineer's own SB01 program output: it is phiMu** (`0.8 x 21,518.3 = 17,214.7`; report
17,218). So the comparison basis is settled and no question goes to the designer.

**What happened to the gap.** On that basis the platform read 12 to 18 per cent low on every bridge. The cause was the
girder bottom reinforcement, absent from the platform descriptions: the drawings carry it (DRG-0654 for SB01, 0724 /
410766 for SB42 and SB41), and with those bars Direct in the descriptions the gap closes (runs recorded in each
`projects/<id>/model/COMPARISON_REPORT.md`, 2026-12-16):

| Bridge | Girder | Report | Platform phiMu, bars in | vs report | Before the bars |
|---|---|---|---|---|---|
| SB01 | G01-02 | 17,057 | 17,725 | +3.9 % | −15.1 % |
| SB42 | 42-S1-05 | 15,726 | 16,873 | +7.3 % | −14.3 % |
| SB41 EB | 41A-S3-04 | 13,725 | 14,249 | +3.8 % | −13.6 % |
| SB41 WB | 41B-S1-09 | 17,720 | 17,019 (simply supported) / 17,521 (continuous) | −4.0 % / −1.1 % | −14.7 % |
| SB02 | G02-02 | 17,057 | not re-run — bars need drawing 0655 | — | −17.9 % |

All moments kNm. The residual few per cent sits with the engineer's strand property (Q-item on fpb 1,695 / E 205
against the report's 1,860 / 195), axial load, deck bars and section depth — differences in his model's inputs, not in
the platform's capacity method. An independent hand check to the AS 5100.5 Cl 8.1.8 approximate method agrees with the
platform's own figure to within 2 to 4 per cent (`tools/phimu_hand_check.py`,
`projects/B12461/model/PHIMU_SLS_NOTE.md`).

Nothing here was tuned to a report figure: the only change was reading reinforcement off the drawings into the
descriptions.

## How to read our figures

Every platform run is marked **indicative**. Soil springs, bearing elastomer, temperatures, wind and prestress losses
are still generic development inputs; the standards values in the platform are code-extracted and unverified; and no
run is a statement that a bridge is safe or compliant. The figures are offered to locate differences, not to
contradict a design.


## Q5 — the abutment above the sill, and the fill on it (raised 2026-12-25, ADR-107)

Raised by T8, the attribution of the abutment pile under-read. The platform's pile axial force at every Sydney
Gateway abutment reads 28 to 40 % below drawing 0201 table 1, and the bearing seats there sit **4.96 to 6.11 m
above the top of the sill the model carries**. That much abutment — the Ø900 / Ø1200 column extensions and the
headstock — is in neither our model nor the comparison. On SB01 and SB02, where the seat sits on the sill and
there is nothing above it, the under-read is only 4 to 18 %.

1. **What is the abutment sill length and section** on each of the six Sydney Gateway abutments?
   `headstock.length` is absent from all six descriptions, so the weight above the sill cannot be totalled and we
   will not invent the dimension. This is the one input that turns a bound into a number.
2. **Does the reinforced soil wall carry its own fill, or does fill bear on the buried abutment sill?** This
   decides whether the large term is real at all: the column extensions are certain either way, but they are only
   4 to 14 % of the gap, while fill on the sill would carry 35 to 86 % of it.
3. **Does your table 1 pile value include the abutment above the sill and the fill on it?** If it does and ours
   does not, most of the abutment under-read is a completeness gap of exactly the kind A12 closed at the piers —
   a like-for-like difference, not a model error.

Nothing has been adopted and no comparison row has been changed on the strength of this: the figures are a bound
with the fill density Assumed (D-1, 20 kN/m³ against the 22 the descriptions' own notes cite from report table
2-4). See `docs/A10_ABUTMENT_STACK.md`.

## Q6 — which SLS pile value governs at SB01 B1 and SB02: the drawing or your report table 5-5? (raised 2026-12-26, ADR-108)

Raised by T10. On SB01 and SB02 — the two bridges where nothing sits above the sill, so Q5's explanation cannot
apply — **every ULS pile row agrees with drawing 0201 table 1 within 4.2 to 5.5 %**, and the whole of the
apparent under-read is in the SLS rows (−5.5 to −25.0 %). Two things about the SLS side do not add up, and both
are on the benchmark's own numbers:

- table 1's ULS value is **4,210 kN at both SB01 abutments** and its ULS moments differ by 6 kNm, so the drawing
  treats A1 and B1 as the same structure — yet its SLS values differ by **700 kN (25.1 %)**. Our model's own
  ULS/SLS ratio is 1.530 at A1 and 1.529 at B1, and its permanent load path at the two abutments is symmetric to
  0.4 %;
- each description already records a second value for the same quantity, from **report table 5-5**: SLS 3,573
  (SB01 A) / 3,515 (SB01 B) / 3,281 (SB02). The drawing agrees with the report at SB01 A1 (−2.3 %) and
  disagrees at the other three by 12 to 21 %.

1. **Which value governs at SB01 B1 and at both SB02 abutments — drawing 0201 table 1 (2,791 / 2,713 / 2,885) or
   report table 5-5 (3,515 / 3,281 / 3,281)?** Our figure reads −5.5 % against one and −25.0 % against the other,
   so this single answer decides whether SB01 has a residual gap at all. If table 5-5 governs, we under-read by a
   consistent 25 to 29 % at all four abutments and the gap is real, uniform, and ours to pursue.
2. **Why is table 1's SLS value 700 kN higher at SB01 A1 than at B1 when its ULS value is 4,210 kN at both?** If
   A1's SLS figure covers a load case or a construction stage that B1's does not, it is not the quantity our
   in-service SLS envelope should be set against.
3. **Is table 1's SLS value at these abutments derived from the ULS value rather than from an SLS analysis?**
   4,210 / 1.2 = 3,508, which is 0.5 % from A1's 3,491. That is an observation about two numbers and is not
   evidence on its own, but it would explain a ratio of 1.206 on one row and 1.508 on its twin, and it can be
   answered in a word.

Nothing has been adopted and no comparison row has been changed. See `docs/T10_SB01_ABUTMENT.md`.

---

## Sent as one letter, 2026-12-26

Q4b, Q5, Q6, the pier per-pile question (A23) and T6's two engineering items (the SB41 EB transfer f'cp and the
fpb / E provenance) were consolidated into **`docs/QUERY_LETTER_2026-12-26.md`** — one document, six questions,
ordered cheapest-to-answer first, each stated with the evidence that prompted it and each answerable in a word or
a line. The letter asks the designer to agree with nothing: where our figure differs from his we have left our
figure alone and asked which quantity his is.

The two items that are **not** the designer's are deliberately absent from it: the location of the licensed
AS 5100 folder (gate 1, the owner's to supply, and nobody else can) and the acceptance of §3 of
`docs/P9_AGENT_IMPLEMENTATION_PLAN.md` (the owner's decision).

---

## ALL SIX CLOSED UNANSWERED, 2026-12-26 (ADR-110)

Owner instruction: no access to the designer in this period, close the questions for this bridge set. **Closed as a
queue, not as engineering — not one has been answered.** Each was closed on the reading the platform already
carried, with the resulting difference converted from a pending query into a permanent stated limitation. Nothing
was adopted: no value accepted, no description written, no comparison row changed.

| Query | Closed on | Carried forward as |
|---|---|---|
| **A23** — pier per-pile? | worst pile (the conservative reading) | pier **+37 to +50 %**, unresolved scope difference |
| **Q6** — which SLS pile value? | both: table 1 **and** report table 5-5 | SB01 / SB02 **−25.0 to −28.8 %** against the report |
| **Q5** — the abutment above the sill | sill only; fill **not counted** | **−13.6 to −38.3 % ULS**, only the column term certain |
| **Q4b** — the SLS soffit stress table | 4-30 as a concrete soffit stress | **SB42 unexplained 3.97 MPa exceedance; no SLS claim made** |
| **T6** — which f'cp at transfer | **35 MPa**, Direct DRG-0700 | **SB41 EB 41A-S3-04 FAILS transfer, u = 1.07** |
| **A18** — the strand property | **fpb 1,860 / Ep 195,000**, Direct, two sources | **+2 % capacity overstatement**, stated not corrected |

**Every one reopens the moment the designer answers**, and `docs/QUERY_LETTER_2026-12-26.md` is the letter that asks
them, kept ready to send. Closing was a scheduling decision, not a finding. See `docs/QUERY_CLOSURE_2026-12-26.md`
and `docs/VERIFICATION_STRATEGY.md` §7.

**Not closable by any reading, and not the designer's:** gate 1, the licensed AS 5100 folder (63 unverified
standards entries — no compliance claim is possible until it exists), and A13, the geotechnical report (every pile
moment stays outside comparison).

