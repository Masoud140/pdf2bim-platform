# Check — pile shaft self weight — A01-11 (B12452, 2026-12-26)

**Verdict: AGREE**

Produced by the Checker (P9.1, ADR-111). It was given the description and **one recorded figure**, and reached the same quantity by an independent route. It did not see the tool or the reasoning that produced the recorded figure, and it changes nothing: no description is written, no value accepted, no comparison row touched.

| | figure | whose |
|---|---|---|
| recorded, under test | 407.000 kN | the platform's, from docs/A10_SHARED_ABUTMENT_GROUP.md, ADR-103 |
| this check | 407.104 kN | **the Checker's own**, by `shaft_self_weight_arithmetic` |
| difference | +0.104 kN (+0.025 %) | tolerance ±1 % |

**The independent route.** The shaft's own weight from the pile's Direct diameter and levels and the pile concrete density, as plain arithmetic — pi/4 x D^2 x (rl_top - rl_toe) x gamma. No model is built, no section library is consulted and no solver is run, so this route shares no code with the one that produced the recorded figure.

```
pile          : A01-11
diameter   D  : 1.050 m          (Direct)
rl_top        : +7.306 m
rl_toe        : -11.500 m
length     L  : 18.806 m            (rl_top - rl_toe)
area    pi/4D^2: 0.8659 m2
density gamma : 25.0 kN/m3   (concrete schedule, DRG-0250)
weight        : 0.8659 x 18.806 x 25.0 = 407.1 kN
```

**Agreement is evidence about the recorded figure, not a guarantee.** It says two routes concur, which is worth having and is not the same as the quantity being correct — both could share a wrong input, and inputs this check depends on may themselves be Assumed.

