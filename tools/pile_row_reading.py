#!/usr/bin/env python3
"""Which reading of a pile's axial force a COMPARISON ROW may use (ADR-100, T20).

The platform carries two readings and they differ by the shaft's own weight:

  * `piles[<id>][<ls>]["N"]["max"]` — the maximum over every element of the pile. Under gravity that is at the
    TOE, which carries the whole shaft's own weight as well as what the superstructure delivers.
  * `piles[<id>][<ls>]["N"]["head_max"]` — the reading at the pile HEAD, which is the location drawing 0201
    table 1 is stated at (the owner, 2026-12-21, ADR-094).

A row set against that drawing must use the second. Every one of the five `projects/*/compare_report.py` writers
used the first, because until T20 the schedule carried no head reading at all; the 28 re-issued rows in the
committed reports are right only because a human re-issued them by hand from `tools/pile_head_reissue.py`
(ADR-103), and re-running any writer would have regenerated the whole-pile figure under the re-issue note.

This module is the one place that choice is made, so it can be pinned by a test. It does not compute anything:
it selects a recorded reading, or REFUSES. A run whose schedule predates T20 has no head reading, and a refusal
is the only correct answer there — printing the whole-pile figure against a head-stated benchmark is the defect,
and printing it silently is what made the defect survive a month of green suites.
"""


class NoHeadReading(RuntimeError):
    """This run's schedule carries no pile head reading, so no row against drawing 0201 can be written from it."""


HEAD, WHOLE = "head", "whole-pile"


def has_head(entry, ls):
    """True where this pile's schedule entry carries a head reading at limit state `ls`."""
    try:
        return entry[ls]["N"].get("head_max") is not None
    except (KeyError, TypeError, AttributeError):
        return False


def pile_row_N(entry, ls, reading=HEAD):
    """The axial force a comparison row should carry for one pile, and the governing combination row.

    `reading=HEAD` is the only one a row against drawing 0201 table 1 may use. Raises `NoHeadReading` where the
    run does not carry it, rather than falling back: the fallback is larger, reads better against the benchmark,
    and is wrong — which is exactly why it must not be silent.
    """
    N = entry[ls]["N"]
    if reading == WHOLE:
        return float(N["max"]), N.get("gmax")
    if reading != HEAD:
        raise ValueError(f"reading must be {HEAD!r} or {WHOLE!r}, not {reading!r}")
    if N.get("head_max") is None:
        raise NoHeadReading(
            "this run's schedule carries no pile head reading (`N.head_max`), only the whole-pile maximum, which "
            "under gravity is at the toe and includes the shaft's own weight. Drawing 0201 table 1 is stated at "
            "the pile head (ADR-094), so no row against it can be written from this run. Re-run the model with "
            "the current code, which records both readings, or re-issue the row with tools/pile_head_reissue.py. "
            "Falling back to the whole-pile figure is ADR-100's defect and this module will not do it.")
    return float(N["head_max"]), N.get("head_gmax")


def worst_pile(piles, ls, reading=HEAD):
    """(pile id, value, governing row) of the pile carrying the largest `reading` at `ls`, over a group."""
    best = None
    for pid, entry in piles.items():
        v, gov = pile_row_N(entry, ls, reading)
        if best is None or v > best[1]:
            best = (pid, v, gov)
    return best
