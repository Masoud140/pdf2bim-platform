# Check — barrier ULS load factor — barrier_left (B12461-S1, 2026-12-27)

**Verdict: AGREE**

Produced by the Checker (P9.1, ADR-111). It was given the description and **one recorded figure**, and reached the same quantity by an independent route. It did not see the tool or the reasoning that produced the recorded figure, and it changes nothing: no description is written, no value accepted, no comparison row touched.

| | figure | whose |
|---|---|---|
| recorded, under test | 1.400 - | the platform's, from tools/engineer_load_basis.py --actions-only on this description, 2026-12-27; the corrected reading of ADR-096 / ADR-098 |
| this check | 1.400 - | **the Checker's own**, by `barrier_uls_factor_from_description` |
| difference | +0.000 - (+0.000 %) | tolerance ±1 % |

**The independent route.** Which ULS load factor a barrier item is carried at, reached from the description's own tags by ADR-048's rule — a barrier whose weight is Direct, Calculated or Confirmed-Engineer is SDLs, any other is SDLp, and a barrier_sdl_action = SDLp setting puts every barrier in SDLp. No load case is built, the load layer is not imported and no solver is run, so this route cannot inherit the part a built case reports. The factor itself is read from the standards registry and its status is printed with it.

```
barrier item   : barrier_left
recorded weight: 12.400 kN/m   (tag Calculated)
ADR-048 rule   : the weight in use is tagged Calculated — accurately known
action part    : SDLs
ULS factor     : 1.4   (standards entry AS5100.2:load_factor:SDLs, status code-extracted-unverified)

No load case was built and the load layer was not imported, so this factor cannot have been inherited
from the part a built case reports — which is the exact way ADR-096's barrier-factor bug arose.
The factor is only as good as the standards entry behind it: code-extracted-unverified while gate 1 is open.
```

**Agreement is evidence about the recorded figure, not a guarantee.** It says two routes concur, which is worth having and is not the same as the quantity being correct — both could share a wrong input, and inputs this check depends on may themselves be Assumed.

