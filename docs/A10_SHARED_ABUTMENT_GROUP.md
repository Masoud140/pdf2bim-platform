# A10 — the shared abutment compared as one group (runs of 2026-12-22)

Decision and findings: **ADR-100**. This file is the raw output of the runs behind it, kept so the figures can be
checked without re-running (about ten minutes per model).

Commands, from the repository root:

```
python3 tools/abutment_pile_group.py --group A-01,A-02,A-03,A-04,A-05,A-06,A-07,A-08 --sls 4686 --uls 6606 \
    projects/B12461-S1/B12461-S1.bridge.0.2.json projects/B12459-S1/B12459-S1.bridge.0.2.json
python3 tools/abutment_pile_group.py --group A-09,A-10,A-11,A-12,A-13 --sls 3702 --uls 4931 \
    projects/B12459-S1/B12459-S1.bridge.0.2.json projects/B12460-S1/B12460-S1.bridge.0.2.json
python3 tools/abutment_pile_group.py --group B-05,B-06,B-07,B-08,B-09,B-10 --sls 5189 --uls 7840 \
    projects/B12459-S2/B12459-S2.bridge.0.2.json projects/B12460-S4/B12460-S4.bridge.0.2.json
```

The pile-to-model assembly was read from the descriptions themselves, not assumed: B12461-S1 holds A-01..A-04,
B12459-S1 A-05..A-10, B12460-S1 A-11..A-13, B12459-S2 B-05..B-08, B12460-S4 B-09..B-10, B12461-S2 B-01..B-03.
**B-04 is absent from every model given** — flagged, not filled.

## Range A-01 .. A-08 (SLS 4,686 / ULS 6,606 kN)

```
PILE HEAD AXIAL FORCE, GROUP A-01, A-02, A-03, A-04, A-05, A-06, A-07, A-08
   pile     model          SLS (kN)   ULS (kN)
   A-01     B12461-S1           959      1,660
   A-02     B12461-S1         2,713      4,010
   A-03     B12461-S1         2,868      4,076
   A-04     B12461-S1         2,837      4,535
   A-05     B12459-S1         1,499      2,559
   A-06     B12459-S1         2,890      4,282
   A-07     B12459-S1         3,034      4,422
   A-08     B12459-S1         3,089      4,499

SLS: group maximum 3,089 kN at A-08 (B12459-S1)
   B12459-S1    worst pile in this model alone: A-08 3,089 kN   <- the group maximum
   B12461-S1    worst pile in this model alone: A-03 2,868 kN   (-7.1% of the group maximum)
   against drawing 0201 table 1's 4,686 kN for this range:
      GROUP maximum across both models :      3,089     -34.1%   <- the like-for-like comparison
      B12459-S1 alone (A-08)                   3,089     -34.1%
      B12461-S1 alone (A-03)                   2,868     -38.8%

ULS: group maximum 4,535 kN at A-04 (B12461-S1)
   B12459-S1    worst pile in this model alone: A-08 4,499 kN   (-0.8% of the group maximum)
   B12461-S1    worst pile in this model alone: A-04 4,535 kN   <- the group maximum
   against drawing 0201 table 1's 6,606 kN for this range:
      GROUP maximum across both models :      4,535     -31.3%   <- the like-for-like comparison
      B12459-S1 alone (A-08)                   4,499     -31.9%
      B12461-S1 alone (A-04)                   4,535     -31.3%

SOFT BENCHMARK (ADR-094): the owner states drawing 0201 table 1 may not be updated for the latest changes and is only 'close to the actual results', so a few per cent against it is not a finding. Nothing is adopted and no description is written.
```

## Range A-09 .. A-13 (SLS 3,702 / ULS 4,931 kN)

```
PILE HEAD AXIAL FORCE, GROUP A-09, A-10, A-11, A-12, A-13
   pile     model          SLS (kN)   ULS (kN)
   A-09     B12459-S1         2,914      4,260
   A-10     B12459-S1         2,060      3,382
   A-11     B12460-S1         1,134      1,854
   A-12     B12460-S1         2,222      3,137
   A-13     B12460-S1         1,364      2,191

SLS: group maximum 2,914 kN at A-09 (B12459-S1)
   B12459-S1    worst pile in this model alone: A-09 2,914 kN   <- the group maximum
   B12460-S1    worst pile in this model alone: A-12 2,222 kN   (-23.8% of the group maximum)
   against drawing 0201 table 1's 3,702 kN for this range:
      GROUP maximum across both models :      2,914     -21.3%   <- the like-for-like comparison
      B12459-S1 alone (A-09)                   2,914     -21.3%
      B12460-S1 alone (A-12)                   2,222     -40.0%

ULS: group maximum 4,260 kN at A-09 (B12459-S1)
   B12459-S1    worst pile in this model alone: A-09 4,260 kN   <- the group maximum
   B12460-S1    worst pile in this model alone: A-12 3,137 kN   (-26.4% of the group maximum)
   against drawing 0201 table 1's 4,931 kN for this range:
      GROUP maximum across both models :      4,260     -13.6%   <- the like-for-like comparison
      B12459-S1 alone (A-09)                   4,260     -13.6%
      B12460-S1 alone (A-12)                   3,137     -36.4%

SOFT BENCHMARK (ADR-094): the owner states drawing 0201 table 1 may not be updated for the latest changes and is only 'close to the actual results', so a few per cent against it is not a finding. Nothing is adopted and no description is written.
```

## Range B-05 .. B-10 (SLS 5,189 / ULS 7,840 kN)

```
PILE HEAD AXIAL FORCE, GROUP B-05, B-06, B-07, B-08, B-09, B-10
   pile     model          SLS (kN)   ULS (kN)
   B-05     B12459-S2         3,710      5,833
   B-06     B12459-S2         3,377      4,787
   B-07     B12459-S2         3,283      4,722
   B-08     B12459-S2         3,358      5,221
   B-09     B12460-S4         2,518      3,986
   B-10     B12460-S4         3,201      4,841

SLS: group maximum 3,710 kN at B-05 (B12459-S2)
   B12459-S2    worst pile in this model alone: B-05 3,710 kN   <- the group maximum
   B12460-S4    worst pile in this model alone: B-10 3,201 kN   (-13.7% of the group maximum)
   against drawing 0201 table 1's 5,189 kN for this range:
      GROUP maximum across both models :      3,710     -28.5%   <- the like-for-like comparison
      B12459-S2 alone (B-05)                   3,710     -28.5%
      B12460-S4 alone (B-10)                   3,201     -38.3%

ULS: group maximum 5,833 kN at B-05 (B12459-S2)
   B12459-S2    worst pile in this model alone: B-05 5,833 kN   <- the group maximum
   B12460-S4    worst pile in this model alone: B-10 4,841 kN   (-17.0% of the group maximum)
   against drawing 0201 table 1's 7,840 kN for this range:
      GROUP maximum across both models :      5,833     -25.6%   <- the like-for-like comparison
      B12459-S2 alone (B-05)                   5,833     -25.6%
      B12460-S4 alone (B-10)                   4,841     -38.3%

SOFT BENCHMARK (ADR-094): the owner states drawing 0201 table 1 may not be updated for the latest changes and is only 'close to the actual results', so a few per cent against it is not a finding. Nothing is adopted and no description is written.
```

## Control run: is the difference from the recorded report rows a code change?

No. The same tool, run in a separate worktree at commit **a6bdf3f (2026-12-17**, the state in which
`projects/B12461/model/COMPARISON_REPORT.md` was written):

```
PILE HEAD AXIAL FORCE, GROUP A-01, A-02, A-03, A-04
   pile     model          SLS (kN)   ULS (kN)
   A-01     B12461-S1           959      1,660
   A-02     B12461-S1         2,713      4,010
   A-03     B12461-S1         2,868      4,076
   A-04     B12461-S1         2,837      4,535

SLS: group maximum 2,868 kN at A-03 (B12461-S1)
   B12461-S1    worst pile in this model alone: A-03 2,868 kN   <- the group maximum
   against drawing 0201 table 1's 4,686 kN for this range:
      GROUP maximum across both models :      2,868     -38.8%   <- the like-for-like comparison
      B12461-S1 alone (A-03)                   2,868     -38.8%

ULS: group maximum 4,535 kN at A-04 (B12461-S1)
   B12461-S1    worst pile in this model alone: A-04 4,535 kN   <- the group maximum
   against drawing 0201 table 1's 6,606 kN for this range:
      GROUP maximum across both models :      4,535     -31.3%   <- the like-for-like comparison
      B12461-S1 alone (A-04)                   4,535     -31.3%

SOFT BENCHMARK (ADR-094): the owner states drawing 0201 table 1 may not be updated for the latest changes and is only 'close to the actual results', so a few per cent against it is not a finding. Nothing is adopted and no description is written.
```

A-03 SLS **2,868 kN** at both commits, identical to the kilonewton. The 3,175 kN in the report is therefore a
different *quantity*, not an older answer: the whole-pile maximum, which sits at the toe and includes the shaft's
own weight of 307 kN. See ADR-100 finding 2 and `tests/model/test_pile_reading_definitions.py`.

## Re-issue of the 28 marked rows on the HEAD reading (runs of 2026-12-25, ADR-103)

The 28 rows marked on 22 Dec are now rewritten. One run per model with `tools/pile_head_reissue.py`, which prints BOTH readings for every pile together with the shaft self weight computed from the model the run built, so each row carries its own check. Commands, from the repository root:

```
python3 tools/pile_head_reissue.py projects/B12461-S1/B12461-S1.bridge.0.2.json
python3 tools/pile_head_reissue.py projects/B12461-S2/B12461-S2.bridge.0.2.json
python3 tools/pile_head_reissue.py projects/B12459-S1/B12459-S1.bridge.0.2.json
python3 tools/pile_head_reissue.py projects/B12459-S2/B12459-S2.bridge.0.2.json
python3 tools/pile_head_reissue.py projects/B12460-S1/B12460-S1.bridge.0.2.json
python3 tools/pile_head_reissue.py projects/B12460-S4/B12460-S4.bridge.0.2.json
python3 tools/pile_head_reissue.py projects/B12452/B12452.bridge.0.2.json
python3 tools/pile_head_reissue.py projects/B12453/B12453.bridge.0.2.json
python3 tools/pile_head_reissue.py --continuous \
    projects/B12459-S1/B12459-S1.bridge.0.2.json projects/B12459-S2/B12459-S2.bridge.0.2.json   # COMPARISON_REPORT_CONTINUOUS.md
```

**The self-weight check held on all 66 piles of the nine runs, without exception:** at SLS the difference between the whole-pile and the head reading equals the shaft's own weight to the kilonewton, and at ULS it is that weight at x1.200. ADR-100 measured this on one pile; it is now measured on every pile of every example bridge, which is what makes the re-issue a definition fix rather than an adjustment.

| Report | Row | LS | 0201 table 1 | Was (whole pile, toe) | Now (HEAD) | Governing pile | Was % | Now % | Moves |
|---|---|---|---|---|---|---|---|---|---|
| B12461 | abutment A | SLS | 4,686 | 3,175 | **2,868** | A-03 | -32.2 % | **-38.8 %** | -6.6 |
| B12461 | abutment A | ULS | 6,606 | 4,904 | **4,535** | A-04 | -25.8 % | **-31.3 %** | -5.5 |
| B12461 | abutment B | SLS | 4,177 | 3,404 | **2,980** | B-02 | -18.5 % | **-28.7 %** | -10.2 |
| B12461 | abutment B | ULS | 5,840 | 4,843 | **4,333** | B-02 | -17.1 % | **-25.8 %** | -8.7 |
| B12459 | A-05/A-06/A-07/A-08 | SLS | 4,686 | 3,383 | **3,089** | A-08 | -27.8 % | **-34.1 %** | -6.3 |
| B12459 | A-05/A-06/A-07/A-08 | ULS | 6,606 | 4,852 | **4,499** | A-08 | -26.6 % | **-31.9 %** | -5.3 |
| B12459 | A-09/A-10 | SLS | 3,702 | 3,213 ⚠ | **2,914** | A-09 | -13.2 % | **-21.3 %** | -8.1 |
| B12459 | A-09/A-10 | ULS | 4,931 | 4,645 | **4,260** | A-09 | -5.8 % | **-13.6 %** | -7.8 |
| B12459 | B-05/B-06/B-07/B-08 | SLS | 5,189 | 3,945 ⚠ | **3,710** | B-05 | -24.0 % | **-28.5 %** | -4.5 |
| B12459 | B-05/B-06/B-07/B-08 | ULS | 7,840 | 6,234 | **5,833** | B-05 | -20.5 % | **-25.6 %** | -5.1 |
| B12459&nbsp;cont | A-05/A-06/A-07/A-08 | SLS | 4,686 | 3,134 | **2,840** | A-08 | -33.1 % | **-39.4 %** | -6.3 |
| B12459&nbsp;cont | A-05/A-06/A-07/A-08 | ULS | 6,606 | 4,519 | **4,166** | A-08 | -31.6 % | **-36.9 %** | -5.3 |
| B12459&nbsp;cont | A-09/A-10 | SLS | 3,702 | 2,946 | **2,624** | A-09 | -20.4 % | **-29.1 %** | -8.7 |
| B12459&nbsp;cont | A-09/A-10 | ULS | 4,931 | 4,265 | **3,879** | A-09 | -13.5 % | **-21.3 %** | -7.8 |
| B12459&nbsp;cont | B-05/B-06/B-07/B-08 | SLS | 5,189 | 3,884 | **3,550** | B-08 | -25.1 % | **-31.6 %** | -6.5 |
| B12459&nbsp;cont | B-05/B-06/B-07/B-08 | ULS | 7,840 | 5,851 | **5,450** | B-05 | -25.4 % | **-30.5 %** | -5.1 |
| B12460 | abutment A | SLS | 3,702 | 2,543 | **2,222** | A-12 | -31.3 % | **-40.0 %** | -8.7 |
| B12460 | abutment A | ULS | 4,931 | 3,523 | **3,137** | A-12 | -28.6 % | **-36.4 %** | -7.8 |
| B12460 | abutment B | SLS | 5,189 | 3,558 | **3,201** | B-10 | -31.4 % | **-38.3 %** | -6.9 |
| B12460 | abutment B | ULS | 7,840 | 5,269 | **4,841** | B-10 | -32.8 % | **-38.3 %** | -5.5 |
| B12453 | abutment A2 | SLS | 2,713 | 2,738 | **2,335** | A-01 | +0.9 % | **-13.9 %** | -14.8 |
| B12453 | abutment A2 | ULS | 3,524 | 3,816 | **3,332** | A-01 | +8.3 % | **-5.5 %** | -13.8 |
| B12453 | abutment B2 | SLS | 2,885 | 2,812 | **2,357** | B-03 | -2.5 % | **-18.3 %** | -15.8 |
| B12453 | abutment B2 | ULS | 3,524 | 3,889 | **3,342** | B-03 | +10.4 % | **-5.2 %** | -15.6 |
| B12452 | abutment A1 | SLS | 3,491 | 3,024 | **2,617** | A01-11 | -13.4 % | **-25.0 %** | -11.6 |
| B12452 | abutment A1 | ULS | 4,210 | 4,492 | **4,004** | A01-11 | +6.7 % | **-4.9 %** | -11.6 |
| B12452 | abutment B1 | SLS | 2,791 | 3,102 | **2,637** | B01-11 | +11.1 % | **-5.5 %** | -16.6 |
| B12452 | abutment B1 | ULS | 4,210 | 4,590 | **4,032** | B01-11 | +9.0 % | **-4.2 %** | -13.2 |

**What the re-issue changes about the picture, and it is not cosmetic.** Before it, six of the 28 rows read ABOVE drawing 0201 table 1 (SB01 abutment A1 ULS +6.7 %, B1 SLS +11.1 % and ULS +9.0 %; SB02 abutment A2 SLS +0.9 % and ULS +8.3 %, B2 ULS +10.4 %) and SB01 / SB02 could be read as agreeing with the drawing or erring safe. On the head reading **not one row reads above it**: every abutment row across all five bridges is now between **-4.2 % and -40.0 %** below table 1. The apparent agreement on SB01 and SB02 was the shaft's own weight, counted on our side of a comparison whose other side does not include it.

The governing pile is the same on both readings in all 28 rows, so nothing here is a change of member — only of where on that member the force is read.

**Two rows do not reproduce (marked ⚠ above), and they are flagged rather than explained away.** Both are SLS rows of the simply supported SB41 WB report, whose whole-pile figures were written on 2026-11-18 (`44311e6`): A-09/A-10 recorded 3,213 kN against 3,236 kN now (+23 kN, +0.7 %) and B-05..B-08 recorded 3,945 against 4,044 (+99 kN, +2.5 %). The ULS rows of the same two groups reproduce exactly, as do all six rows of the continuous report. The dated candidate is that the simply supported report predates `loads.hlp_positions` being added to the SB41 WB description (`ef0a283`, 2026-11-20 09:57, two days after the report) while the continuous report was run after it (`5257ac8`, 2026-11-20 15:41) and does reproduce. That dating is consistent on both sides but the mechanism has NOT been isolated to the HLP positions, so it stays an open flag on those two rows. It does not touch the re-issued head figures, which come from the 2026-12-25 runs throughout.
