# A20 — full-envelope switch confirmation on SB41 EB and SB01 (runs of 2026-12-22)

Decision and findings: **ADR-102**. SB42's equivalent run is ADR-096. Raw output of both runs, kept so the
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
