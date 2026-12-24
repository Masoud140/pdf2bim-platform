# B12452 (SB01) — platform vs design report RPT-000001 rev E

Run `runSB01h`; INDICATIVE: missing inputs are the generic proposals D-1 (ADR-058: soil springs, bearing elastomer, temperatures, wind); standards entries unverified; HLP400 transcribed-unverified (AS 5100.7-2004 App A). Report girder / bearing values are the critical element over the three bridges; pile values are SB01 per abutment (0201).

| Item | Report / drawing | Source | Platform | Where (governing row) | Difference |
|---|---|---|---|---|---|
| Girder ULS sagging moment M* (kNm) | 15,924 | report table 4-6 | 15,588 | G01-01 ULS-B-0156 | -2.1 % |
| Girder SLS moment (kNm) | 10,528 | report table 4-4 | 10,183 | G01-01 SLS-S-0073 | -3.3 % |
| Girder ULS shear V* (kN) | 2,157 | report table 4-6 ('equivalent shear', incl. torsion) | 2,282 | G01-01 | +5.8 % |
| Girder ULS capacity φMu at midspan (kNm) | 17,057 | report table 4-6 | 14,486 | G01-02 | -15.1 % |
| Bearing SLS N max (kN) | 2,015 | report table 4-10 | 1,873 | A01-01 | -7.1 % |
| Pile SLS N max, abutment A1 (kN) | 3,491 | drawing 0201 table 1 (report 5-5: 3573 / 3515) | 2,617 | A01-11 SLS-S-0073 | -25.0 % — re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 3,024 kN at the toe, 407 kN higher, which is the shaft's own weight |
| Pile ULS N max, abutment A1 (kN) | 4,210 | drawing 0201 table 1 / report 5-5 | 4,004 | A01-11 ULS-B-0138 | -4.9 % — re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 4,492 kN at the toe, 488 kN higher, which is the shaft's own weight of 407 kN at the permanent-load factor (x1.199; AS 5100.2 gives 1.2 for concrete self weight where it reduces safety, and that factor is a code-extracted-unverified standards entry) |
| Pile ULS moment, abutment A1 (kNm) | 1,771 | drawing 0201 table 1 | 980 | A01-10 | -44.7 % |
| Pile SLS N max, abutment B1 (kN) | 2,791 | drawing 0201 table 1 (report 5-5: 3573 / 3515) | 2,637 | B01-11 SLS-S-0067 | -5.5 % — re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 3,102 kN at the toe, 465 kN higher, which is the shaft's own weight |
| Pile ULS N max, abutment B1 (kN) | 4,210 | drawing 0201 table 1 / report 5-5 | 4,032 | B01-11 ULS-B-0090 | -4.2 % — re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 4,590 kN at the toe, 558 kN higher, which is the shaft's own weight of 465 kN at the permanent-load factor (x1.200; AS 5100.2 gives 1.2 for concrete self weight where it reduces safety, and that factor is a code-extracted-unverified standards entry) |
| Pile ULS moment, abutment B1 (kNm) | 1,765 | drawing 0201 table 1 | 988 | B01-11 | -44.0 % |

**Capacity on the other basis (added 2026-12-15, action A02).** `projects/B12452/model/B12452.girder_checks.md`, a fresh
`tools/girder_checks.py --allow-proposed` run: at mid-span of the governing girder G01-02 the platform gives
**Muo (nominal) = 18,076 kNm** against phiMu 14,470 (this run; the `runSB01h` row above recorded 14,470 as 14,486, a
0.1 % run-to-run drift). So against the report's 17,057 the same girder reads **-15.2 % as phiMu and +6.0 % as Muo**.
SB01 was the last of the five bridges without a recorded Muo; all five now show the same thing - compared as a nominal
capacity the gap is +2.6 to +9.6 %, compared as a design capacity it is -12.5 to -17.9 %. Which the report's table
means is the query to the designer (action A01). Nothing was changed to produce this.

Colour-free on purpose: whether a difference is acceptable is the engineer's call. Known limits of this run:

- deck widths W2 / W3 vary along the span (0701 / 0703); the platform uses the mid-length values (one carriageway width each side);
- HLP400 centred on each carriageway ±1 m; the report's 'any two marked lanes in each direction' positions are not tried (traffic.py shortcut);
- lanes per carriageway floor(width / 3.2) = 4 + 5 = 9, as the 9 design lanes on drawing 0101;
- median barrier weight from the 0706 detail B outline with two slope-break heights scaled (not dimensioned);
- soil springs are generic placeholders, so pile moments are not benchmarkable until Appendix J is supplied.

## Update 2026-12-16 — re-run with the engineer-confirmed girder bars and deck bars in (ADR-088)
- G01-02 mid-span φMu 17,725 vs report 17,057 (+3.9 %, was −15.1 %); Muo 22,150 vs the engineer's program nominal Mu 21,518 (+2.9 %). G01-01 M* 15,584 vs 15,924 (−2.1 %, unchanged).
Source: `projects/B12452/model/B12452.girder_checks.md` (full girder_checks run). The table above is the earlier run without these bars; the gap it shows on capacity was the missing reinforcement. INDICATIVE: prestress losses, depth and standards values are still D-1 / unverified.

## Update 2026-12-17 — prestress losses: the assumed inputs are not the cause (action A09)

A09 asked for the generic losses to be replaced with "the jacking force and ages printed on the drawings". Checking
the description first shows only part of that is possible:

- **the jacking force is already in, and is not generic**: `jacking_ratio` = 209 / 279 = 0.7491, **Calculated** from
  the force after release of the jack and the strand MBL, both printed in the 0600 prestressing notes. The curing
  regime (Tcur 70 °C, hcur 8 h) and f'cp / f'c (40 / 50, 0600) are **Direct**;
- **the ages are not printed anywhere**. A drawing states a transfer *strength*, not a transfer *day*, so
  `age_at_transfer`, `age_deck_cast` and `age_at_erection` stay Missing-Flagged, as do the environment and model
  parameters (k4, chi, Tav …) whose own D-1 reason reads "not on the drawings".

So the result is a **band, not a replacement value** (`tools/loss_sensitivity.py`, one input varied at a time, at
source so the whole input chain sees it). Mean effective strand stress at mid-span, G01-02, last reported time:

| Input varied | Range | Mean σ (MPa) | vs baseline |
|---|---|---|---|
| baseline (D-1 as it stands) | τ 1 d, pour +99 d, k4 0.6 | **1,025.5** | — |
| `age_at_transfer` | 1 / 2 / 3 d | 1,025.5 / 1,042.9 / 1,055.0 | +0.0 / +1.7 / +2.9 % |
| `age_deck_cast` | 28 / 60 / 100 / 180 d | 1,036.4 / 1,030.1 / 1,025.5 / 1,011.7 | +1.1 / +0.4 / 0.0 / −1.3 % |
| `k4` (environment) | 0.5 / 0.6 / 0.65 / 0.7 | 1,053.8 / 1,025.5 / 1,012.4 / 999.8 | +2.8 / 0.0 / −1.3 / −2.5 % |
| `Tav` | 15 / 20 / 25 °C | 1,025.5 / 1,025.5 / 1,021.2 | 0.0 / 0.0 / −0.4 % (k8 = max(Tav/20, 1) only bites above 20 °C) |

**Band 999.8 to 1,055.0 MPa; the engineer's 1,011 MPa is inside it, and the baseline is +1.4 % against it.** So on
SB01 the assumed loss inputs are **not** a material part of the SLS difference — that difference has to be the SLS
definition (Q3) or the combination, not our losses. A09 is answered on this bridge without adopting anything: every
D-1 input stays Missing-Flagged and no description was written.

**Two findings this turned up, both to establish rather than assume:**

1. **`chi` does nothing.** The creep reduction factor is read from the description, passed into the analysis and
   changes neither the effective strand stress nor the hog, at any reported time — including the times after the
   deck pour where the detailed method's chi terms should apply (0.5 / 0.8 / 1.0 give 67.425 mm hog to three
   decimals). Either the formulation does not expose chi on these outputs or it is not wired through. Not a number
   to fix: a question for the loss-method review.
2. **The last reported time is 130 days after transfer** (girder age 131 d; times 0 / 27 / 99 / 106 / 130, of which
   99 onwards are after the pour). Mean σ runs 1,243.2 → 1,067.4 → 1,017.8 → 1,021.4 → 1,025.5 MPa. If the
   engineer's 1,011 MPa is a long-term value, his and ours are not at the same age, and the +1.4 % above is
   flattering. **At what time is his figure?** — a one-line question, and a cheaper one than it looks.

## Update 2026-12-17 (2) — chi traced, and the long-term figures (action A24)

**chi is not a wiring defect.** Traced through `pdf2bim/design/prestress.py` and pinned by
`tests/design/test_loss_chi.py` (8/8):

| Method | chi on the effective strand stress | chi on the hog |
|---|---|---|
| Detailed step-by-step (`meth = 1`) — what **every** example bridge runs | none (1,025.53 MPa at chi 0.5 / 0.8 / 1.0) | none (67.425 mm at all three) |
| Simplified one-step (`meth = 0`) | none (871.53 MPa at all three) | **strong**: 100.645 / 76.923 / 61.111 mm, a 51 % spread |

chi is the ageing coefficient of the age-adjusted effective modulus, which belongs to a one-step formulation. The
detailed method integrates creep step by step, so it has no AEMM to age and chi survives only in
`differential_shrinkage` (the deck free strain for the composite SLS check). So the Assumed chi = 0.8 is **not** a
material assumption for anything the platform currently reports — but it would be, on the hog, if any bridge were
switched to the simplified method. Recorded rather than left as a loose end. (The two methods differ by more than
10 % on the losses themselves — 1,025.5 against 871.5 MPa — so the method choice is itself an input that matters.)

**Long-term times.** The description's reported times stop at 130 days after transfer. Adding a long-term time (no
description changed; a what-if row):

| Last reported time | SB01 G01-02 σ | vs his 1,011 | SB41 EB 41A-S3-04 σ | vs his 1,144.7 |
|---|---|---|---|---|
| 130 d (as described) | 1,025.5 MPa | +1.4 % | 1,022.1 MPa | −10.7 % |
| 3,650 d (10 years) | 971.5 | −3.9 % | 961.8 | −16.0 % |
| 10,000 d (~27 years) | 966.6 | −4.4 % | 956.6 | −16.4 % |

On **SB01** his figure sits between our 131-day and long-term values, so the agreement is good on either basis
(+1.4 % to −4.4 %) and the age question is not material there.

On **SB41 EB** his 1,144.7 MPa is **above our value at every age**, so the difference cannot be a time basis at all.
Both bridges carry the same strand (15.7 mm, 150 mm², fpb 1,860 from the drawings) and the same jacking ratio
(0.7491, Calculated from each bridge's own prestressing notes — 0600 for SB01, 0700 for SB41, both printing 209 /
279 kN, so nothing is copied between projects), giving the same 1,393 MPa at the jack. On that basis his SB01 figure
is 27 % total loss and his SB41 EB figure 18 %.

**So the sharpest form of the question is not about us at all: his two bridges differ from each other by more than
either differs from the platform, on nominally identical strand and jacking.** That is one line to put to him, and
it is also where action A18 (his fpb 1,695 / E 205 against the drawings' 1,860 / 195) would show up if it applies to
one bridge and not the other.
