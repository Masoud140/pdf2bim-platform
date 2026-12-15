# Queries for the design engineer — Sydney Gateway bridges

Raised 2026-12-15. These are questions about the **design reports**, not about the drawings: each one is a
definition or a model assumption that we cannot settle from the documents we hold, and each one is currently the
largest remaining cause of a difference between the platform's results and the report's.

Every figure below is a measured platform run, recorded in the per-bridge comparison reports under
`projects/<id>/model/`. Nothing has been adjusted to suit a report value.

Reports referred to: **RPT-000001 rev E** (SB01, SB02, SB03) and **RPT-410001 rev D** (SB41 EB, SB41 WB, SB42, SB43).

**Owner decision 2026-12-16: these are not being sent to the design engineer for now — the owner is settling Q1, Q2 and Q3 from the report and drawings himself.** A self-check pack was issued to him the same day (Word document, not committed: generated output): every report-vs-platform result in the set, the arithmetic that narrows each query (implied phi, implied nominal at phi = 0.8, the report's own printed utilisation; the 3.16 / 24 MPa limits against f'cp), and the report tables and drawing sheets to open for each. Nothing in it is new engineering — it is the recorded runs plus arithmetic shown in full.

---

## Q1 — Is the girder capacity in the report tables the nominal Mu or the design capacity phiMu?

**ANSWERED 2026-12-16 from the engineer's own SB01 program output: it is phiMu** (`0.8 x 21,518.3 = 17,214.7`; report 17,218). The remaining gap is a real nominal-capacity difference (platform 18,082 vs 21,518); likely cause the girder bottom reinforcement missing from the platform description (to be read from the drawings). See CURRENT_STATUS.md 2026-12-16.

**Tables:** 4-6 (RPT-000001), 4-27, 4-29, 4-31 (RPT-410001).

**Why it matters.** This is the single largest and most repeated difference across the whole set. Read as a design
capacity the platform is 12 to 18 per cent below the report on every bridge; read as a nominal capacity it is a few
per cent above, on the same girders and the same runs.

| Bridge | Girder | Report | Platform phiMu | vs report | Platform Muo (nominal) | vs report |
|---|---|---|---|---|---|---|
| SB01 | G01-02 | 17,057 | 14,470 | −15.2 % | 18,076 | **+6.0 %** |
| SB02 | G02-02 | 17,057 | 14,002 | −17.9 % | 17,503 | **+2.6 %** |
| SB41 EB | 41A-S3-04 | 13,725 | 11,852 | −13.6 % | 14,877 | **+8.4 %** |
| SB42 | 42-S1-05 | 15,726 | 13,484 | −14.3 % | 16,660 | **+5.9 %** |
| SB41 WB | 41B-S1-09 | 17,720 | 15,117 | −14.7 % | 18,936 | **+6.9 %** |

All moments kNm. An independent hand check to the AS 5100.5 Cl 8.1.8 approximate method agrees with the platform's
own figure to within 2 to 4 per cent (`tools/phimu_hand_check.py`, `projects/B12461/model/PHIMU_SLS_NOTE.md`), so the
platform's capacity itself is not in doubt — only which quantity the table reports.

**Please confirm:** (a) whether those table columns are Mu or phiMu, and (b) the capacity reduction factor used, and
whether it varies along the girder.

**What we do with the answer.** If the tables are Mu, the comparison is already close and we requantify every bridge
on that basis. If they are phiMu, we have a real capacity discrepancy to chase and will extend the independent hand
check to all five girders.

---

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

**Also relevant to our side.** The platform's prestress losses are still generic development inputs (jacking force,
ages, environment), not the drawings' own values, so some of this difference is ours. We are replacing them with the
printed jacking force and ages where they are given. The combination and the limit basis we cannot derive.

---

## Still open from earlier, lower priority

| # | Query | Where |
|---|---|---|
| Q4 | Pile soil springs — the geotechnical appendix has not been supplied, so pile moments (−44 to −53 %) are not benchmarkable at all | all bridges with piles |
| Q5 | SB42 transfer-stress basis | `projects/B12461/model/COMPARISON_REPORT.md` |
| Q6 | MC80 bearing figure that appears to be a typo | RPT-410001 |
| Q7 | SB01 travel-lane widths, for the HLP400 lane-line positions (drawing 000101 shows the diagram but does not dimension them) | SB01 |
| Q8 | SB41 WB stress bar UTS (not on the drawings), and the report's hogging envelope 3.5–10 m from the pier, where we reach a utilisation of 1.90 | SB41 WB |

---

## How to read our figures

Every platform run is marked **indicative**. Soil springs, bearing elastomer, temperatures, wind and prestress losses
are still generic development inputs; the standards values in the platform are code-extracted and unverified; and no
run is a statement that a bridge is safe or compliant. The figures are offered to locate differences, not to
contradict a design.
