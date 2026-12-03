"""Finite cyclic-cover checks for the invariant-density inequalities."""
import json
from pathlib import Path
import unittest

import numpy as np


REPORT = {}


def project_to_cycles(value, cycles):
    result = np.empty_like(value)
    for cycle in cycles:
        result[cycle] = np.mean(value[cycle])
    return result


class InvariantDensityChecks(unittest.TestCase):
    def test_ergodic_target_cyclic_covers(self):
        rng = np.random.default_rng(770322)
        max_covector_ratio = 0.0
        max_measure_ratio = 0.0
        max_projection_error = 0.0
        smallest_epsilon = 1.0
        for case in range(1000):
            target_size = int(rng.integers(2, 11))
            degrees = rng.integers(1, 5, size=int(rng.integers(1, 6)))
            cycles = []
            targets = []
            end = 0
            for degree in degrees:
                size = target_size * int(degree)
                cycles.append(np.arange(end, end + size))
                targets.extend(np.arange(size) % target_size)
                end += size
            targets = np.asarray(targets)
            noise = 10 ** rng.uniform(-5, 0.5)
            density = np.empty(end)
            for cycle in cycles:
                density[cycle] = np.exp(rng.normal() +
                                        noise * rng.normal(size=len(cycle)))
            density *= target_size / np.sum(density)
            phase = noise * rng.normal(size=end)
            b = np.sqrt(density)
            a = b * np.abs(np.cos(phase / 2))
            pa = project_to_cycles(a, cycles)
            pb = project_to_cycles(b, cycles)
            horizontal = float(np.sum(density * np.sin(phase / 2) ** 2) /
                               target_size)
            vertical = float(np.sum(a ** 2) / target_size)
            j = float(np.sum(pa ** 2) / target_size)
            epsilon = max(0.0, 1 - j)
            invariant_density = pb ** 2 / (np.sum(pb ** 2) / target_size)
            target_invariant = np.bincount(targets, weights=invariant_density,
                                           minlength=target_size)
            projection_error = float(np.max(np.abs(target_invariant - 1)))
            self.assertLess(projection_error, 2e-14)
            max_projection_error = max(max_projection_error, projection_error)

            measure_error = float(np.sum(np.abs(invariant_density - density)) /
                                  target_size)
            measure_bound = 2 * (np.sqrt(horizontal) +
                                 np.sqrt(max(0.0, vertical - j)))
            self.assertLessEqual(measure_error, measure_bound + 3e-13)
            covector = np.array([np.sum(density[targets == k] *
                                         np.exp(1j * phase[targets == k]))
                                 for k in range(target_size)])
            covector_error = float(np.sum(np.abs(covector - 1)) / target_size)
            bound = 2 * np.sqrt(5 * epsilon)
            self.assertLessEqual(covector_error, bound + 3e-13)
            self.assertAlmostEqual(horizontal + vertical, 1.0, places=13)
            if measure_bound > 1e-7:
                max_measure_ratio = max(max_measure_ratio,
                                        measure_error / measure_bound)
            if bound > 1e-7:
                max_covector_ratio = max(max_covector_ratio,
                                         covector_error / bound)
            if epsilon > 1e-12:
                smallest_epsilon = min(smallest_epsilon, epsilon)
        REPORT["cyclic_cover_cases"] = 1000
        REPORT["maximum_invariant_push_density_error"] = max_projection_error
        REPORT["maximum_covector_error_to_bound_ratio"] = max_covector_ratio
        REPORT["maximum_measure_error_to_bound_ratio"] = max_measure_ratio
        REPORT["smallest_epsilon_above_1e_minus_12"] = smallest_epsilon

    def test_nonergodic_target_retains_different_component_densities(self):
        cycles = [np.arange(3), np.arange(3, 6)]
        density = np.array([1.6] * 3 + [0.4] * 3)
        a = np.sqrt(density)
        pa = project_to_cycles(a, cycles)
        j = np.mean(pa ** 2)
        self.assertAlmostEqual(j, 1.0, places=14)
        self.assertTrue(np.allclose(a, pa, rtol=0, atol=1e-15))
        # Identity covering of two disjoint cycles: the pushed density is itself.
        distance_to_unit_density = float(np.mean(np.abs(density - 1)))
        self.assertAlmostEqual(distance_to_unit_density, 0.6, places=14)
        REPORT["nonergodic_zero_defect_density_distance"] = distance_to_unit_density
        REPORT["scope"] = ("Finite permutation-cover models of the Hilbert and "
                           "measure estimates. No entire-map realization is asserted.")


if __name__ == "__main__":
    result = unittest.TextTestRunner(verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(InvariantDensityChecks))
    REPORT.update(tests_run=result.testsRun, failures=len(result.failures),
                  errors=len(result.errors))
    Path(__file__).with_name("invariant_density_calibration_results.json").write_text(
        json.dumps(REPORT, indent=2) + "\n", encoding="utf-8")
    raise SystemExit(not result.wasSuccessful())
