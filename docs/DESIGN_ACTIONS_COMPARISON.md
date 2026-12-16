# Design actions M* by load case: platform vs engineer's program (2026-12-16)

INDICATIVE. Mid-span, girders 42-S1-05 (SB42) and 41A-S3-04 (SB41 EB). Platform values are read from the integrated-model combined actions
(`tools/ca_pickle_build.py` then `tools/case_moments_midspan.py`). Nothing was changed to match a report figure.

## Finding 1: the span is NOT the cause
- SB41: platform bearing chord 24.884 m vs engineer 24.886 m. SB42: 31.279 vs 31.283 m. The 25.710 / 32.180 m values are end-to-end lengths, used only by the loss analysis.
- Earlier "span differs by 3.3 %" is withdrawn.

## Finding 2: the two M* are built differently (not like for like)
- Engineer's program: staged, simple-span (erection, construction, SDL, thermal, live), ULS-factored contributions that add to the printed total. Its factors are NOT printed in the RTF.
- Platform: one integrated model, all dead load in one stage, factors from the combination rows (ULS-B: DLc 1.2, SDLp 2.0, SDLs 1.4, M1600 1.8; code-extracted, unverified).
- Earlier comparison of his factored erection/construction against the platform's UNFACTORED Msw / Mwet (+25 %, +27 %) was not like for like and is withdrawn.

## Platform factored contributions vs engineer's lines (kNm, mid-span)
| Item | SB42 platform | SB42 engineer | SB41 EB platform | SB41 EB engineer |
|---|---|---|---|---|
| Self weight (DLc x 1.2) vs erection + construction | 4,088 | 4,939 | 2,581 | 2,438 |
| SDL (SDLp x 2.0 + SDLs x 1.4) vs SDL | 3,127 | 1,829 | 1,572 | 852 |
| Live (M1600 x 1.8) vs live | 8,897 | 8,305 | 5,859 | 4,626 |
| Total printed | 16,354 | 15,089 | 10,304 | 7,916 (report table 4-31: 9,023) |

Unfactored platform: SB42 DLc 3,406, SDLp 949.5, SDLs 877.3, M1600 4,943. SB41 DLc 2,151, SDLp 406.8, SDLs 542.2, M1600 3,255.
Platform staged simple-span (stage_moments_at, unfactored): SB42 Msw 2,054 + Mwet 1,878; SB41 Msw 1,223 + Mwet 1,024.

## What it says
- Largest gap on SB41 EB is live load: platform M1600 x 1.8 is +27 % over his live line. On SB42 it is +7 %.
- SDL: platform factored SDL is 1.7 to 1.8 x his. The platform carries the haunch as SDL at 2.0 (ADR-054); SDL surfacing/barrier weights are placeholders in the losses analysis. His factor is unknown.
- Self weight: platform one-stage integrated DLc is 17 % below his on SB42 and 6 % above his on SB41, so the sign flips. This points to different section/load definitions, not to a factor.
- Cause cannot be settled further without his load inputs.

## Needed (one item) to close A20 / A21
- The engineer's program loading/factor input for 42-S1-05: the ULS factors on erection, construction, SDL, live, and the live-load distribution to this beam.
- Until then: no platform number changes. SB41 EB stays "not important" per the owner.
