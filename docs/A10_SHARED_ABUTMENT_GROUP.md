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
