import unittest

from rootcause_drc.baseline import diagnose
from rootcause_drc.generate import generate_cases
from rootcause_drc.geometry import spacing_violations
from rootcause_drc.repair import apply_action, plan_repair
from rootcause_drc.schema import RootCause
from rootcause_drc.verify import verify_transaction


class RootCauseDRCTest(unittest.TestCase):
    def test_generator_creates_real_spacing_violations(self):
        for case in generate_cases(24):
            self.assertTrue(spacing_violations(case.shapes, case.rule), case.case_id)

    def test_diagnosis_matches_explicit_synthetic_cause(self):
        for case in generate_cases(24):
            self.assertEqual(diagnose(case).root_cause, case.expected_root_cause)

    def test_supported_repairs_are_transactionally_accepted(self):
        supported = {RootCause.RESIDUAL_JOG, RootCause.CONGESTION, RootCause.PIN_ACCESS, RootCause.VIA_PROXIMITY}
        for case in generate_cases(36):
            if case.expected_root_cause not in supported:
                continue
            action = plan_repair(case, diagnose(case))
            self.assertIsNotNone(action)
            result = verify_transaction(case, apply_action(case, action))
            self.assertTrue(result.accepted, (case.case_id, result.reasons))

    def test_fixed_and_ambiguous_cases_are_not_edited(self):
        for case in generate_cases(36):
            if case.expected_root_cause in {RootCause.FIXED_OBSTRUCTION, RootCause.UNSUPPORTED}:
                self.assertIsNone(plan_repair(case, diagnose(case)))


if __name__ == "__main__":
    unittest.main()
