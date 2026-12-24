# B12461 (SB42) — platform vs design report RPT-410001 rev D

Runs `T1, T2` (span 1, span 2; ADR-062). INDICATIVE: missing inputs are the generic proposals D-1 (soil springs, bearing elastomer, temperatures, wind, losses); standards entries unverified; HLP400 transcribed-unverified.

| Item | Report / drawing | Source | Platform | Where | Difference | Note |
|---|---|---|---|---|---|---|
| Girder ULS sagging moment M* (kNm) | 15,089 | report table 4-29 (42-S1-05) | 16,354 | 42-S1-05 ULS-B-0156 | +8.4 % |  |
| 42-S1-05 ULS M* (kNm) | 15,089 | report table 4-29 | 16,354 | ULS-B-0156 | +8.4 % |  |
| 42-S1-05 ULS V* (kN) | 1,716 | report table 4-29 | 2,404 | platform: largest |V| along the girder | +40.1 % | report value is the design shear at its critical section; definition not stated |
| 42-S1-05 φMu at mid-span (kNm) | 15,726 | report table 4-29 | 13,484 | t = 0.50, φ = 0.791, kuo 0.087 | -14.3 % | platform Muo (nominal, minimum-strength check) = 16,660 |
| 42-S1-05 φMu, independent hand check (kNm) | 15,726 | report table 4-29 | 13,158 | AS 5100.5 Cl 8.1.8 approximate method, b 2.4 m, haunch 85 mm | -16.3 % | nominal Mu 16,448 kNm, phi 0.80 (tools/phimu_hand_check.py): see model/PHIMU_SLS_NOTE.md |
| 42-S1-05 SLS soffit stress at Ms* (MPa) | 3.15 | report table 4-30 (tension; limit 3.16) | 8.83 | SLS-S-0073, Ms* 7,099 kNm | +180.3 % | platform: uncracked composite stress, tension + |
| Pile SLS N max, abutment A (kN) | 4,686 | 0201 table 1 (design max for the abutment) | 2,868 | A-03 SLS-S-0091 | -38.8 % | 0201 value covers the whole abutment (SB41 + SB42 piles); re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 3,175 kN at the toe, 307 kN higher, which is the shaft's own weight |
| Pile ULS N max, abutment A (kN) | 6,606 | 0201 table 1 | 4,535 | A-04 ULS-B-0087 | -31.3 % | re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 4,904 kN at the toe, 369 kN higher, which is the shaft's own weight of 307 kN at the permanent-load factor (x1.202; AS 5100.2 gives 1.2 for concrete self weight where it reduces safety, and that factor is a code-extracted-unverified standards entry) |
| Pile SLS N max, abutment B (kN) | 4,177 | 0201 table 1 (design max for the abutment) | 2,980 | B-02 SLS-S-0229 | -28.7 % | re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 3,404 kN at the toe, 424 kN higher, which is the shaft's own weight |
| Pile ULS N max, abutment B (kN) | 5,840 | 0201 table 1 | 4,333 | B-02 ULS-B-0156 | -25.8 % | re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 4,843 kN at the toe, 510 kN higher, which is the shaft's own weight of 425 kN at the permanent-load factor (x1.201; AS 5100.2 gives 1.2 for concrete self weight where it reduces safety, and that factor is a code-extracted-unverified standards entry) |
| Pier 1 pile SLS N max (kN) | 5,763 | 0201 table 1 / report | 8,703 | SB42 P1-01 | +51.0 % | span 1 + span 2 + wall: upper bound for traffic; blade wall 22.02 m2 (12.05 x 1.65 + π 0.825², 0406) x (6.99 m (mean top RL 8.444 - pile top 1.452) - 2 x 1.5 m sill already in the two span models) x 25 kN/m3 = 2,197 kN, 732 per pile (ULS x 1.2) |
| Pier 1 pile ULS N max (kN) | 8,562 | 0201 table 1 / report | 12,994 | SB42 P1-01 | +51.8 % | as above |

**Shear: the critical-section explanation does not survive (added 2026-12-15, action A06).** The platform's |V| on
42-S1-05 is 2,404 kN at ch 559.988, which is the girder end (row ULS-B-0162; mid-span sits at ch 574.4, so the span is
about 28.87 m). Against the report's 1,716 kN that is +40.1 %. If V falls linearly from the support - approximate, the
envelope is not a uniform load - then:

| Distance from the support | V (kN) | vs the report |
|---|---|---|
| 0 (the end) | 2,404 | +40.1 % |
| 1.0 m | 2,237 | +30.4 % |
| 1.4 m | 2,170 | +26.5 % |
| 2.0 m | 2,071 | +20.7 % |
| 4.13 m | 1,716 | 0 |

So a critical section one or two effective depths from the support takes the gap from +40 % to about +21 to +30 %: it
does not account for it. V only reaches the report's value **4.13 m from the support, 0.14 of the span**, which is no
plausible critical section.

**And SB42 is the only bridge where shear disagrees.** The same comparison on the other four reads +5.8 % (SB01),
-7.0 % (SB02), +1.8 % (SB41 EB) and +7.4 % / -0.6 % (SB41 WB simple / continuous) - all within 7.4 %. A definitional
difference in how shear is reported would show on all five, so this is something specific to SB42. The next
candidates, in order: the report's value may be for a different girder or section of SB42; or the curved abutment A
idealisation (a straight support line through the end bearings, middle bearings up to ~80 mm off it, noted below) is
loading this girder end differently from the designer's model. The concurrent torsion at that end is large
(T = 1,571 kNm at ch 561), so the end region is where the two models would differ most.

This refines the designer query (action A07) from "which section is your shear at" to "is your 1,716 kN for this
girder and this end, and how is the curved abutment supported in your model". Arithmetic on the platform's own run;
nothing was changed.

**Haunch load factor, first order (added 2026-12-15, action A04).** The haunch is carried as permanent SDL at ULS 2.0
(owner rule ADR-054); the report probably treats it as dead load at 1.2. On 42-S1-05 the haunch line load is
4.353 kN/m (`deck.haunch_concrete`, Calculated) over the 30.428 m chord, so its unfactored simply supported mid-span
moment is wL^2/8 = **504 kNm** and its ULS contribution at 2.0 is **1,008 kNm** - which is the "about 1,000 kNm" the
note below refers to. Moving it to dead load at 1.2 would take **403 kNm** off M*, so the comparison would read
**+5.7 % instead of +8.4 %**. That accounts for about a third of the 1,265 kNm gap; the rest is still unexplained, and
the leading candidate is the report's critical girder sitting on another bridge of the set (action A05).

This is arithmetic on measured values (a load factor against a Calculated line load), not a run: the governing
combination row can change when the factor changes, so it is a first-order figure to be confirmed by a re-run behind
an opt-in switch, with the default left as ADR-054 says. Nothing has been changed.

Whether a difference is acceptable is the engineer's call. Known limits of this run:

- each span is a separate model (ADR-062): the link slab over the pier is not modelled; pier piles are the sum of the two spans' envelopes plus the wall;
- deck widths vary along the spans (0805); the platform takes the widest station on each side (edge girders slightly conservative);
- abutment A is curved (R 154.089); a straight support line through its end bearings is used (middle bearings up to ~80 mm off it, girder lines kept);
- haunch concrete (Calculated from the deck levels, bearing RLs, pads and hogs: 26 - 111 mm) is SDL at ULS 2.0 (owner rule, ADR-054); the report probably treats it as dead load (1.2), which alone is worth about 1,000 kNm of M* on 42-S1-05;
- the raised footpath concrete is in the SDL (Calculated from the 0805 RLs); safety / headlight screens and utilities are not yet (Missing-Flagged);
- wind on the screens in the report's critical combination (PE + HLP400 + 35 m/s wind) uses generic coefficients (D-1);
- shear / torsion is not checked: the aggregate size is not on the drawings (0700 refers to TfNSW B80);
- the report's pier pile moments are governed by rail impact, which the platform does not model (not compared).

## Update 2026-12-16 — re-run with the engineer-confirmed girder bars and deck bars in (ADR-088)
- 42-S1-05 mid-span φMu 16,873 vs report 15,726 (+7.3 %, was −14.3 %); Muo 20,891 vs program nominal 19,676 (+6.2 %); M* 16,270 vs 15,089 (+7.8 %).
- The +7 % is larger than the like-for-like +2.7 % (his 38 tendons, his bar table, his strand property) because the platform keeps the 2 extra row A strands from drawing 0724, uses depth 1,800 vs his 1,745 and its own losses. See docs/DESIGN_ACTIONS_COMPARISON.md for M*.
Source: `projects/B12461/model/B12461-S1.girder_checks.md` (full girder_checks run). The table above is the earlier run without these bars; the gap it shows on capacity was the missing reinforcement. INDICATIVE: prestress losses, depth and standards values are still D-1 / unverified.

## Update 2026-12-18 — the SLS combination is NOT the cause of the soffit-stress difference (A08)

The owner confirmed his SLS combination is **PE + Transient + 0.7 Thermal**. The platform generates the AS 5100.2
Cl 23.4 family and reports the envelope over all of it; since its k1 is already 0.7, **his combination is one of
the rows the platform forms**. So the question was never whether the platform can build it, but how much of the
reported envelope comes from the other rows.

`tools/sls_combination_split.py` re-combines the **same primitives** (one model solve, nothing re-analysed) over
subsets of the 1,149 generated SLS rows. Largest element-end SLS moment on 42-S1-05:

| Row subset | SLS moment (kNm) | of the full envelope |
|---|---|---|
| Every SLS row — what the platform reports | 10,567.7 | 100 % |
| **Lead traffic + 0.7 × thermal — his combination** | **10,450.0** | **98.9 %** |
| Lead traffic alone, no companion | 10,387.0 | 98.3 % |
| **Lead traffic with HLP as the only traffic action** | **10,208.6** | **96.6 %** |
| Lead traffic with M1600 / S1600 present | 10,567.7 | 100 % |
| Lead thermal, any companion | 8,988.4 | 85.1 % |
| Lead wind, any companion | 9,156.6 | 86.6 % |
| PE only | 5,425.0 | 51.3 % |

**Two causes are eliminated at once.** His combination gives **98.9 %** of what the platform reports, so the
combination cannot explain a soffit stress of 8.83 MPa against the report's 3.15. And restricting the traffic to
**HLP alone** — his girder live load, from the ASBD export — still gives **96.6 %**, so the live-load model does
not explain it either. Permanent effects alone are already half the envelope.

**So the remaining SLS difference is in the stress, not the demand.** With the moment agreed to within a few per
cent, a 5.7 MPa difference in soffit stress has to come from the other side of the equation: the effective
prestress at the soffit, the section properties, or the staging — which moment acts on the girder-alone section and
which on the composite one.

**Next, in that order:** extend the A09 loss band to SB42 (it was measured on SB01, where the platform agrees
within +1.4 %, and SB41 EB — not on the worst case); then check the staging split and the section modulus at the
soffit against his. No platform number was changed by this work: it is the existing rows, re-combined.
