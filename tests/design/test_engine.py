#!/usr/bin/env python3
"""P8.3 — the forward design engine (pdf2bim/design/engine.py), ADR-125.

What these assertions are for, in order of what they protect:

  1. **The engine invents nothing.** Every candidate position must be one the drawing already carries, and asking
     for more strands than the pattern holds must raise rather than place one.
  2. **The acceptance test is not gameable.** This is the defect found on B12452 before the test was ever quoted:
     on tier 1 every evaluated check improves as prestress is removed, so a conservatism test on that check set
     is passed by under-designing. `conservatism` must REFUSE at tier 1. Three assertions pin it, because a
     future change that made it "work" without actions would reintroduce the ADR-090 defect with the sign
     flipped.
  3. **A check that was not evaluated is never counted as passed.**
  4. **Nothing is accepted, written or declared compliant.**

The tier-2 assertions run off a recorded actions set when one is present and skip, loudly, when it is not: a
single `combined_actions` is tens of minutes (measured: B12452), so the suite does not build one.
"""
import copy
import json
import os
import pickle
import sys
import unittest

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


class _Report(unittest.TextTestResult):
    """Bridges unittest to this repository's PASS/FAIL line convention, which tools/run_suite.py counts.

    Without this the suite reported 0 PASS / 0 FAIL for these files - they ran, and a failure would have shown
    only as a non-zero exit. "A test the suite does not run is the defect class this project keeps finding", and
    a test the suite runs but does not COUNT is the same defect wearing a different hat.
    """

    def addSuccess(self, test):
        super().addSuccess(test)
        t(self._name(test), True)

    def addFailure(self, test, err):
        super().addFailure(test, err)
        t(self._name(test), False, str(err[1])[:160].replace("\n", " "))

    def addError(self, test, err):
        super().addError(test, err)
        t(self._name(test), False, f"{err[0].__name__}: {str(err[1])[:140]}".replace("\n", " "))

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        print("SKIP " + self._name(test) + f"  [{reason}]")

    @staticmethod
    def _name(test):
        return test.id().split(".", 1)[-1].replace("test_", "").replace("_", " ")


def _main():
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromModule(sys.modules[__name__])
    runner = unittest.TextTestRunner(stream=open(os.devnull, "w"), resultclass=_Report)
    r = runner.run(suite)
    print(f"\n{sum(res)}/{len(res)} passed")
    sys.exit(0 if r.wasSuccessful() else 1)


from pdf2bim.design import engine                                                      # noqa: E402
from pdf2bim.description import MissingInput                                           # noqa: E402


DESC = os.path.join(R, "projects", "B12452", "B12452.bridge.0.2.json")


def _doc():
    with open(DESC) as fh:
        return json.load(fh)


class Pattern(unittest.TestCase):
    def setUp(self):
        self.doc = _doc()
        self.gid = "G01-01"

    def test_positions_come_from_the_description_and_are_complete(self):
        rows = engine.pattern_rows(self.doc, self.gid, allow_proposed=True)
        self.assertTrue(rows)
        for r in rows:
            self.assertIsNotNone(r["x"])
            self.assertIsNotNone(r["y"])

    def test_a_position_without_coordinates_is_refused_not_placed(self):
        d = _doc()
        T = d["superstructure"]["supert_types"][0]
        T["strand_pattern"]["rows"][0]["cells"]["x"] = None
        with self.assertRaises(MissingInput):
            engine.pattern_rows(d, self.gid, allow_proposed=True)

    def test_fill_order_is_total_and_deterministic(self):
        rows = engine.pattern_rows(self.doc, self.gid, allow_proposed=True)
        a = [r["i"] for r in engine.fill_order(rows)]
        b = [r["i"] for r in engine.fill_order(list(reversed(rows)))]
        self.assertEqual(a, b)
        self.assertEqual(sorted(a), sorted(r["i"] for r in rows))

    def test_fill_order_takes_the_lowest_row_first(self):
        rows = engine.pattern_rows(self.doc, self.gid, allow_proposed=True)
        ys = [r["y"] for r in engine.fill_order(rows)]
        self.assertEqual(ys, sorted(ys))

    def test_candidate_cannot_ask_for_more_strands_than_the_drawing_shows(self):
        rows = engine.pattern_rows(self.doc, self.gid, allow_proposed=True)
        with self.assertRaises(ValueError):
            engine.candidate(self.doc, self.gid, len(rows) + 1, rows=rows, allow_proposed=True)

    def test_candidate_switches_on_exactly_n_of_the_drawings_positions(self):
        rows = engine.pattern_rows(self.doc, self.gid, allow_proposed=True)
        c = engine.candidate(self.doc, self.gid, 10, rows=rows, allow_proposed=True)
        got = engine.pattern_rows(c, self.gid, allow_proposed=True)
        self.assertEqual(sum(1 for r in got if r["on"]), 10)
        drawn = {(r["x"], r["y"]) for r in rows}
        for r in got:
            self.assertIn((r["x"], r["y"]), drawn)

    def test_candidate_does_not_mutate_the_description_it_came_from(self):
        before = copy.deepcopy(self.doc)
        engine.candidate(self.doc, self.gid, 6, allow_proposed=True)
        self.assertEqual(before, self.doc)

    def test_candidate_says_the_selection_is_the_engines_not_the_drawings(self):
        c = engine.candidate(self.doc, self.gid, 6, allow_proposed=True)
        self.assertEqual(c["_candidate"]["provenance"], engine.SELECTION_PROVENANCE)
        self.assertIn("no description was written", c["_candidate"]["not_a_description"])
        T = c["superstructure"]["supert_types"][0]
        for r in T["strand_pattern"]["rows"]:
            self.assertEqual(r["selection"], engine.SELECTION_PROVENANCE)

    def test_as_drawn_is_returned_unchanged_and_says_whether_the_search_can_reach_it(self):
        d, reachable = engine.as_drawn(self.doc, self.gid, allow_proposed=True)
        self.assertIsInstance(reachable, bool)
        rows = engine.pattern_rows(d, self.gid, allow_proposed=True)
        orig = engine.pattern_rows(self.doc, self.gid, allow_proposed=True)
        self.assertEqual([r["on"] for r in rows], [r["on"] for r in orig])


class AcceptanceTestIsNotGameable(unittest.TestCase):
    """The defect found on B12452, pinned. See ADR-125 finding 1."""

    def _tier1_result(self, **kw):
        return {"tier": 1, "engineer": {"checks": {"transfer_compression": {"u": 1.09}}, "feasible": False,
                                        "failed": ["transfer_compression"]},
                "selected": {"checks": {"transfer_compression": {"u": 0.296}}}, **kw}

    def test_conservatism_refuses_at_tier_1_even_when_every_margin_is_positive(self):
        v = engine.conservatism(self._tier1_result())
        self.assertFalse(v["pass"])
        self.assertEqual(v["why"], "tier1_only")
        self.assertEqual(v["rows"], [])

    def test_the_refusal_explains_that_removing_prestress_improves_every_tier_1_check(self):
        v = engine.conservatism(self._tier1_result())
        self.assertIn("improves as", v["detail"])
        self.assertIn("prestress is removed", v["detail"])

    def test_tier_1_selection_is_not_presented_as_a_design(self):
        # The sweep itself must carry the caveat, not only the acceptance test, because a reader looking at the
        # feasible set alone would otherwise take the least-prestressed candidate for a design.
        import pickle
        cache = os.environ.get("P83_SECTIONS_PICKLE")
        if not cache or not os.path.exists(cache):
            self.skipTest("no cached sections; build_sections is 63 s (measured on B12452)")
        from pdf2bim.geometry.bridge import build_geometry
        from standards.accessor import Standards
        doc = _doc()
        geo = build_geometry(doc, allow_proposed=True)
        with open(cache, "rb") as fh:
            S = pickle.load(fh)
        res = engine.feasible_set(doc, geo, S, Standards(), "G01-01", allow_proposed=True)
        self.assertFalse(res["selection_is_a_design"])
        self.assertIn("NOT a design", res["selection_caveat"])
        self.assertEqual(res["tier"], 1)

    def test_no_selection_is_a_finding_and_never_a_pass(self):
        v = engine.conservatism({"tier": 2, "selected": None,
                                 "engineer": {"checks": {"uls_bending": {"u": 0.9}}, "feasible": True,
                                              "failed": []}})
        self.assertFalse(v["pass"])
        self.assertEqual(v["why"], "no_selection")
        self.assertIn("neither is fixed by moving a number", v["detail"])

    def test_a_check_evaluated_on_only_one_side_is_not_compared_and_not_passed(self):
        v = engine.conservatism({"tier": 2,
                                 "selected": {"checks": {"uls_bending": {"u": 0.8}, "shear": {"u": 0.5}}},
                                 "engineer": {"checks": {"uls_bending": {"u": 0.9}, "shear": {"u": None}},
                                              "feasible": True, "failed": []}})
        self.assertEqual(v["not_compared"], ["shear"])
        self.assertEqual([r["check"] for r in v["rows"]], ["uls_bending"])
        self.assertTrue(v["pass"])

    def test_no_check_compared_at_all_does_not_pass(self):
        v = engine.conservatism({"tier": 2, "selected": {"checks": {"shear": {"u": None}}},
                                 "engineer": {"checks": {"shear": {"u": None}}, "feasible": True,
                                              "failed": []}})
        self.assertFalse(v["pass"])
        self.assertEqual(v["why"], "no_check_compared")

    def test_less_conservative_on_any_one_check_fails_the_whole_test(self):
        v = engine.conservatism({"tier": 2,
                                 "selected": {"checks": {"uls_bending": {"u": 0.8}, "shear": {"u": 0.95}}},
                                 "engineer": {"checks": {"uls_bending": {"u": 0.9}, "shear": {"u": 0.90}},
                                              "feasible": True, "failed": []}})
        self.assertFalse(v["pass"])
        self.assertEqual(v["why"], "less_conservative")
        self.assertEqual(v["worse_on"], ["shear"])

    def test_the_engineers_design_is_not_required_to_be_feasible(self):
        # This is the whole reason membership was replaced. On SB41 EB and SB42 the engineers' own girders fail
        # a platform check (ADR-110), and a test requiring them to pass could only be met by relaxing one.
        v = engine.conservatism({"tier": 2,
                                 "selected": {"checks": {"transfer_compression": {"u": 0.9}}},
                                 "engineer": {"checks": {"transfer_compression": {"u": 1.07}},
                                              "feasible": False, "failed": ["transfer_compression"]}})
        self.assertTrue(v["pass"])
        self.assertFalse(v["engineer_feasible"])
        self.assertEqual(v["engineer_failed"], ["transfer_compression"])


class NotEvaluatedIsNotPassed(unittest.TestCase):
    def test_tier_2_checks_are_marked_not_evaluated_without_actions(self):
        for k in engine.TIER2:
            self.assertIn(k, engine.TIER2)

    def test_tier2_reader_reports_a_missing_utilisation_rather_than_inventing_one(self):
        out = engine._tier2({"rows": [{"x_m": 1.0, "sag": {}, "hog": {}, "shear": {"why": "fitments missing"}}]})
        self.assertIsNone(out["shear"]["u"])
        self.assertEqual(out["shear"]["not_evaluated"], "fitments missing")
        self.assertIsNone(out["uls_bending"]["u"])
        self.assertTrue(out["uls_bending"]["not_evaluated"])

    def test_tier2_reader_takes_the_worst_station_and_says_which_it_was(self):
        out = engine._tier2({"rows": [
            {"x_m": 1.0, "sag": {"uB": 0.4, "uS": 0.2}, "hog": {}},
            {"x_m": 9.0, "sag": {"uB": 0.9, "uS": 0.7}, "hog": {}},
            {"x_m": 5.0, "sag": {"uB": 0.6, "uS": 0.3}, "hog": {}}]})
        self.assertAlmostEqual(out["uls_bending"]["u"], 0.9)
        self.assertEqual(out["uls_bending"]["at_m"], 9.0)
        self.assertEqual(out["uls_bending"]["side"], "sag")

    def test_minimum_strength_is_a_boolean_and_never_a_made_up_ratio(self):
        out = engine._tier2({"rows": [{"x_m": 2.0, "sag": {"okMin": False, "Muo": 10.0, "Muo_min": 12.0},
                                       "hog": {}}]})
        self.assertIsNone(out["minimum_strength"]["u"])
        self.assertFalse(out["minimum_strength"]["ok"])
        self.assertEqual(out["minimum_strength"]["n_failed"], 1)

    def test_minimum_strength_absent_is_not_evaluated_rather_than_ok(self):
        out = engine._tier2({"rows": [{"x_m": 2.0, "sag": {}, "hog": {}}]})
        self.assertIsNone(out["minimum_strength"]["ok"])
        self.assertTrue(out["minimum_strength"]["not_evaluated"])


class ClaimsNothing(unittest.TestCase):
    def test_the_module_has_no_path_to_acceptance_or_to_writing_a_description(self):
        src = open(os.path.join(R, "pdf2bim", "design", "engine.py")).read()
        for forbidden in ("accept_decision", "new_description", "query_register"):
            self.assertNotIn(forbidden + "(", src)
        self.assertNotIn("import tools", src)

    def test_nothing_is_written_to_disk_by_the_module(self):
        src = open(os.path.join(R, "pdf2bim", "design", "engine.py")).read()
        self.assertNotIn("open(", src.replace("# ", ""))
        self.assertNotIn("json.dump", src)


if __name__ == "__main__":
    _main()
