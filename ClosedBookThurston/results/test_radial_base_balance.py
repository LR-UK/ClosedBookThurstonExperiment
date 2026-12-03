"""Local algebra checks of the radial base-energy calibrations, not the theorem."""

import json
from pathlib import Path
import unittest

import numpy as np


REPORT = {}


def normalized(values, weights):
    return values/np.sum(weights*np.abs(values))


class RadialBaseBalanceChecks(unittest.TestCase):
    def test_intersection_root_bound_and_pairing_distinction(self):
        rng = np.random.default_rng(421501)
        max_ratio = 0.0
        for _ in range(1200):
            size = int(rng.integers(3, 90))
            weights = rng.random(size)
            weights /= weights.sum()
            q = normalized(rng.exponential(size=size)*np.exp(
                1j*rng.uniform(-np.pi, np.pi, size)), weights)
            p = normalized(rng.exponential(size=size)*np.exp(
                1j*rng.uniform(-np.pi, np.pi, size)), weights)
            # Actual wedge of the real one-forms Re sqrt(p), Im sqrt(q).
            sp, sq = np.sqrt(p), np.sqrt(q)
            alpha = np.column_stack([sp.real, -sp.imag])
            beta = np.column_stack([sq.imag, sq.real])
            actual_intersection = np.sum(weights*np.abs(
                alpha[:, 0]*beta[:, 1]-alpha[:, 1]*beta[:, 0]))
            difference = np.sum(weights*np.abs(p-q))
            bound = 2*np.sqrt(2*max(0.0, 1-actual_intersection))
            self.assertLessEqual(difference, bound+3e-13)
            max_ratio = max(max_ratio, difference/bound)
        # Positive coefficients have exact phase pairing one but need not
        # have foliation intersection close to one.
        q = np.array([.5, .5])
        p = np.array([1.0, 0.0])
        self.assertEqual(np.sum(p*q/np.abs(q)), 1.0)
        self.assertAlmostEqual(np.sum(np.sqrt(p*q)), 1/np.sqrt(2))
        REPORT["root_bound_cases"] = 1200
        REPORT["maximum_difference_to_bound_ratio"] = max_ratio
        REPORT["phase_pairing_countermodel_intersection"] = float(1/np.sqrt(2))

    def test_candidate_energy_and_area_measure_calibration(self):
        rng = np.random.default_rng(421502)
        max_energy_error = 0.0
        max_measure_ratio = 0.0
        smallest_nontrivial_bound = float("inf")
        for index in range(900):
            size = int(rng.integers(4, 80))
            weights = rng.random(size)
            weights /= weights.sum()
            distance = float(rng.uniform(.03, 1.6))
            theta = float(rng.uniform(-np.pi, np.pi))
            noise = 10**rng.uniform(-5, -.2)
            phase = -2*theta+noise*rng.normal(size=size)
            q = normalized(rng.exponential(size=size)*np.exp(1j*phase), weights)
            root = np.sqrt(q)
            beta_old = np.column_stack([root.imag, root.real])
            rotation = np.array([[np.cos(theta), -np.sin(theta)],
                                 [np.sin(theta), np.cos(theta)]])
            jacobian = rotation @ np.diag([np.exp(distance),
                                           np.exp(-distance)]) @ rotation.T
            # Direct inverse-transpose transport of the real one-form.
            beta = np.linalg.solve(jacobian.T, beta_old.T).T
            measured_candidate = np.sum(weights*np.sum(beta*beta, axis=1))
            predicted_candidate = (np.cosh(2*distance)+np.sinh(2*distance)
                *np.sum(weights*np.real(q*np.exp(2j*theta))))
            energy_error = abs(measured_candidate-predicted_candidate)
            max_energy_error = max(max_energy_error, energy_error)
            self.assertLess(energy_error, 7e-13)
            q_source = (beta[:, 1]+1j*beta[:, 0])**2/measured_candidate
            if index % 2:
                q_source *= np.exp(noise*rng.normal(size=size)
                                   +1j*noise*rng.normal(size=size))
            q_source = normalized(q_source, weights)
            source_root = np.sqrt(q_source)
            alpha = np.column_stack([source_root.real, -source_root.imag])
            intersection = np.sum(weights*np.abs(
                alpha[:, 0]*beta[:, 1]-alpha[:, 1]*beta[:, 0]))
            effective_minimum = intersection**2
            k = np.exp(2*distance)
            self.assertLessEqual(effective_minimum, measured_candidate+5e-13)
            defect = max(0.0, 1-effective_minimum/k)
            bound = 2*np.sqrt(defect)+2*defect
            measured_difference = np.sum(weights*np.abs(np.abs(q_source)-np.abs(q)))
            self.assertLessEqual(measured_difference, bound+2e-10)
            if bound > 1e-7:
                max_measure_ratio = max(max_measure_ratio, measured_difference/bound)
                smallest_nontrivial_bound = min(smallest_nontrivial_bound, bound)
        REPORT["qc_calibration_cases"] = 900
        REPORT["maximum_candidate_energy_absolute_error"] = max_energy_error
        REPORT["maximum_measure_difference_to_bound_ratio"] = max_measure_ratio
        REPORT["smallest_nontrivial_measure_bound"] = smallest_nontrivial_bound


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(RadialBaseBalanceChecks)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    REPORT["tests_run"] = result.testsRun
    REPORT["failures"] = len(result.failures)
    REPORT["errors"] = len(result.errors)
    Path(__file__).with_name("radial_base_balance_results.json").write_text(
        json.dumps(REPORT, indent=2)+"\n", encoding="utf-8")
    raise SystemExit(not result.wasSuccessful())
