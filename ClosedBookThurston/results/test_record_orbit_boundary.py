"""Independent half-plane checks of the record-orbit signs and offsets.

The metric is one half of the usual curvature -1 hyperbolic distance,
matching d_T = (1/2) log K. These checks do not verify the general proof.
"""

import json
import math
from pathlib import Path
import random
import unittest


def distance(z, w):
    return 0.5 * math.acosh(1.0 + abs(z - w) ** 2 / (2 * z.imag * w.imag))


def height(n, a, c):
    if a == 1:
        return 1 + n * c
    return a ** n * (1 + c / (a - 1)) - c / (a - 1)


def busemann(z):
    return -0.5 * math.log(z.imag)


REPORT = {}


class RecordOrbitChecks(unittest.TestCase):
    def test_record_predecessors_and_supremum(self):
        rng = random.Random(20261203)
        error = 0.0
        invariance_violation = 0.0
        for a, c, n in [(1.0, 0.7, 10**8), (1.1, 0.3, 300), (2.0, 0.8, 90)]:
            radius = 0.5 * math.log(height(n, a, c))
            for _ in range(120):
                z = complex(rng.uniform(-8, 8), math.exp(rng.uniform(-2, 2)))
                finite_predecessors = []
                for k in range(9):
                    predecessor = height(n - k, a, c)
                    offset = 0.5 * math.log(predecessor) - radius
                    self.assertLessEqual(offset, 1e-14)
                    h_k = distance(z, complex(0, predecessor)) - radius
                    limiting = busemann(z) - 0.5 * k * math.log(a)
                    error = max(error, abs(h_k - limiting))
                    finite_predecessors.append(h_k)
                error = max(error, abs(max(finite_predecessors) - busemann(z)))
                invariance_violation = max(
                    invariance_violation, busemann(a * z + c * 1j) - busemann(z)
                )
        self.assertLess(error, 2e-7)
        self.assertEqual(invariance_violation, 0)
        REPORT["record_limit_max_error"] = error
        REPORT["invariance_max_violation"] = invariance_violation

    def test_infimum_operator_offset(self):
        rng = random.Random(231203)
        max_error = 0.0
        max_lower_bound_violation = 0.0
        for a, c in [(1.0, 0.4), (1.1, 0.8), (3.0, 0.2)]:
            for _ in range(300):
                z = complex(rng.uniform(-9, 9), math.exp(rng.uniform(-3, 3)))
                x = complex(rng.uniform(-9, 9), math.exp(rng.uniform(-3, 3)))
                expected = busemann(z) + 0.5 * math.log(a)
                candidate = busemann(x) + distance(z, a * x + c * 1j)
                max_lower_bound_violation = max(max_lower_bound_violation, expected - candidate)
                t = 20
                ray_value = distance(z, complex(0, a * math.exp(2 * t) + c)) - t
                max_error = max(max_error, abs(ray_value - expected))
        self.assertLess(max_lower_bound_violation, 1e-12)
        self.assertLess(max_error, 2e-13)
        REPORT["operator_offset_max_error"] = max_error
        REPORT["operator_lower_bound_max_violation"] = max_lower_bound_violation
        REPORT["parabolic_example"] = "a=1 gives spectral radius exactly 1, not strictly greater than 1"


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(RecordOrbitChecks)
    outcome = unittest.TextTestRunner(verbosity=2).run(suite)
    REPORT["tests_run"] = outcome.testsRun
    REPORT["passed"] = outcome.wasSuccessful()
    Path(__file__).with_name("record_orbit_boundary_results.json").write_text(
        json.dumps(REPORT, indent=2) + "\n", encoding="utf-8"
    )
    raise SystemExit(0 if outcome.wasSuccessful() else 1)
