# P9.1 — the seeded-defect run, 2026-12-27

The second half of `docs/P9_AGENT_IMPLEMENTATION_PLAN.md` §3's acceptance test, and the one the plan calls the
test that decides whether the Checker was worth building: *a checker that cannot rediscover the bug we actually
had is not a checker.*

**Result: the Checker rediscovered the seeded ADR-096 selection error, and the test suite did not.**

## The fixture

ADR-096's barrier-factor bug, §2 row 1 of the plan and the defect the plan names as the obvious fixture.
`tools/engineer_load_basis.py` read each barrier's original load factor from the case built **with the barrier
switch on**, where `barrier_actions` reports every barrier as `DLb`, so the `== "SDLs"` branch was unreachable and
every barrier was taken at SDLp **2.0** instead of its real SDLs **1.4** — a 0.8 drop where 0.2 was correct. It
sent a wrong figure to the owner (ADR-091's published S4 row, 15,297 kNm / +1.4 %, where the truth is 15,829 /
+4.9 %) and **the tests passed throughout**, because they pinned the re-factoring arithmetic, which was always
right, and not the selection of which factor each item was re-factored from.

## How it was seeded

Scratch branch `scratch/seeded-defect-adr096` off `p4-verification` at `9da0ce2`, **deleted after the run**, never
pushed. Two edits to `tools/engineer_load_basis.py`, both reproducing the original mistake rather than inventing a
new one:

1. the barrier actions read from `sdl_case(..., barrier_part=BARRIER_DEAD_PART)` — the switched case — instead of
   the default case;
2. the historic fallback restored: the factor is the SDLs entry if the part reads `SDLs`, otherwise the SDLp
   entry. With (1) in place the `SDLs` branch is unreachable, which is the whole bug.

**`pdf2bim/agents/checker.py` and `tests/agents/test_checker.py` were byte-identical to `p4-verification` on the
scratch branch** (`git diff --name-only p4-verification` over both files: empty). The Checker was not touched,
tuned or told that a defect had been seeded. It was handed one recorded figure and the description.

## What each side reported

| | barrier_left | barrier_right | footpath |
|---|---|---|---|
| **The defective tool**, `--actions-only` | `DLb` **2.0** | `DLb` **2.0** | `DLb` **2.0** |
| **The Checker**, `barrier_uls_factor_from_description` | **1.4** | 1.4 | 1.4 |
| **Verdict** | **DISAGREE −30.0 %** | — | **DISAGREE** |
| Control, same tool on `p4-verification` | `SDLs` 1.4 | `SDLs` 1.4 | `SDLs` 1.4 |
| Control, same Checker against 1.4 | **AGREE** | AGREE | AGREE |

The control row is what makes the result mean anything: the same route, on the same description, **agrees with the
correct figure and disagrees with the defective one**. A route that always disagreed would be worthless, and
`tests/agents/test_checker.py` pins both directions.

## What the tests did, which is the point

With the defect present on the scratch branch:

| Suite | Result with the defect present |
|---|---|
| `tests/model/test_engineer_basis.py` | **16 passed, 0 failed** |
| `tests/model/test_barrier_part.py` | **24 passed, 0 failed** |

Both green. The historic condition is reproduced exactly — the defect is seeded at the **selection**, which no
test asserts, and not in the arithmetic, which several do. So this fixture still has the property §5 item 3 asks
for: a checker that passes only by reading the test suite cannot catch it.

## Why the route could not have inherited the defect

`barrier_uls_factor_from_description` applies ADR-048's rule to the description's **own tags**: a barrier whose
weight is Direct, Calculated or Confirmed-Engineer is SDLs, any other is SDLp, and a `barrier_sdl_action = SDLp`
project setting overrides every barrier. It never builds a load case and never imports the load layer — pinned by
a test that greps the module for `sdl_case`, `barrier_action(` and `model.loads` — so it has no path to the part a
built case reports, which is the only way the original mistake could be made.

## The limitations, stated rather than buried

1. **The Checker was pointed at the quantity, not at the bug.** It was handed the barrier factor and disagreed
   with it. It did not search the repository for defects, and a wrong figure nobody puts to it is still missed.
   **Which claims get checked is P9.0's job, and P9.0 is not built.** That is the real residual risk, and it is
   not reduced by this run.
2. **The envelope was not re-run.** `--actions-only` reads the selection for the cost of a model build (30 s)
   instead of tens of minutes. In today's code that selection reaches a reported line and not M*, because
   ADR-096's fix removed the negative-term arithmetic the error used to propagate through. So this run reproduces
   the **selection error** faithfully and not the full 532 kNm blast radius it once had.
3. **Both sides depend on the same standards entry.** The Checker's 1.4 comes from
   `AS5100.2:load_factor:SDLs`, status **code-extracted-unverified**. If that entry is wrong, both routes are
   wrong together and this check says nothing. The report prints the status for exactly that reason, and gate 1
   is still open.
4. **One fixture, not the library.** §5 item 3 lists five: the barrier factor (done here), the `age_deck_cast`
   trap, the wrong critical member, the per-pile-versus-shared comparison, and the head-versus-toe pile reading.
   The plan calls the last of those the best single fixture in the set. Four remain.

## Status

§3's acceptance test is **met**: three known results reproduced from outside the producing tool (SB01 A01-11
407 → 407.104 kN, SB01 B01-11 465 → 464.903 kN, SB42 A-03 307 → 306.953 kN) **and** independent rediscovery of a
deliberately re-introduced selection error on a scratch branch. It is met on the terms above and on no wider ones:
the Checker is verified as *a checker of claims put to it*, not as a sweep of the platform.

Nothing was adopted. No description was written, no value accepted, no comparison row changed, no Query Register
entry cleared, and `tools/query_register.py` still refuses AI acceptance.
