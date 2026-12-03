"""Checks of the graph counterexample, not of the characterization.

The proof and its deliberately limited scope are in
relative_tree_energy_counterexample.md.
"""

from fractions import Fraction
import json
from pathlib import Path
import unittest

import numpy as np


REPORT = {}


def full_energy(t):
    return 4*t*t/(1+t)


def restricted_energy(t, radius):
    c = Fraction(1, radius+1) if isinstance(t, Fraction) else 1/(radius+1)
    return 4*t*(4*t*t+c)/(4*t+4*t*t+c)


def solve_finite_path(t, radius):
    """Direct minimization of the edge quadratic; no Schur formula."""
    size = radius+1
    hessian = np.zeros((size, size))
    rhs = np.zeros(size)
    hessian[0, 0] += 4*t*t+4*t
    rhs[0] += 4*t
    for j in range(size-1):
        hessian[j, j] += 1
        hessian[j+1, j+1] += 1
        hessian[j, j+1] -= 1
        hessian[j+1, j] -= 1
    # The last variable is joined to the fixed zero at radius+1.
    hessian[-1, -1] += 1
    solution = np.linalg.solve(hessian, rhs)
    path = np.append(solution, 0.0)
    energy = (4*t*t*solution[0]**2
              +4*t*(solution[0]-1)**2
              +np.sum(np.diff(path)**2))
    return solution, energy


class RelativeEnergyChecks(unittest.TestCase):
    def test_independent_linear_system(self):
        worst_relative_error = 0.0
        for radius in [0, 1, 4, 12, 37, 120]:
            for t in [1.0, .3, .01, 1e-5, 1e-9]:
                solution, measured = solve_finite_path(t, radius)
                exact = restricted_energy(t, radius)
                relative_error = abs(measured-exact)/exact
                worst_relative_error = max(worst_relative_error, relative_error)
                self.assertLess(relative_error, 2e-11)
                profile = solution[0]*(1-np.arange(radius+1)/(radius+1))
                self.assertLess(np.max(np.abs(solution-profile)), 2e-12)
        REPORT["finite_path_max_relative_error"] = worst_relative_error

    def test_exact_uniform_absolute_bound(self):
        count = 0
        for radius in [0, 1, 3, 10, 100, 10000]:
            c = Fraction(1, radius+1)
            for denominator in [1, 2, 3, 10, 100, 10000, 10**12]:
                t = Fraction(1, denominator)
                difference = restricted_energy(t, radius)-full_energy(t)
                a = 4*t
                b = 4*t*t
                self.assertEqual(difference, a*a*c/((a+b)*(a+b+c)))
                self.assertGreaterEqual(difference, 0)
                self.assertLessEqual(difference, c)
                count += 1
        REPORT["exact_difference_checks"] = count
        self.assertEqual(full_energy(Fraction(1)), 2)

    def test_relative_divergence_at_positive_energies(self):
        rows = []
        for radius in [0, 9, 99, 999]:
            previous_ratio = Fraction(0)
            for exponent in [1, 2, 4, 8]:
                # Ensures t<=c_R/8 without relying on floating rounding.
                t = Fraction(1, 8*(radius+1)*10**exponent)
                energy = full_energy(t)
                ratio = restricted_energy(t, radius)/energy
                self.assertGreater(energy, 0)
                self.assertGreaterEqual(ratio, 1/(2*t))
                self.assertGreater(ratio, previous_ratio)
                previous_ratio = ratio
                rows.append({"radius": radius, "t": float(t),
                             "full_energy": float(energy),
                             "restricted_to_full": float(ratio),
                             "t_times_ratio": float(t*ratio)})
            self.assertLess(abs(float(t*ratio)-1), 1e-7)
        REPORT["relative_divergence"] = rows


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(RelativeEnergyChecks)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    REPORT["tests_run"] = result.testsRun
    REPORT["failures"] = len(result.failures)
    REPORT["errors"] = len(result.errors)
    Path(__file__).with_name("relative_tree_energy_results.json").write_text(
        json.dumps(REPORT, indent=2)+"\n", encoding="utf-8")
    raise SystemExit(not result.wasSuccessful())
