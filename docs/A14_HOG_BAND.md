# A14 — the B12626 girder hog as a band, and the exhaustive combined bound

Decisions: **ADR-097** (the single-input band, 2026-12-21) and **ADR-104** (the exhaustive combined bound,
2026-12-25). This file is the raw run output, kept so the figures can be checked without re-running
(a build of about forty seconds, then 432 runs per girder).

Command, from the repository root:

```
python3 tools/hog_sensitivity.py --stack projects/B12626/B12626.bridge.0.2.json SG-03 SG-01
```

Drawing 109201 Table 1 gives the hog at transfer 41 mm, 28 d 53 mm, 90 d 60 mm — **girder self weight only**,
which is the basis the deck-age guard protects (see ADR-104).

```
description : projects/B12626/B12626.bridge.0.2.json
drawing     : 109201 Table 1 - transfer 41, 28 d 53, 90 d 60 mm (girder self weight only)

SG-03  (baseline, detailed method)
   quantity       drawing   platform  vs drawing
   Transfer            41       48.4      +17.9%
   28 days             53       89.5      +68.8%
   90 days             60      106.5      +77.5%

   90-DAY HOG, EACH INPUT VARIED ALONE (drawing 60 mm)
      input                   value   hog (mm)  vs drawing  method
      -- age_at_transfer
                                  1      106.5      +77.5%  detailed  
                                  2      102.4      +70.7%  detailed  
                                  3       99.7      +66.2%  detailed  
      -- age_deck_cast
                                 28       67.0      +11.6%  detailed    NOT ON THE DRAWING'S BASIS (deck cast by 90 d) - excluded
                                 60       67.6      +12.7%  detailed    NOT ON THE DRAWING'S BASIS (deck cast by 90 d) - excluded
                                100      106.5      +77.5%  detailed  
                                180      106.5      +77.5%  detailed  
      -- k4
                                0.5      100.2      +66.9%  detailed  
                                0.6      106.5      +77.5%  detailed  
                               0.65      109.5      +82.5%  detailed  
                                0.7      112.3      +87.2%  detailed  
      -- Tav
                               15.0      106.5      +77.5%  detailed  
                               20.0      106.5      +77.5%  detailed  
                               25.0      105.3      +75.5%  detailed  
      -- chi
                                0.7      106.5      +77.5%  detailed  
                                0.8      106.5      +77.5%  detailed  
                                0.9      106.5      +77.5%  detailed  
      -- meth
                                  1      106.5      +77.5%  detailed  
                                  0       94.2      +57.0%  simplified
      -- chi
                                0.7      106.5      +77.5%  detailed  
                                0.8      106.5      +77.5%  detailed  
                                0.9      106.5      +77.5%  detailed  

   BAND: 94.2 to 112.3 mm (+57.0 % to +87.2 % against the drawing's 60 mm)
      lowest at meth = 0, highest at k4 = 0.7
      the drawing's 60 mm is OUTSIDE the band

      (2 run(s) excluded: age_deck_cast at or before 90 d puts the deck on the girder, so the 90-day hog is no longer girder self weight only and is not the drawing's quantity. Lowest of those was 67.0 mm, which would have made the band look far better for the wrong reason.)

SG-01  (baseline, detailed method)
   quantity       drawing   platform  vs drawing
   Transfer            41       48.4      +17.9%
   28 days             53       89.4      +68.8%
   90 days             60      106.5      +77.5%

   90-DAY HOG, EACH INPUT VARIED ALONE (drawing 60 mm)
      input                   value   hog (mm)  vs drawing  method
      -- age_at_transfer
                                  1      106.5      +77.5%  detailed  
                                  2      102.4      +70.7%  detailed  
                                  3       99.7      +66.2%  detailed  
      -- age_deck_cast
                                 28       67.1      +11.9%  detailed    NOT ON THE DRAWING'S BASIS (deck cast by 90 d) - excluded
                                 60       67.7      +12.9%  detailed    NOT ON THE DRAWING'S BASIS (deck cast by 90 d) - excluded
                                100      106.5      +77.5%  detailed  
                                180      106.5      +77.5%  detailed  
      -- k4
                                0.5      100.1      +66.9%  detailed  
                                0.6      106.5      +77.5%  detailed  
                               0.65      109.4      +82.4%  detailed  
                                0.7      112.3      +87.1%  detailed  
      -- Tav
                               15.0      106.5      +77.5%  detailed  
                               20.0      106.5      +77.5%  detailed  
                               25.0      105.3      +75.5%  detailed  
      -- chi
                                0.7      106.5      +77.5%  detailed  
                                0.8      106.5      +77.5%  detailed  
                                0.9      106.5      +77.5%  detailed  
      -- meth
                                  1      106.5      +77.5%  detailed  
                                  0       94.2      +57.0%  simplified
      -- chi
                                0.7      106.5      +77.5%  detailed  
                                0.8      106.5      +77.5%  detailed  
                                0.9      106.5      +77.5%  detailed  

   BAND: 94.2 to 112.3 mm (+57.0 % to +87.1 % against the drawing's 60 mm)
      lowest at meth = 0, highest at k4 = 0.7
      the drawing's 60 mm is OUTSIDE the band

      (2 run(s) excluded: age_deck_cast at or before 90 d puts the deck on the girder, so the 90-day hog is no longer girder self weight only and is not the drawing's quantity. Lowest of those was 67.1 mm, which would have made the band look far better for the wrong reason.)


EXHAUSTIVE COMBINED BOUND - every combination of the unknowns at once, 432 runs per girder
   inputs: age_at_transfer [1, 2, 3]; age_deck_cast [100, 180]; k4 [0.5, 0.6, 0.65, 0.7]; Tav [15.0, 20.0, 25.0]; chi [0.7, 0.8, 0.9]; meth [1, 0]
   age_deck_cast is restricted to [100, 180] (after 90 d): an earlier pour puts the deck on the girder and the 90-day hog stops being the drawing's girder-self-weight-only quantity

   SG-03: 432 combinations ran
      MINIMUM hog 84.6 mm (+41.0 % vs the drawing's 60 mm), simplified method, at age_at_transfer = 3, age_deck_cast = 100, k4 = 0.5, Tav = 25.0, chi = 0.9, meth = 0
      MAXIMUM hog 112.3 mm (+87.2 %), detailed method, at age_at_transfer = 1, age_deck_cast = 180, k4 = 0.7, Tav = 20.0, chi = 0.9, meth = 1
      NO combination reaches 60 mm: the closest is 84.6 mm, still +41.0 %. So the unknown inputs cannot account for the difference even all together and in the most favourable direction at once - which is a stronger statement than the single-input band, and it leaves the creep and shrinkage MODEL as the remaining cause (ADR-097).
      Nothing is adopted: these are what-if runs, the description is unchanged, and every one of these inputs stays Missing - Flagged at its D-1 value.

   SG-01: 432 combinations ran
      MINIMUM hog 84.6 mm (+41.0 % vs the drawing's 60 mm), simplified method, at age_at_transfer = 3, age_deck_cast = 100, k4 = 0.5, Tav = 25.0, chi = 0.9, meth = 0
      MAXIMUM hog 112.3 mm (+87.1 %), detailed method, at age_at_transfer = 1, age_deck_cast = 180, k4 = 0.7, Tav = 20.0, chi = 0.9, meth = 1
      NO combination reaches 60 mm: the closest is 84.6 mm, still +41.0 %. So the unknown inputs cannot account for the difference even all together and in the most favourable direction at once - which is a stronger statement than the single-input band, and it leaves the creep and shrinkage MODEL as the remaining cause (ADR-097).
      Nothing is adopted: these are what-if runs, the description is unchanged, and every one of these inputs stays Missing - Flagged at its D-1 value.
Each input was varied ALONE from the baseline, so the band above is the spread of single-input variations and not a worst-case stack-up of all of them together. Nothing is adopted, no description is written, and the inputs stay Missing-Flagged with their D-1 values. Standards entries remain code-extracted-unverified.
```
