# Check — pile shaft self weight — B01-11 (B12452, 2026-12-26)

**Verdict: AGREE**

Produced by the Checker (P9.1, ADR-111). It was given the description and **one recorded figure**, and reached the same quantity by an independent route. It did not see the tool or the reasoning that produced the recorded figure, and it changes nothing: no description is written, no value accepted, no comparison row touched.

| | figure | whose |
|---|---|---|
| recorded, under test | 465.000 kN | the platform's, from projects/B12452/model/COMPARISON_REPORT.md abutment B1 SLS row, ADR-103 |
| this check | 464.903 kN | **the Checker's own**, by `shaft_self_weight_arithmetic` |
| difference | -0.097 kN (-0.021 %) | tolerance ±1 % |

**The independent route.** The shaft's own weight from the pile's Direct diameter and levels and the pile concrete density, as plain arithmetic — pi/4 x D^2 x (rl_top - rl_toe) x gamma. No model is built, no section library is consulted and no solver is run, so this route shares no code with the one that produced the recorded figure.

```
pile          : B01-11
diameter   D  : 1.050 m          (Direct)
rl_top        : +7.476 m
rl_toe        : -14.000 m
length     L  : 21.476 m            (rl_top - rl_toe)
area    pi/4D^2: 0.8659 m2
density gamma : 25.0 kN/m3   (concrete schedule, DRG-0250)
weight        : 0.8659 x 21.476 x 25.0 = 464.9 kN
```

**Agreement is evidence about the recorded figure, not a guarantee.** It says two routes concur, which is worth having and is not the same as the quantity being correct — both could share a wrong input, and inputs this check depends on may themselves be Assumed.

