# A20 — full-envelope switch confirmation: SB41 EB and SB01 (2026-12-22), SB02 and SB41 WB (2026-12-26)

Decisions and findings: **ADR-102** (SB41 EB, SB01) and **ADR-109** (SB02, SB41 WB, which complete the set). SB42's equivalent run is ADR-096. Raw output of both runs, kept so the
figures can be checked without re-running (the SB01 run is 8,234 ULS responses evaluated twice).

## SB41 EB, girder 41A-S3-04

```
description : projects/B12460-S3/B12460-S3.bridge.0.2.json
girder      : 41A-S3-04

  BASE (switches off): done (1474 responses)
  SWITCHED (haunch and barriers at the dead-load factor): done (1474 responses)

FULL ULS ENVELOPE, GOVERNING VALUE ON THE GIRDER

  SAGGING M* (kNm)
    base        10,304.2   at  12.614 m, response M2 of element 46, governing row ULS-B-0156
    switched    10,091.2   at  12.614 m, response M2 of element 46, governing row ULS-B-0156
    -> the switches move it -213.0 kNm (-2.07 %)
    -> governing RESPONSE unchanged; governing ROW unchanged
    -> at the base run's own response, the switched envelope gives 10,091.2 kNm (-2.07 % on base) - this is the quantity the ladder measured

  LARGEST |V| (kN)
    base         2,040.7   at   0.413 m, response V1 of element 42, governing row ULS-B-0162
    switched     2,003.0   at   0.413 m, response V1 of element 42, governing row ULS-B-0162
    -> the switches move it -37.7 kN (-1.85 %)
    -> governing RESPONSE unchanged; governing ROW unchanged
    -> at the base run's own response, the switched envelope gives 2,003.0 kN (-1.85 % on base) - this is the quantity the ladder measured

Nothing was written: the description on disk is untouched, no switch is on in any project, and no platform result is replaced. This measures whether the recorded single-row caveat matters. Standards entries remain code-extracted-unverified.
```

## SB01, girder G01-01

```
description : projects/B12452/B12452.bridge.0.2.json
girder      : G01-01

  BASE (switches off): done (8234 responses)
  SWITCHED (haunch and barriers at the dead-load factor): done (8234 responses)

FULL ULS ENVELOPE, GOVERNING VALUE ON THE GIRDER

  SAGGING M* (kNm)
    base        15,587.7   at  16.831 m, response M2 of element 8, governing row ULS-B-0156
    switched    15,314.1   at  16.831 m, response M2 of element 8, governing row ULS-B-0156
    -> the switches move it -273.6 kNm (-1.76 %)
    -> governing RESPONSE unchanged; governing ROW unchanged
    -> at the base run's own response, the switched envelope gives 15,314.1 kNm (-1.76 % on base) - this is the quantity the ladder measured

  LARGEST |V| (kN)
    base         2,281.7   at   0.400 m, response V1 of element 2, governing row ULS-B-0138
    switched     2,242.4   at   0.400 m, response V1 of element 2, governing row ULS-B-0138
    -> the switches move it -39.3 kN (-1.72 %)
    -> governing RESPONSE unchanged; governing ROW unchanged
    -> at the base run's own response, the switched envelope gives 2,242.4 kN (-1.72 % on base) - this is the quantity the ladder measured

Nothing was written: the description on disk is untouched, no switch is on in any project, and no platform result is replaced. This measures whether the recorded single-row caveat matters. Standards entries remain code-extracted-unverified.
```

## SB02, girder G02-01 (run of 2026-12-26, ADR-109)

```
description : projects/B12453/B12453.bridge.0.2.json
girder      : G02-01

  BASE (switches off): done (2246 responses)
  SWITCHED (haunch and barriers at the dead-load factor): done (2246 responses)

FULL ULS ENVELOPE, GOVERNING VALUE ON THE GIRDER

  SAGGING M* (kNm)
    base        14,280.7   at  16.445 m, response M2 of element 8, governing row ULS-B-0318
    switched    14,105.0   at  16.445 m, response M2 of element 8, governing row ULS-B-0318
    -> the switches move it -175.7 kNm (-1.23 %)
    -> governing RESPONSE unchanged; governing ROW unchanged
    -> at the base run's own response, the switched envelope gives 14,105.0 kNm (-1.23 % on base) - this is the quantity the ladder measured

  LARGEST |V| (kN)
    base         2,005.7   at   0.400 m, response V1 of element 2, governing row ULS-B-0162
    switched     1,982.8   at   0.400 m, response V1 of element 2, governing row ULS-B-0162
    -> the switches move it -23.0 kN (-1.15 %)
    -> governing RESPONSE unchanged; governing ROW unchanged
    -> at the base run's own response, the switched envelope gives 1,982.8 kN (-1.15 % on base) - this is the quantity the ladder measured

Nothing was written: the description on disk is untouched, no switch is on in any project, and no platform result is replaced. This measures whether the recorded single-row caveat matters. Standards entries remain code-extracted-unverified.
```

## SB41 WB, girder 41B-S1-09 (run of 2026-12-26, ADR-109)

```
description : projects/B12459-S1/B12459-S1.bridge.0.2.json
girder      : 41B-S1-09

  BASE (switches off): done (3862 responses)
  SWITCHED (haunch and barriers at the dead-load factor): done (3862 responses)

FULL ULS ENVELOPE, GOVERNING VALUE ON THE GIRDER

  SAGGING M* (kNm)
    base        16,940.5   at  16.596 m, response M2 of element 140, governing row ULS-B-0156
    switched    16,325.1   at  16.596 m, response M2 of element 140, governing row ULS-B-0156
    -> the switches move it -615.4 kNm (-3.63 %)
    -> governing RESPONSE unchanged; governing ROW unchanged
    -> at the base run's own response, the switched envelope gives 16,325.1 kNm (-3.63 % on base) - this is the quantity the ladder measured

  LARGEST |V| (kN)
    base         2,278.4   at   0.400 m, response V1 of element 134, governing row ULS-B-0144
    switched     2,202.7   at   0.400 m, response V1 of element 134, governing row ULS-B-0144
    -> the switches move it -75.7 kN (-3.32 %)
    -> governing RESPONSE unchanged; governing ROW unchanged
    -> at the base run's own response, the switched envelope gives 2,202.7 kN (-3.32 % on base) - this is the quantity the ladder measured

Nothing was written: the description on disk is untouched, no switch is on in any project, and no platform result is replaced. This measures whether the recorded single-row caveat matters. Standards entries remain code-extracted-unverified.
```

## The set, complete

| Bridge | Girder | ULS responses | M* base | M* switched | shift | V* base | V* switched | shift | governing row / response |
|---|---|---|---|---|---|---|---|---|---|
| SB42 (ADR-096) | 42-S1-05 | 710 | 16,354 | 15,777 | −577.0 (−3.53 %) | 2,403.6 | 2,325.5 | −78.1 (−3.25 %) | unchanged |
| SB41 EB (ADR-102) | 41A-S3-04 | 1,474 | 10,304.2 | 10,091.2 | −213.0 (−2.07 %) | 2,040.7 | 2,003.0 | −37.7 (−1.85 %) | unchanged |
| SB01 (ADR-102) | G01-01 | 8,234 | 15,587.7 | 15,314.1 | −273.6 (−1.76 %) | 2,281.7 | 2,242.4 | −39.3 (−1.72 %) | unchanged |
| **SB02 (ADR-109)** | G02-01 | 2,246 | 14,280.7 | 14,105.0 | **−175.7 (−1.23 %)** | 2,005.7 | 1,982.8 | **−23.0 (−1.15 %)** | **unchanged** |
| **SB41 WB (ADR-109)** | 41B-S1-09 | 3,862 | 16,940.5 | 16,325.1 | **−615.4 (−3.63 %)** | 2,278.4 | 2,202.7 | **−75.7 (−3.32 %)** | **unchanged** |

**Five bridges, 16,526 ULS responses evaluated twice each, and the governing row and governing response are
unchanged on every one.** The single-row caveat that every A04 and A20 figure has carried since ADR-089 is now
discharged across the whole example set, not a subset of it.

**Each base run also reproduces its own committed comparison row**, which is a check the runs carry on themselves
rather than an intention: SB02 base M* 14,280.7 against the report row's 14,281 and V* 2,005.7 against 2,006;
SB41 WB base M* 16,940.5 against 16,941 and V* 2,278.4 against 2,278. So these two runs agree with figures
produced weeks earlier from the same code path.

**Nothing is adopted.** No switch is on in any project, no description on disk was touched, and no platform
result is replaced. The switches move the governing value by 1.2 to 3.6 % on the five bridges and never change
which row or which response governs — which is the whole of what this measures.
