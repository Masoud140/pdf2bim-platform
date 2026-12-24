# B12453 (SB02) — platform vs design report RPT-000001 rev E

Run `20261105-071140`; INDICATIVE: development inputs D-1 PROPOSED (soil springs, bearing elastomer, temperatures and wind as BR13A — Appendix J not supplied); standards entries unverified; **HLP400 modelled with a placeholder-unverified vehicle** (AS5100.2:traffic:HLP400, agent recollection of Fig 7.3 — to be checked); report values are the critical element over the three bridges unless marked per abutment.

| Item | Report / drawing | Source | Platform | Where (governing row) | Difference |
|---|---|---|---|---|---|
| Girder ULS sagging moment M* (kNm) | 15,924 | report table 4-6 (critical over SB01/SB02/SB03) | 14,281 | G02-01 ULS-B-0318 | -10.3 % | **NOT A GAP (A05, ADR-092, 2026-12-21):** the report value is the critical element over the three bridges and SB01's G01-01 is the set's critical girder (15,588, -2.1 %). SB02's own girder is a smaller member; the like-for-like comparison for this set is -2.1 %, carried on SB01 |
| Girder SLS moment (kNm) | 10,528 | report table 4-4 | 10,217 | G02-01 SLS-S-0091 | -3.0 % |
| Girder ULS shear V* (kN) | 2,157 | report table 4-6 ('equivalent shear', incl. torsion) | 2,006 | G02-01 | -7.0 % |
| Girder ULS capacity φMu at midspan (kNm) | 17,057 | report table 4-6 | 14,002 | G02-02 | -17.9 % |
| Bearing SLS N max (kN) | 2,015 | report table 4-10 | 1,866 | A-01 | -7.4 % |
| Bearing SLS N min (kN) | 946 | report table 4-10 | 482 | A-04 | -49.0 % |
| Pile SLS N max, abutment A2 (kN) | 2,713 | drawing 0201 table 1 (report 5-5: 3281) | 2,335 | A-01 SLS-S-0089 | -13.9 % — re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 2,738 kN at the toe, 403 kN higher, which is the shaft's own weight |
| Pile ULS N max, abutment A2 (kN) | 3,524 | drawing 0201 table 1 / report 5-5 | 3,332 | A-01 ULS-B-0106 | -5.5 % — re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 3,816 kN at the toe, 484 kN higher, which is the shaft's own weight of 307 kN at the permanent-load factor (x1.577; AS 5100.2 gives 1.2 for concrete self weight where it reduces safety, and that factor is a code-extracted-unverified standards entry) |
| Pile ULS moment, abutment A2 (kNm) | 2,049 | drawing 0201 table 1 (report 4-15: 2053) | 967 | A-03 | -52.8 % |
| Pile SLS N max, abutment B2 (kN) | 2,885 | drawing 0201 table 1 (report 5-5: 3281) | 2,357 | B-03 SLS-S-0088 | -18.3 % — re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 2,812 kN at the toe, 455 kN higher, which is the shaft's own weight |
| Pile ULS N max, abutment B2 (kN) | 3,524 | drawing 0201 table 1 / report 5-5 | 3,342 | B-03 ULS-B-0159 | -5.2 % — re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 3,889 kN at the toe, 547 kN higher, which is the shaft's own weight of 425 kN at the permanent-load factor (x1.288; AS 5100.2 gives 1.2 for concrete self weight where it reduces safety, and that factor is a code-extracted-unverified standards entry) |
| Pile ULS moment, abutment B2 (kNm) | 2,031 | drawing 0201 table 1 (report 4-15: 2053) | 997 | B-01 | -50.9 % |
| Pile SLS moment (kNm) | 952 | report table 4-14 (with N 2358) | 673 | B-02 | -29.3 % |

## Reading the differences (what is known, not a pass/fail)

- **Scope.** Report tables 4-4..4-15 give the *critical* element over SB01/SB02/SB03; only SB02 is modelled. SB01 is wider (14 girders, 6 marked lanes, HLP400 in two lanes per direction + 0.5 SM1600 alongside), so the report's critical girder is probably on SB01. Only the per-abutment pile values on drawing 0201 are SB02-specific.
- **HLP400 (P8.2).** Vehicle from AS 5100.7-2004 App A (A2.2.4, Fig A3, A2.2.10.3) and confirmed by the MIDAS HLP400 library vehicle: 16 axle rows × 250 kN at 1.8 m, 4 dual wheels at ±1.1 / ±2.0 m, DLA 0.1; no central gap on a single span; ±1 m about the carriageway centreline (report table 2-7); ULS 1.5 / SLS 1.0 (report table 2-9). With the compact 27 m platform HLP400 now governs SLS: girder SLS M −15.6 % → **−5.0 %**, bearing N max −15 % → **−9 %**, pile SLS N → **−0.4 % / −3.8 %** against drawing 0201. Girder ULS M −12 % (governing row now HLP-led); the rest of the gap is consistent with the report's critical girder being on SB01 (scope above).
- **Barriers and haunch (ADR-054/055).** Barrier line load from the 0909 section (precast PB-1 + in-situ stitch pour) 11.47 kN/m at 252 mm outside the inside face (was 8.78 kN/m from the unit mass, offset assumed); haunch concrete 0.18 kN/m per girder as SDL. Girder ULS M −11.9 → −10.3 %, SLS −4.7 → −3.0 %.
- **Capacity φMu −18 %.** Platform Muo 17,503 kNm, φ 0.80 → φMu 14,001; the report's design capacity 17,057 is close to the platform's *un-factored* Muo (−2.6 %). Either the critical girder (SB01) has more strands or the φ basis differs. **Query for the designer**; nothing changed.
- **Pile moments −51 / −53 %, pile SLS M −29 %.** Soil springs are proposed placeholders (Appendix J not supplied); B12626 showed the same sensitivity. Pile M is not benchmarkable until the springs come from the report.
- **Pile N.** ULS +7 / +9 %, SLS −6 / −9 % — inside what the placeholder inputs allow. Report table 5-5 SLS 3,281 also differs from drawing 0201 (2,713 / 2,885): query on the register.
- **Bearing N min −52 %.** The minimum comes from a different arrangement in the platform combinations; the report does not print its N-min combination. Open item.
- **Shear check not run.** `design.girder_options.aggregate_size` is not on the drawings; left blank, not assumed.

## Update 2026-12-18 — SB02 girder bars added from the owner's supplied section (A17)

The owner supplied the girder reinforcement section on 2026-12-17 in answer to the request for DRG-0655. SB02 was
the last bridge without its girder bars, and its capacity read −17.9 % against report RPT-000001 rev E.

**What was added (decision D-4, PROPOSED):** the three bottom rows only, which are the rows the section dimensions —
**G3 1-N28-S-EF at 65** from the soffit, **G4 1-N24-S-EF at 165**, **G5 1-N28-S-EF at 265** (100 typical between
levels), 2 bars per row (each face). Tagged **Direct**, cited to DRG-0655, with the provenance noted in the source
text: *the sheet number is not legible in the supplied crop and is taken from the request it answers.*

**What was deliberately NOT added:** the web and top-flange bars (G7 1-N16-S-150EF, G8 2-N16-V-150, G9 / G10
'n'-N12-S). They appear in the section but their heights are not dimensioned there. On SB01 those heights came from
the engineer's own program table **for SB01**, which is a different bridge, so copying them across would be using
another project's values. They stay out, and SB02's capacity is therefore a **lower bound**.

**Second change (decision D-5, PROPOSED):** `deck_bars_in_uls = true`, so SB02 is compared on the same basis as
SB01, SB42 and SB41 EB span 3, where the owner accepted that option on 2026-12-16. SB02 already carries the same
deck bars (N16 at 150, both faces, cover 61); without the option they are left out of the ULS section and the
comparison is not like for like.

| Run | 42-S1-05 … G02-02 mid-span φMu | vs report 17,057 |
|---|---|---|
| Before (no girder bars) | 14,002 | **−17.9 %** |
| Bottom bars in (D-4) | 15,696 | **−8.0 %** |
| Bottom bars + deck bars in the ULS section (D-4 + D-5) | **15,988** | **−6.3 %** |

Nominal Muo 19,985. G02-01 reads 15,867 (−7.0 %). The residual against the other bridges' +3.8 to +7.3 % is the
web and top-flange steel that is not in the description, which is the lower bound above — not a platform error, and
not something to close by borrowing SB01's numbers.

**Both decisions are PROPOSED, not accepted.** Accepting a decision requires a person (ADR-005); the engines read
proposed records under `--allow-proposed`, which is how every comparison run in this project is made, so the figures
above stand on that basis and the acceptance is the owner's to give.

**Also now computed:** SB02's SLS soffit stress at mid-span is 5.27 MPa (G02-01 6.15) against the Cl 8.6.2.1 limit
of 0.5 √40 = 3.162 MPa — a utilisation of 1.67. The report gives no SLS soffit stress for SB02 to compare, so this
is a platform figure without a counterpart, and it carries the same open SLS-combination question as the rest.

## A05 measured, 2026-12-21 (`tools/report_critical_girder.py`, ADR-092)

The scope note above — "the report's critical girder is probably on SB01" — is now measured rather than suspected.
Every girder of both modelled bridges, ULS sagging M*:

| Bridge | Girders | Critical girder | M* (kNm) | Spread across the bridge | vs report 15,924 |
|---|---|---|---|---|---|
| SB01 (B12452) | 14 | G01-01 | 15,588 | +17.3 % (G01-09 13,289 to G01-01) | −2.1 % |
| SB02 (B12453) | 4 | G02-01 | 14,281 | +3.1 % | −10.3 % |

**SB01 carries the set's critical girder**, so the −2.1 % is the comparison to carry and SB02's −10.3 % is
withdrawn as a gap. SB03 is not modelled; if it were larger than SB01 the set maximum would rise and −2.1 % would
narrow, never widen. Note the +17.3 % spread on SB01: on a wide bridge, comparing the wrong girder is worth more
than most of the differences being chased, so every girder-level row should name its member.
