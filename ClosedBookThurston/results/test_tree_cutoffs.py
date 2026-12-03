"""Auxiliary checks for the fixed-point equivariant cutoff lemma.

These check metric inequalities and an exactly solvable boundary problem.
They do not test or establish a Thurston realization criterion.
"""

import json
import math
from pathlib import Path
import random
import unittest

import numpy as np


REPORT = {}


def tree_distance(x, y):
    """Distance in an infinite tripod; point=(branch, radius)."""
    return abs(x[1] - y[1]) if x[0] == y[0] else x[1] + y[1]


def radial(x, fraction):
    return (x[0], fraction * x[1])


def transport(x, permutation):
    return (permutation[x[0]], x[1])


class TreeCutoffChecks(unittest.TestCase):
    def test_equivariant_tripod_estimate(self):
        rng = random.Random(20261203)
        largest_excess = -math.inf
        largest_commutation_error = 0.0
        for _ in range(12000):
            radius = 10 ** rng.uniform(-3, 3)
            x = (rng.randrange(3), radius * rng.random())
            y = (rng.randrange(3), radius * rng.random())
            permutation = rng.sample(range(3), 3)
            s, t = rng.random(), rng.random()
            hy = transport(y, permutation)
            lhs = tree_distance(radial(x, s), transport(radial(y, t), permutation))
            rhs = s * tree_distance(x, hy) + radius * abs(s - t)
            excess = (lhs - rhs) / radius
            largest_excess = max(largest_excess, excess)
            self.assertLessEqual(excess, 2e-15)
            commutation_error = tree_distance(
                transport(radial(y, t), permutation), radial(hy, t)
            )
            largest_commutation_error = max(largest_commutation_error, commutation_error)
            self.assertEqual(commutation_error, 0.0)
        REPORT["tripod_cases"] = 12000
        REPORT["largest_normalized_T3_excess"] = largest_excess
        REPORT["largest_radial_equivariance_error"] = largest_commutation_error

    def test_nontrivial_monodromy_boundary_energy(self):
        # Z with one additional loop at 0 whose tree transport is x -> -x.
        # The prescribed value at 0 is b. The loop energy is (b-(-b))^2.
        # Count that unoriented loop once. Put zero at +/- (R+1).
        rows = []
        for radius in (1, 2, 5, 12, 30):
            b = 1.7
            laplacian = np.diag(np.full(radius, 2.0))
            if radius > 1:
                laplacian += np.diag(np.full(radius - 1, -1.0), 1)
                laplacian += np.diag(np.full(radius - 1, -1.0), -1)
            forcing = np.zeros(radius)
            forcing[0] = b
            half_tail = np.linalg.solve(laplacian, forcing)
            tail = np.concatenate(([b], half_tail, [0.0]))
            energy = 4 * b * b + 2 * np.sum(np.diff(tail) ** 2)
            expected = 4 * b * b + 2 * b * b / (radius + 1)
            self.assertAlmostEqual(energy, expected, places=12)
            self.assertGreater(energy, 4 * b * b)
            rows.append({"R": radius, "finite_energy": float(energy),
                         "exact_energy": expected,
                         "full_infimum": 4 * b * b})
        REPORT["reflection_loop_boundary_problems"] = rows

    def test_fixed_point_hypothesis_is_needed(self):
        # For the translation h(y)=y+1, a zero cutoff fails to commute with h.
        # w(x)=1, w(y)=0 makes the original transported edge length zero.
        original_length = abs(1.0 - (0.0 + 1.0))
        cutoff_length = abs(0.0 - (0.0 + 1.0))
        alleged_T3_rhs = 0.0 * original_length + 1.0 * abs(0.0 - 0.0)
        self.assertEqual(original_length, 0.0)
        self.assertEqual(cutoff_length, 1.0)
        self.assertGreater(cutoff_length, alleged_T3_rhs)
        REPORT["no_fixed_point_countercheck"] = {
            "original_edge_length": original_length,
            "cutoff_edge_length": cutoff_length,
            "inapplicable_T3_rhs": alleged_T3_rhs,
        }


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TreeCutoffChecks)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    REPORT["tests_run"] = result.testsRun
    REPORT["successful"] = result.wasSuccessful()
    REPORT["scope"] = "Fixed-graph auxiliary checks only; no realization theorem verified."
    Path(__file__).with_name("tree_cutoff_results.json").write_text(
        json.dumps(REPORT, indent=2) + "\n", encoding="utf-8"
    )
    raise SystemExit(0 if result.wasSuccessful() else 1)
