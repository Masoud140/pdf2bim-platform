# B12459 (SB41 WB) — platform vs design report RPT-410001 rev D — INDICATIVE

Runs `W1, W2` (spans 1-2; ADR-062). **The girders are continuous over the pier (stress bars, report table 4-27); the platform has no continuity, so each span runs simply supported: sagging is overstated, hogging is absent.** Missing inputs are the generic proposals D-1; standards entries unverified.

| Item | Report / drawing | Source | Platform | Where | Difference | Note |
|---|---|---|---|---|---|---|
| Girder ULS sagging M*, largest of the bridge (kNm) | 17,320 | report table 4-27 (41B-S1-09) | 21,205 | 41B-S1-01 ULS-B-0156 | +22.4 % | simply supported: expected above the continuous design |
| 41B-S1-09 ULS M* sagging (kNm) | 17,320 | report table 4-27 | 16,941 | ULS-B-0156 | -2.2 % | simply supported vs continuous |
| 41B-S1-09 ULS M* hogging (kNm) | 14,521 | report table 4-27 (φMu 14,698) | — | not modelled | — | no continuity in the platform |
| 41B-S1-09 ULS V* (kN) | 2,122 | report table 4-27 | 2,278 | platform: largest |V| along the girder | +7.4 % | report: design shear at its critical section |
| 41B-S1-09 φMu at mid-span (kNm) | 17,720 | report table 4-27 | 15,117 | t = 0.50, φ = 0.796 | -14.7 % | platform Muo = 18,936; the report value may include the deck reinforcement / stress bars |
| 41B-S1-09 SLS soffit stress at Ms* (MPa) | 3.06 | report table 4-28 (tension; limit 3.16) | 9.72 | SLS-S-0073, Ms* 7,036 kNm | +217.8 % | platform: simply supported, uncracked composite, tension + |
| 41B-S1-09 transfer compression (MPa) | 23.54 | report table 4-28 (compression; limit 24) | 28.29 | x = 8.44 m, limit 23.5 | +20.2 % | girder alone at transfer, f'cp 40 (0700) |
| Pile SLS N max, A-05/A-06/A-07/A-08 (kN) | 4,686 | 0201 table 1 | 3,089 | A-08 SLS-S-0067 | -34.1 % | re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 3,383 kN at the toe, 294 kN higher, which is the shaft's own weight |
| Pile ULS N max, A-05/A-06/A-07/A-08 (kN) | 6,606 | 0201 table 1 | 4,499 | A-08 ULS-B-0108 | -31.9 % | re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 4,852 kN at the toe, 353 kN higher, which is the shaft's own weight of 294 kN at the permanent-load factor (x1.200; AS 5100.2 gives 1.2 for concrete self weight where it reduces safety, and that factor is a code-extracted-unverified standards entry) |
| Pile SLS N max, A-09/A-10 (kN) | 3,702 | 0201 table 1 | 2,914 | A-09 SLS-S-0091 | -21.3 % | re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 3,236 kN at the toe, 322 kN higher, which is the shaft's own weight — **RESOLVED 2026-12-25 (ADR-106): the superseded whole-pile figure of 3,213 kN is reproduced EXACTLY by removing `loads.hlp_positions` from the description (`tools/pile_head_reissue.py --drop loads.hlp_positions` gives 3,213 kN at A-09, to the kilonewton). That field was added on 2026-11-20 (`ef0a283`), two days after this report was written, so the old figure was a pre-change run and not a discrepancy. With the HLP at the three 0101 positions the whole-pile reading is 3,236 kN and the head reading 2,914 kN (it would be 2,892 kN without them). No longer flagged.** |
| Pile ULS N max, A-09/A-10 (kN) | 4,931 | 0201 table 1 | 4,260 | A-09 ULS-B-0108 | -13.6 % | re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 4,645 kN at the toe, 385 kN higher, which is the shaft's own weight of 321 kN at the permanent-load factor (x1.198; AS 5100.2 gives 1.2 for concrete self weight where it reduces safety, and that factor is a code-extracted-unverified standards entry) |
| Pile SLS N max, B-05/B-06/B-07/B-08 (kN) | 5,189 | 0201 table 1 | 3,710 | B-05 SLS-S-0379 | -28.5 % | re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 4,044 kN at the toe, 334 kN higher, which is the shaft's own weight — **RESOLVED 2026-12-25 (ADR-106): the superseded whole-pile figure of 3,945 kN is reproduced EXACTLY by removing `loads.hlp_positions` from the description (`tools/pile_head_reissue.py --drop loads.hlp_positions` gives 3,945 kN at B-05, to the kilonewton). That field was added on 2026-11-20 (`ef0a283`), two days after this report was written, so the old figure was a pre-change run and not a discrepancy. With the HLP at the three 0101 positions the whole-pile reading is 4,044 kN and the head reading 3,710 kN (it would be 3,610 kN without them). No longer flagged.** |
| Pile ULS N max, B-05/B-06/B-07/B-08 (kN) | 7,840 | 0201 table 1 | 5,833 | B-05 ULS-B-0162 | -25.6 % | re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 6,234 kN at the toe, 401 kN higher, which is the shaft's own weight of 334 kN at the permanent-load factor (x1.200; AS 5100.2 gives 1.2 for concrete self weight where it reduces safety, and that factor is a code-extracted-unverified standards entry) |
| Pier 1 (EB P2) pile SLS N max (kN) | 6,223 | 0201 table 1 (P2-04) | 9,498 | P2-04 | +52.6 % | both spans' envelopes added; wall weight and the SB41 EB share not included |
| Pier 1 (EB P2) pile ULS N max (kN) | 9,078 | 0201 table 1 (P2-04) | 14,132 | P2-04 | +55.7 % | as above |

Known limits of this run (whether a difference is acceptable is the engineer's call):

- continuity over the pier not modelled (Tier 4 'continuous spans'): not a verification of SB41 WB;
- the girder ends stop short of the single pier bearing (X1 - chord = -180 .. -490 mm): the pier end is modelled 100 mm past the bearing (Model);
- abutment B girder end distance taken 400 as abutment A (0709 dims at 44°: query);
- deck taken at the widest 0801 W1 / W2 station in each span (the deck tapers 18.1 -> 15.0 m in span 1): the south edge girder 41B-S1-01 carries a 3.9 m overhang at the pier end that does not exist, so its M* / V* (largest of the bridge) are not comparable — compare girder 09;
- SLS soffit tension 9.7 MPa vs 3.06: simply supported SDL + traffic (the report's are continuous) and generic losses (D-1); transfer compression +20 % with f'cp 40; the 0724 strand reading for S1-07..09 (52 strands) was re-checked: the difference is the basis, not the reading;
- one Super-T type per span (strands of the 07-09 group, fitments of girder 09);
- headstock ends of the shared abutments = end bearings ± 1 m (Model); barrier section as SB41 EB (query);
- skew above 35° at abutment B; HLP400 placed by the platform's rule, not the two-marked-lanes position.

## Update 2026-12-16 — re-run with the girder bottom bars in (DRG-0766, Direct)
- 41B-S1-09 mid-span φMu 17,019 vs report 17,720 (−4.0 %, was −14.7 %); Muo 21,407. M* 16,776 vs 17,320 (−3.1 %).
- Only the three bottom bar rows (N32 / N24 / N32 at 65 / 165 / 265, drawing 0766, girder types F1 to F12) were added. Web and top-flange bars and the deck bars are NOT in this description (no table supplied), so the platform figure is a lower bound on the drawn reinforcement.
- Source: `projects/B12459/model/B12459-S1.girder_checks.md`. INDICATIVE. Continuous-span re-run pending (see CURRENT_STATUS).

## Update 2026-12-17 — shared blade wall above the modelled sill added (action A12)

Pier 1 of SB41 WB is the same physical pier as SB41 EB pier 2: one blade wall, the WB part 19.045 m long on this
bridge's own piles P2-01 … P2-04, the EB part 10.456 m long on P2-05 / P2-06 (so the two bridges' shares do not
overlap). The wall above the modelled sill was not in the model; it is now added per pile in `compare_report.py`
through `tools/pier_weight.py` (tested: `tests/model/test_pier_weight.py`, 14/14), from Direct values only.

| Item | Value |
|---|---|
| Wall, WB part | 1.650 × 19.045 m × 5.159 m high = 162.11 m³ × 25.0 kN/m³ = **4,053 kN** |
| Stack height | mean bearing seat RL 8.111 (0601 table 1 `top_rl` − 0603 `bearing_height`) − sill top RL 2.952 (pile `rl_top` 1.452 + sill depth 1.500) |
| Per pile | 1,013 kN (4 piles, divided equally — Model) |
| Pier 1 (EB P2) pile SLS N max | 9,498 → **10,511** vs 6,223 (0201 table 1, P2-04): +52.6 % → **+68.9 %** |
| Pier 1 (EB P2) pile ULS N max | 14,132 → **15,348** vs 9,078: +55.7 % → **+69.1 %** |

ULS adds the wall at the 1.2 dead-load factor. The addition is outside the model, so no re-run was needed and no
model number moved.

**Reading.** As on SB41 EB, the missing wall weight is not the cause of the pier pile difference — the platform was
already above the drawing value and this widens it. The live cause is **A11**: both spans' envelopes are added with
their traffic maxima taken independently. The continuous run (ADR-082) is the test; the pier rows are an upper bound
until then.

## Update 2026-12-17 — where the pier pile difference actually is (action A11): the live-load part, not the load path

`tools/pier_pile_breakdown.py` solves each permanent case on its own and reads the axial force at the **head** of
P2-04 (the topmost pile element; the largest |N| along a pile is at the toe and includes the pile's own weight, so it
is not the right number). Characteristic, unfactored:

| Part | kN |
|---|---|
| Span 1 model: member self weight | 1,596.4 |
| Span 1 model: SDL, all parts | 546.9 |
| Span 2 model: member self weight | 1,691.4 |
| Span 2 model: SDL, all parts | 542.8 |
| less one share of the shared sill, which is in BOTH span models (1.650 × 1.500 × 19.045 m × 25.0 = 1,178 kN over 4 piles) | −294.6 |
| plus the blade wall above the sill (A12) | +1,013.2 |
| **Permanent total at the head of P2-04** | **5,096** |

Against drawing 0201 table 1 (P2-04, SLS N 6,223 kN) the permanent load alone is **−18.1 %** — *below* the drawing
value, which is what one would expect of a design action that also carries some live load.

The platform's SLS envelope at the same pile is 9,307 kN (continuous run + wall), so about **4,200 kN of the 9,307 is
non-permanent**, where the drawing's value leaves room for about 1,100 kN. **The whole pier pile difference lives in
the live-load part; the permanent load path at the pier is sound.**

**So A11 as written is not the main cause either.** Joining the spans was the test, and the recorded continuous run
removes only about a third of the overshoot (simply supported +52.6 % → continuous +33.3 %, and +49.6 % once the wall
is in). Two candidates are now ruled out — the missing pier weight (A12, it widens the gap) and span-envelope
summing (A11, it is worth about a third).

**What is left, and it is narrow.** The platform takes **five design lanes** on this deck (carriageway 19.113 m
measured in span 1, lane width 3.200, accompanying factors 1.0 / 0.8 / 0.4 / 0.4 / 0.4 = 3.0 lane-equivalents), in
both spans, with each span's maximum taken independently, and HLP400 is switched on. Two questions follow:

1. **Ours to measure (next step):** which traffic model and how many loaded lanes govern P2-04's envelope — M1600,
   S1600 or HLP400 — and whether the max-per-pile envelope is the right quantity to set against a per-pile design
   action at all.
2. **The designer's to settle:** how many lanes his model loads on this carriageway at the pier, and whether HLP400
   sits on it. Five lanes against two would account for the remainder on its own.

No platform number was changed. The accompanying lane factors come from the standards data
(`AS5100.2:traffic:accompanying_lane_factors`), which is still `code-extracted-unverified`.

## Update 2026-12-17 — what the live part is made of at P2-04 (action A23): the lane count is not the cause

`tools/pier_pile_traffic.py`, span 1 model, pile head, characteristic (DLA and lane factors in, SLS traffic factor
is 1.0 so these are also the SLS values). Carriageway 19.113 m → 5 design lanes, 32 swept layouts:

| Traffic model | P2-04 head N (kN) |
|---|---|
| M1600 (governs) | 1,723.5 |
| HLP400 | 1,458.4 |
| S1600 | 1,332.1 |

**Lane build-up, M1600** (each step adds the next worst lane with its accompanying factor 1.0 / 0.8 / 0.4 / 0.4 / 0.4):

| Lanes loaded | N (kN) | added |
|---|---|---|
| 1 | 1,158.3 | — |
| 2 | 1,626.0 | +468 |
| 3 | 1,700.5 | +75 |
| 4 | 1,715.1 | +15 |
| 5 | 1,723.5 | +8 |

**So the five-lane question is a red herring**: two lanes already give 94 % of the platform's value, and lanes 3 to 5
together are worth 98 kN (5.7 %). Whatever the designer's lane count, it cannot explain a 50 % difference. That
disposes of the first half of A23 without needing to ask him.

**Reconciliation of the SLS envelope at P2-04** (characteristic, kN):

| | |
|---|---|
| Permanent (both spans, shared sill once, wall in — see the A11 update) | 5,096 |
| M1600, span 1 | 1,724 |
| M1600, span 2, its own maximum added at the pier | ≈ 1,724 |
| Thermal, wind, braking and the other SLS terms (remainder) | ≈ 764 |
| **Platform SLS envelope** | **9,307** |
| Drawing 0201 table 1, P2-04 SLS | 6,223 |
| → the drawing's value leaves for live | **1,127** |

The drawing's live allowance of 1,127 kN is close to **one span's single-lane M1600 (1,158 kN)** and well below
**two lanes in one span (1,626)**, let alone **both spans' maxima (≈ 3,447)**.

**What this makes the question.** Not "how many lanes" but **how the pier reaction was distributed to the piles**.
The platform takes, for each pile, the worst pile under the worst load position — so an eccentric lane load puts a
disproportionate share on the outer pile P2-04. A design value near one-lane-one-span is what you get if the pier
line's total live reaction is shared between the four piles rather than taken at the worst one. That is a
**like-for-like scope question**, not a platform error, and it is the next thing to test: the concurrent live
reaction on all four piles at the position that governs P2-04, against four times the single-pile envelope.

Until then the pier pile rows stay an upper bound. Lane factors and vehicle definitions come from the standards
data (`code-extracted-unverified`). No platform number was changed.

## Update 2026-12-17 — the pier pile difference is a per-pile-envelope vs shared-reaction reading (A23, closed on our side)

`tools/pier_line_share.py` uses the platform's own concurrent-action machinery (P4.1, ADR-029): `governing_state`
rebuilds the explicit load state behind P2-04's maximum, and `concurrent` then reports every pile at the support
under **that same state** — the real simultaneous pier-line reaction, not four separate envelopes.

**M1600 (governing), span 1, characteristic, pile head (kN):**

| Pile | Own envelope | Concurrent, under the state governing P2-04 |
|---|---|---|
| P2-01 | 2,148.8 | **−167.2** (uplift: the eccentric lane load lifts the far pile) |
| P2-02 | 1,346.4 | 346.4 |
| P2-03 | 1,823.4 | 1,246.4 |
| P2-04 | 1,723.5 | 1,723.5 ← governing |
| Sum | 7,042.2 | **3,149.1** |

Two things follow immediately. The per-pile envelopes sum to 7,042 kN while **no single load position produces more
than 3,149** — a per-pile envelope at a pier is a conservative upper bound by construction, and the four cannot be
added. And the concurrent split is strongly unequal (−167 / 346 / 1,246 / 1,724): the model is computing the real
distribution, which an equal share would not show.

**Reconciliation against drawing 0201 table 1 (P2-04, SLS N 6,223 kN).** Permanent is 5,096 kN (previous update):

| Reading of the live part | SLS N (kN) | vs drawing |
|---|---|---|
| Shared over the 4 piles, one span (M1600 787.3) | 5,883 | **−5.5 %** |
| Shared over the 4 piles, both spans | 6,671 | **+7.2 %** |
| Shared over the 4 piles, both spans (HLP400 817.4) | 6,731 | +8.2 % |
| Worst pile, one span | 6,820 | +9.6 % |
| Worst pile, both spans | 8,543 | +37.3 % |
| **What the platform reports today** | **9,307** | **+49.6 %** |

**The drawing's value sits inside the band that a shared pier-line reaction produces (−5.5 % to +8.2 %), and far
below the worst-pile readings (+37 to +50 %).** So the pier pile difference is a **like-for-like scope difference**
— what a per-pile design value represents — and not an error in the model. S1600 and HLP400 give the same picture
(worst-pile / shared ratio 2.10 and 1.78 against M1600's 2.19).

**What stays open, and it is now a yes/no.** Whether drawing 0201 table 1's per-pile value is a shared pier-line
reaction or a worst-pile value is the designer's to confirm; the platform does not assume it either way and no
number has been changed. Until he confirms, the pier pile rows are reported as the worst-pile envelope, which is
the conservative reading, with this update beside them.

Equal sharing is itself an idealisation: the concurrent values above show the real split is nothing like equal. It
is used here only to identify which quantity the drawing's value behaves like.
