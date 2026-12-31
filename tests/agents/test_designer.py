#!/usr/bin/env python3
"""P9.4 — the Design engineer role (pdf2bim/agents/designer.py), ADR-126.

The acceptance test, each clause mechanical:

  * **no design at tier 1** — refused with the reason (ADR-125 finding 1). Two assertions, because this is the
    one guard whose removal would turn the role into a generator of under-designs that pass their own test.
  * **every unevaluated check raised as a query** — counted against the result, not read off the artefact.
  * **zero engineering numbers of its own** — the module must contain no arithmetic on a utilisation, and the
    artefact must carry only figures present in the result.
  * **the conservatism verdict reported whatever it says**, failures included.

Plus the harness properties the role must have: acceptance unreachable, no description writer and no register
tool on the allowlist, and a forbidden tool recorded before it is refused.
"""
import os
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


from pdf2bim.agents import designer                                                    # noqa: E402
from pdf2bim.agents.harness import (DESIGNER, ForbiddenTool, Role, Run,                # noqa: E402


                                    FORBIDDEN_EVERYWHERE)


def _result(**kw):
    """A result shaped like engine.feasible_set's, with nothing unevaluated unless a test says so."""
    base = {
        "stage": "P8.3 v1", "adr": "ADR-125", "girder": "G01-01", "tier": 2,
        "varied": "strand selection", "held_fixed": "geometry", "tier_note": "tier 2",
        "selection_rule": "fewest strands among the feasible candidates",
        "selection_is_a_design": True, "selection_caveat": None,
        "feasible": [30, 32], "monotone_in": {},
        "candidates": [{"candidate": {"n_strands": 30}, "feasible": True, "failed": [],
                        "governing_check": "uls_bending", "governing_u": 0.81, "not_evaluated": []}],
        "selected": {"candidate": {"n_strands": 30, "provenance": designer and "positions Direct"},
                     "governing_check": "uls_bending", "governing_u": 0.81,
                     "checks": {"uls_bending": {"u": 0.81}}, "not_evaluated": []},
        "engineer": {"feasible": False, "failed": ["transfer_compression"],
                     "checks": {"uls_bending": {"u": 0.88}}, "not_evaluated": []},
        "engineer_reachable_by_fill_order": True,
    }
    base.update(kw)
    return base


class NoDesignOnTier1(unittest.TestCase):
    def test_design_refuses_without_a_frozen_actions_set(self):
        with self.assertRaises(designer.NoActionsSet):
            designer.design({}, {}, {}, None, "G01-01", actions=None)

    def test_the_refusal_names_the_defect_and_what_to_run(self):
        try:
            designer.design({}, {}, {}, None, "G01-01", actions=None)
        except designer.NoActionsSet as exc:
            msg = str(exc)
        self.assertIn("improve", msg.replace("improves", "improve"))
        self.assertIn("8 of the drawing's 48 strands", msg)
        self.assertIn("combined_actions", msg)


class QueriesEveryUnevaluatedCheck(unittest.TestCase):
    def test_an_unevaluated_check_on_the_selection_becomes_a_query(self):
        r = _result()
        r["selected"]["not_evaluated"] = ["shear"]
        r["selected"]["checks"]["shear"] = {"not_evaluated": "fitments missing"}
        qs = designer.queries(r)
        self.assertEqual([q["check"] for q in qs], ["shear"])
        self.assertIn("fitments missing", qs[0]["question"])

    def test_an_unevaluated_check_on_the_engineer_becomes_a_query_too(self):
        r = _result()
        r["engineer"]["not_evaluated"] = ["minimum_strength"]
        r["engineer"]["checks"]["minimum_strength"] = {"not_evaluated": "Muo not computed"}
        self.assertEqual([q["check"] for q in designer.queries(r)], ["minimum_strength"])

    def test_a_check_compared_on_one_side_only_becomes_a_query(self):
        r = _result(conservatism={"pass": True, "why": "ok", "rows": [], "not_compared": ["cover"]})
        self.assertEqual([q["check"] for q in designer.queries(r)], ["cover"])

    def test_a_query_is_raised_once_even_when_both_sides_lack_the_check(self):
        r = _result(conservatism={"pass": True, "why": "ok", "rows": [], "not_compared": ["shear"]})
        for side in ("selected", "engineer"):
            r[side]["not_evaluated"] = ["shear"]
            r[side]["checks"]["shear"] = {"not_evaluated": "fitments missing"}
        self.assertEqual([q["check"] for q in designer.queries(r)], ["shear"])

    def test_an_unreachable_engineer_pattern_is_raised_as_a_query_about_the_search_order(self):
        r = _result(engineer_reachable_by_fill_order=False)
        self.assertIn("search_order", [q["check"] for q in designer.queries(r)])

    def test_no_queries_when_everything_was_evaluated_on_both_sides(self):
        r = _result(conservatism={"pass": True, "why": "ok", "rows": [], "not_compared": []})
        self.assertEqual(designer.queries(r), [])


class ReportsWhateverTheVerdictSays(unittest.TestCase):
    def test_a_failing_verdict_is_reported_as_FAIL_and_names_the_check(self):
        r = _result(conservatism={"pass": False, "why": "less_conservative", "worse_on": ["shear"],
                                  "not_compared": [],
                                  "rows": [{"check": "shear", "platform": 0.95, "engineer": 0.90,
                                            "margin": -0.05, "no_less_conservative": False}]})
        md = designer.report_markdown(r)
        self.assertIn("**FAIL**", md)
        self.assertIn("less_conservative", md)
        self.assertIn("**NO**", md)

    def test_a_tier_1_result_is_reported_as_not_a_design(self):
        r = _result(tier=1, selection_is_a_design=False,
                    selection_caveat="tier 1 only: this selection is NOT a design.",
                    conservatism={"pass": False, "why": "tier1_only", "rows": [], "not_compared": [],
                                  "detail": "the acceptance test needs tier 2."})
        md = designer.report_markdown(r)
        self.assertIn("not a design", md)
        self.assertIn("tier1_only", md)

    def test_the_artefact_says_the_engineers_design_need_not_be_feasible(self):
        md = designer.report_markdown(_result(conservatism={"pass": True, "why": "ok", "rows": [],
                                                            "not_compared": []}))
        self.assertIn("not** required to be feasible", md)
        self.assertIn("NOT feasible", md)

    def test_the_artefact_carries_preliminary_not_for_construction(self):
        md = designer.report_markdown(_result(conservatism={"pass": True, "why": "ok", "rows": [],
                                                            "not_compared": []}))
        self.assertIn("Preliminary — not for construction", md)
        self.assertIn("no compliance claim", md.replace("nothing below carries a compliance claim",
                                                        "no compliance claim"))

    def test_a_non_monotone_search_order_is_stated_in_the_artefact(self):
        r = _result(monotone_in={"transfer_tension": False, "uls_bending": True},
                    conservatism={"pass": True, "why": "ok", "rows": [], "not_compared": []})
        self.assertIn("not monotone in transfer_tension", designer.report_markdown(r))

    def test_the_query_count_in_the_artefact_matches_the_queries(self):
        r = _result(conservatism={"pass": True, "why": "ok", "rows": [], "not_compared": ["cover", "shear"]})
        r["queries"] = designer.queries(r)
        self.assertIn("## Queries — 2", designer.report_markdown(r))


class ProducesNoNumberOfItsOwn(unittest.TestCase):
    def test_the_module_never_computes_a_utilisation(self):
        src = open(os.path.join(R, "pdf2bim", "agents", "designer.py")).read()
        body = "\n".join(l for l in src.splitlines() if not l.strip().startswith("#"))
        for op in (' / ', ' * ', 'sqrt', 'math.'):
            self.assertNotIn(op, body.split('def report_markdown')[0].split('"""')[-1],
                             f"arithmetic {op!r} in the policy half of the role")

    def test_the_module_cannot_reach_acceptance_a_description_or_the_register(self):
        src = open(os.path.join(R, "pdf2bim", "agents", "designer.py")).read()
        for forbidden in ("accept_decision", "new_description", "query_register"):
            self.assertNotIn(forbidden + "(", src)

    def test_every_figure_in_the_artefact_comes_from_the_result(self):
        r = _result(conservatism={"pass": True, "why": "ok", "not_compared": [],
                                  "rows": [{"check": "uls_bending", "platform": 0.81, "engineer": 0.88,
                                            "margin": 0.07, "no_less_conservative": True}]})
        md = designer.report_markdown(r)
        self.assertIn("0.810", md)
        self.assertIn("0.880", md)
        self.assertIn("+0.070", md)


class TheRoleItself(unittest.TestCase):
    def test_the_role_requires_an_artefact_and_names_it(self):
        self.assertTrue(DESIGNER.artefact)
        self.assertIn("design", DESIGNER.artefact)

    def test_acceptance_is_not_on_the_allowlist_and_cannot_be_put_there(self):
        self.assertFalse(DESIGNER.tools & FORBIDDEN_EVERYWHERE)
        with self.assertRaises(ValueError):
            Role(name="designer-with-acceptance", tools=frozenset(DESIGNER.tools | {"accept_decision"}),
                 forbids=DESIGNER.forbids, artefact=DESIGNER.artefact)

    def test_no_description_writer_and_no_register_tool_on_the_allowlist(self):
        for t in DESIGNER.tools:
            self.assertNotIn("new_description", t)
            self.assertNotIn("query_register", t)

    def test_no_solver_or_envelope_tool_on_the_allowlist(self):
        for t in DESIGNER.tools:
            self.assertNotIn("combined_actions", t)
            self.assertNotIn("substructure", t)

    def test_the_contract_forbids_designing_on_tier_1_and_claiming_compliance(self):
        self.assertIn("design on tier 1", DESIGNER.forbids)
        self.assertIn("design while a check went unevaluated", DESIGNER.forbids)
        self.assertIn("relaxing a check to admit a candidate", DESIGNER.forbids)
        self.assertIn("compliance claim", DESIGNER.forbids)

    def test_a_forbidden_tool_is_recorded_before_it_is_refused(self):
        run = Run(role=DESIGNER, project="T")
        with self.assertRaises(ForbiddenTool):
            run.call("tools/new_description.py", lambda: None)
        self.assertEqual(run.state, "refused")
        self.assertEqual(run.refusals[0]["tool"], "tools/new_description.py")
        self.assertIn("tools/new_description.py", str(run.record()))

    def test_the_run_record_states_that_no_number_was_produced(self):
        run = Run(role=DESIGNER, project="T")
        self.assertIn("produced no engineering number of its own", run.record()["note"])

    def test_the_ceiling_is_the_conservative_default_and_not_raised(self):
        self.assertEqual(designer.DESIGNER_CEILING_S, 600.0)


if __name__ == "__main__":
    _main()
