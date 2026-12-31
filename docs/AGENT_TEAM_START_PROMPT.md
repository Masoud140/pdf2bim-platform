# Start-the-agents prompt

**2027-01-01.** Paste the block below into a fresh Claude Code session on this repository. It starts the agent
team as the two-role pair §5 of `AGENT_TEAM_ARCHITECTURE.md` describes — Design engineer + independent Checker —
on one bridge, pointed at A26. Nothing in it relaxes a gate, and it asks for no owner decision to begin.

Variants at the end: one for the Extractor's first real score (needs a GA sheet and a key), one for the
history-as-fixture sweep (needs nothing at all).

---

## The prompt

```
Start the agent team on the pdf2bim-platform repository, branch p4-verification.

READ FIRST, IN THIS ORDER, AND DO NOT PLAN BEFORE YOU HAVE:
  docs/NEXT_SESSION.md, docs/CURRENT_STATUS.md,
  docs/P9_AGENT_IMPLEMENTATION_PLAN.md (§4 build order, §5 verification, and the status section),
  docs/AGENT_TEAM_ARCHITECTURE.md (§1 the forbidden-action table),
  docs/STANDING_DESIGNER_REGISTER.md, docs/GAP_REGISTER_ADDENDUM.md,
  DECISIONS.md entries ADR-005, ADR-090, ADR-101, ADR-110, ADR-113, ADR-114, ADR-125, ADR-126, ADR-127, ADR-128.
Then check the actual git state (branch, head, tree, remote) and correct the notes if they disagree with it.

WHAT "START THE AGENTS" MEANS THIS SESSION — the two-role pair, not seven roles:
Run the built P9.4 Design engineer and the built P9.1 Checker as a PAIR on one bridge, on the existing
P9.0 harness. No new framework, no new role, no orchestration layer. P9.5, P9.6 and P9.7 stay unstarted:
P9.5 and P9.6 are gated on owner data, and P9.7 is coordination that two roles do not yet justify.

THE RUN:
1. Bridge SB01 (projects/B12452), girder G01-01. Cache build_sections (63 s) and the combined_actions
   envelope (622 s); the engine takes a frozen actions set and must not rebuild one per candidate.
2. The Design engineer runs first and produces its artefact and run record, as it did on 31 December.
3. The Checker then runs INDEPENDENTLY: same description, its own engine run, and NO SIGHT of the
   designer's working or artefact. Give it the quantity to check, not the answer. Disagreement between
   the two is a finding to be recorded, never reconciled by picking one.
4. Point the pair at A26 as its first real subject: the transfer compression check exceeds on 40 of 45
   BUILT girders across four of the five bridges (SB01 1.09, SB02 1.10, SB41 WB 1.23, SB41 EB 1.07,
   SB42 0.97), and on SB01 G01-01 it is the ONLY failing check beside SLS 0.679, ULS 0.887 and cover 0.836.
   What closes A26 is TWO INDEPENDENT ROUTES TO THE SAME TRANSFER STRESS on one girder — which is exactly
   what a designer/checker pair is for. Candidates, none adopted: the f'cp used at transfer against the
   drawing's own, the k interpolation between 0.5 and 0.6 on the face-stress ratio, the transfer support
   positions, ADR-110's +2 % capacity overstatement.

THE INVARIANTS. These are not style preferences; each one is an ADR and several are pinned by assertions.
  - DETERMINISTIC TESTED CODE PRODUCES EVERY ENGINEERING NUMBER. No agent states a capacity, an action,
    a stress or a utilisation. Every figure in an artefact traces to a recorded run id; one that does not
    is a test failure.
  - ACCEPTANCE IS UNREACHABLE, NOT MERELY REFUSED (ADR-005, ADR-101). No role may name accept_decision;
    tools/new_description.py and tools/query_register.py stay OUT of every allowlist. AI never accepts
    its own assumption or another AI's.
  - NO GAP CLOSES BY A CHANGED NUMBER. A gap closes four ways only: the comparison is made like for like,
    a real input replaces a development placeholder, the designer settles a definition, or a modelling
    idealisation is corrected. If a gap narrows and a description value moved in the same step without an
    accept_decision record, that is a failure.
  - DO NOT RELAX A CHECK TO MAKE A BENCHMARK PASS (ADR-090). Not the limit, not the k interpolation,
    not f'cp. An empty feasible set is a finding and is the correct output when it is the true one.
  - P8.3's acceptance test is PROVISIONAL under ADR-125 (no less conservative than the engineers' on every
    check the platform can evaluate). Every output that uses it says provisional. It is GAMEABLE at tier 1
    and refused there in two places, pinned by three assertions — do not "fix" either refusal.
  - 600 s per-run ceiling (ADR-113). An unattended role never starts an envelope. Raise it per run,
    explicitly, with the reason recorded, or do not run.
  - ONE SCRATCH BRANCH PER RUN, deleted after it, never pushed. Never push to main, never merge,
    never force-push. Commit work to p4-verification only.
  - NO COMPLIANCE CLAIM IS POSSIBLE about any bridge or any decision, gate 1 being closed unanswered
    (ADR-114). State that limitation on every output. A stage marked Done means built and tested,
    not that any bridge is verified.

THE ACCEPTANCE TEST FOR THIS SESSION, and it is the one T30/ADR-122 taught:
Run each role's acceptance against the project's OWN HISTORY as well as its present. An acceptance test
run only against the current record measures the record's wording, not the agent — P9.2 passed against
today's reports and MISSED BOTH defects when run against the records as they were actually written.
Every defective record this project has ever had is in git and the fixtures are free.

WHEN YOU ARE DONE: run the suite and report the real numbers (the baseline is 1041 PASS / 1 FAIL across
53 python suites; the one failure is the deliberately unfixed font-blocked mct writer P3b). Update
docs/CURRENT_STATUS.md, docs/NEXT_SESSION.md and DECISIONS.md, commit to p4-verification and push.
Report in under 150 words: Completed / Tests / Risks / Next. Put the detail in the repository, not in chat.

Work autonomously. Do not ask me to approve reversible technical decisions — record them and continue.
Ask only if something would affect structural safety, the validity of a calculation, or is irreversible.
```

---

## Variant A — the Extractor's first real score (needs one GA sheet and an `ANTHROPIC_API_KEY`)

Replace "THE RUN" with:

```
Run the built P9.3 Extractor on ONE GA sheet of a bridge that already has a committed hand description,
and score it against that description. P9.3 is tested 40/40 and HAS NEVER SEEN A DRAWING: its 6.1 % recall
is a property of a replay fixture and must never be quoted as a result. No PDF is in this repository, so
the sheet has to be supplied. What is measured: recall of Direct values, ZERO invented values, and every
silence raised as a query. A filled-in silent dimension is a failure of the run, not a better score.
```

## Variant B — the history-as-fixture sweep (needs nothing and nobody)

Replace "THE RUN" with:

```
Re-run the acceptance tests of P9.1 (Checker) and P9.2 (Like-for-like auditor) against the records as they
were ACTUALLY WRITTEN at the commits where this project's real defects existed, not against today's
reports. T30 did this for two scope decisions and both were missed. The honest expectation is that a third
wording accident exists; find it. The fixtures are in git, cost nothing and need no model and no owner.
```
