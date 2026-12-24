# B12460 (SB41 EB) — platform vs design report RPT-410001 rev D

Runs `E1, E2, E3, E4` (spans 1-4; ADR-062). INDICATIVE: missing inputs are the generic proposals D-1 (soil springs, bearing elastomer, temperatures, wind, losses); standards entries unverified; HLP400 transcribed-unverified.

| Item | Report / drawing | Source | Platform | Where | Difference | Note |
|---|---|---|---|---|---|---|
| Girder ULS sagging moment M*, largest of the bridge (kNm) | 9,023 | report table 4-31 (41A-S3-04) | 10,304 | 41A-S3-04 ULS-B-0156 | +14.2 % |  |
| 41A-S3-04 ULS M* (kNm) | 9,023 | report table 4-31 | 10,304 | ULS-B-0156 | +14.2 % |  |
| 41A-S3-04 ULS V* (kN) | 2,005 | report table 4-31 | 2,041 | platform: largest |V| along the girder | +1.8 % | report value is the design shear at its critical section; definition not stated |
| 41A-S3-04 φMu at mid-span (kNm) | 13,725 | report table 4-31 | 11,852 | t = 0.50, φ = 0.800, kuo 0.090 | -13.6 % | platform Muo (nominal) = 14,877 |
| 41A-S3-04 SLS soffit stress at Ms* (MPa) | 1.99 | report table 4-32 (tension; limit 3.16) | 0.13 | SLS-S-0373, Ms* 4,508 kNm | -93.4 % | platform: uncracked composite stress, tension +; the report table may be at transfer (see the transfer row) |
| 41A-S3-04 transfer compression (MPa) | 19.98 | report table 4-32 (compression; limit 24) | 22.46 | x = 8.44 m, limit 20.9 | +12.4 % | platform: girder alone at transfer, f'cp 35 (0700); the report's limit 24 = 0.6 x 40 (query) |
| Pile SLS N max, abutment A (kN) | 3,702 | 0201 table 1 | 2,222 | A-12 SLS-S-0067 | -40.0 % | 0201 value for A-09 .. A-13; re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 2,543 kN at the toe, 321 kN higher, which is the shaft's own weight |
| Pile ULS N max, abutment A (kN) | 4,931 | 0201 table 1 | 3,137 | A-12 ULS-B-0102 | -36.4 % | re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 3,523 kN at the toe, 386 kN higher, which is the shaft's own weight of 321 kN at the permanent-load factor (x1.201; AS 5100.2 gives 1.2 for concrete self weight where it reduces safety, and that factor is a code-extracted-unverified standards entry) |
| Pile SLS N max, abutment B (kN) | 5,189 | 0201 table 1 | 3,201 | B-10 SLS-S-0019 | -38.3 % | 0201 value for B-05 .. B-10; re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 3,558 kN at the toe, 357 kN higher, which is the shaft's own weight |
| Pile ULS N max, abutment B (kN) | 7,840 | 0201 table 1 | 4,841 | B-10 ULS-B-0081 | -38.3 % | re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 5,269 kN at the toe, 428 kN higher, which is the shaft's own weight of 357 kN at the permanent-load factor (x1.199; AS 5100.2 gives 1.2 for concrete self weight where it reduces safety, and that factor is a code-extracted-unverified standards entry) |
| Pier 1 pile SLS N max (kN) | 3,641 | 0201 table 1 | 5,381 | P1-01 | +47.8 % | both spans' envelopes added; wall / columns above the sill not included |
| Pier 1 pile ULS N max (kN) | 5,322 | 0201 table 1 | 8,027 | P1-01 | +50.8 % | as above |
| Pier 2 pile SLS N max (kN) | 6,223 | 0201 table 1 | 10,524 | P2-06 | +69.1 % | both spans' envelopes added; wall / columns above the sill not included; P2 shared with SB41 WB (its share not included) |
| Pier 2 pile ULS N max (kN) | 9,078 | 0201 table 1 | 16,311 | P2-06 | +79.7 % | as above |
| Pier 3 pile SLS N max (kN) | 3,668 | 0201 table 1 | 6,034 | P3-02 | +64.5 % | both spans' envelopes added; wall / columns above the sill not included |
| Pier 3 pile ULS N max (kN) | 5,188 | 0201 table 1 | 8,479 | P3-02 | +63.4 % | as above |

Whether a difference is acceptable is the engineer's call. Known limits of this run:

- each span is a separate model (ADR-062): the deck joints over the piers are not modelled; pier piles add the two spans' envelopes, without the wall / column weight;
- skew above 35° at abutment B (report §2; BTD 2011/06 needs approval above 35°): the grillage is used as for any other skew;
- span 4: the printed abutment B bearing levels (0601 table 1: 8.159 .. 7.649) put the girder tops 50 - 290 mm below the deck soffit at the skewed B end (haunch Calculated up to 286 mm on 41A-S4-04, carried as SDL): query whether a thickened deck or pedestal applies there;
- the barrier section is the 1006 section 1 polygon read for SB42 (same PB family; the SB41 EB units not re-read: query);
- abutment B headstock taken centred on the bearing line (its CL for the EB part not read: query);
- safety / headlight screens and utilities are not in the SDL (Missing-Flagged); wind on screens uses generic coefficients (D-1);
- shear / torsion is not checked: the aggregate size is not on the drawings (0700 refers to TfNSW B80) — the report's governing check for 41A-S3-04 is shear (98 %);
- the report's pier pile moments are governed by rail impact, which the platform does not model (not compared).

## Update 2026-12-16 — re-run with the engineer-confirmed girder bars and deck bars in (ADR-088)
- 41A-S3-04 mid-span φMu 14,249 vs report 13,725 (+3.8 %, was −13.6 %); Muo 17,877 vs program nominal 17,157 (+4.2 %); M* 10,262 vs 9,023 (+13.7 %). M* is a demand-side gap, see docs/DESIGN_ACTIONS_COMPARISON.md. SB41 bars stay Model (owner parked the N32/N24 question).
Source: `projects/B12460/model/B12460-S3.girder_checks.md` (full girder_checks run). The table above is the earlier run without these bars; the gap it shows on capacity was the missing reinforcement. INDICATIVE: prestress losses, depth and standards values are still D-1 / unverified.

## Update 2026-12-17 — pier above the modelled sill added (action A12)

The integrated model carries the sill (headstock / pile cap) at the pile heads but nothing above it: the blade wall at
piers 1 and 2, and the columns and headstock at pier 3, were not in the model, while drawing 0201 table 1 is a design
value for the completed pier. That weight is now added per pile in `compare_report.py` through
`tools/pier_weight.py` (tested: `tests/model/test_pier_weight.py`, 14/14). Every input is Direct — pile `rl_top`
(0201 table 1), sill depth and wall thickness / length (0400 / 0404), bearing seat RL = `top_rl` − `bearing_height`
(0601 table 1 / 0603), concrete density 25.0 kN/m³ (concrete schedule) — and the stack height is Calculated from them.

| Pier | Stack added | Per pile | SLS N: was → now (0201) | ULS N: was → now (0201) |
|---|---|---|---|---|
| P1 blade wall 1.650 × 10.700 × 5.178 m | 2,286 kN | 762 kN (3 piles) | 5,381 → 6,143 vs 3,641: +47.8 % → **+68.7 %** | 8,027 → 8,941 vs 5,322: +50.8 % → **+68.0 %** |
| P2 blade wall 1.650 × 10.456 × 5.215 m | 2,249 kN | 1,125 kN (2 piles) | 10,524 → 11,649 vs 6,223: +69.1 % → **+87.2 %** | 16,311 → 17,661 vs 9,078: +79.7 % → **+94.5 %** |
| P3 headstock 1.650 × 1.200 × 13.220 + 2 × Ø1.200 columns 5.072 m | 941 kN | 314 kN (3 piles) | 6,034 → 6,348 vs 3,668: +64.5 % → **+73.1 %** | 8,479 → 8,855 vs 5,188: +63.4 % → **+70.7 %** |

ULS adds the stack at the 1.2 dead-load factor. The pile N values before the addition are the run recorded in the
table above; the weight is added outside the model, so no re-run was needed and none of the model's own numbers moved.

**Reading.** A12 was raised on the premise that the missing pier weight was part of the pier pile gap. It is not:
the platform was already 48 to 80 per cent **above** the drawing value, and adding the weight that is genuinely there
widens every pier row. The completeness correction is still right and stays in, but the pier pile difference is now
squarely **A11** — each span is modelled on its own and the two span envelopes are added with their traffic maxima
taken independently, which double counts the live load at a shared pier. The continuous-span path (ADR-082) is the
test of that, and until it is run the pier rows should be read as an upper bound, not as a disagreement with the
design.

**Flag.** P3's headstock length is not separately dimensioned in this set; the pile cap length 13.220 m is used for it
and this row carries that flag. The headstock contributes 654 of the 941 kN, so the flag is material to P3's figure
(the 2 columns alone are 287 kN, 96 kN/pile).

**Idealisation (Model, not from the drawings):** the stack weight is divided equally between that support's piles, and
the bearing seat level is averaged along the support (the seats follow the grade and crossfall).

## Update 2026-12-17 — prestress losses on SB41 EB: outside the band, unlike SB01 (action A09)

Same method as the SB01 note (`tools/loss_sensitivity.py`; see `projects/B12452/model/COMPARISON_REPORT.md` for
what is Direct and what is assumed). Girder 41A-S3-04, mean effective strand stress at mid-span, last reported time:

| | MPa |
|---|---|
| Platform baseline (D-1 inputs as they stand) | 1,022.1 |
| Band over the assumed inputs, one at a time | 994.2 to 1,052.2 (k4 0.7 to k4 0.5) |
| Engineer's model | **1,144.7** |
| Baseline against his | **−10.7 %** |

**His figure is outside the band**, so on SB41 EB — unlike SB01, where he is inside it and we read +1.4 % — the
loss difference is real and the assumed inputs cannot account for it. The candidates are a different jacking or
strand basis (his fpb 1,695 MPa / E 205 GPa against report table 2-3's 1,860 / 195 — action A18) and the age his
figure is quoted at (ours is 130 days after transfer). Both are questions, not corrections: no platform number was
changed and the D-1 inputs stay Missing-Flagged.
