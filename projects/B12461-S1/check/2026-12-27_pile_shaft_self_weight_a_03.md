# Check — pile shaft self weight — A-03 (B12461-S1, 2026-12-27)

**Verdict: AGREE**

Produced by the Checker (P9.1, ADR-111). It was given the description and **one recorded figure**, and reached the same quantity by an independent route. It did not see the tool or the reasoning that produced the recorded figure, and it changes nothing: no description is written, no value accepted, no comparison row touched.

| | figure | whose |
|---|---|---|
| recorded, under test | 307.000 kN | the platform's, from docs/DECISIONS.md ADR-100 - whole-pile max 3,175 kN minus pile head 2,868 kN, SB42 A-03 SLS |
| this check | 306.953 kN | **the Checker's own**, by `shaft_self_weight_arithmetic` |
| difference | -0.047 kN (-0.015 %) | tolerance ±1 % |

**The independent route.** The shaft's own weight from the pile's Direct diameter and levels and the pile concrete density, as plain arithmetic — pi/4 x D^2 x (rl_top - rl_toe) x gamma. No model is built, no section library is consulted and no solver is run, so this route shares no code with the one that produced the recorded figure.

```
pile          : A-03
diameter   D  : 0.900 m          (Direct)
rl_top        : +2.100 m
rl_toe        : -17.200 m
length     L  : 19.300 m            (rl_top - rl_toe)
area    pi/4D^2: 0.6362 m2
density gamma : 25.0 kN/m3   (concrete schedule, DRG-0250)
weight        : 0.6362 x 19.300 x 25.0 = 307.0 kN
```

**Agreement is evidence about the recorded figure, not a guarantee.** It says two routes concur, which is worth having and is not the same as the quantity being correct — both could share a wrong input, and inputs this check depends on may themselves be Assumed.

