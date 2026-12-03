"""Checks for derived energy bounds; no realization-theorem verification."""
import json
from pathlib import Path
import unittest

import numpy as np


REPORT = {}


def half_log_energy(a, t):
    """Stable 0.5 log(cosh(2t)+a sinh(2t)), including a=+/-1."""
    if a == 1:
        return t
    if a == -1:
        return -t
    return 0.5 * np.logaddexp(np.log1p(a) - np.log(2) + 2*t,
                             np.log1p(-a) - np.log(2) - 2*t)


class GlobalGradientChecks(unittest.TestCase):
    def test_uniform_energy_remainder_and_sharp_optimization(self):
        rng = np.random.default_rng(6031203)
        max_remainder_ratio = 0.0
        max_optimization_error = 0.0
        for _ in range(3000):
            a = rng.uniform(-1, 1)
            t = 10**rng.uniform(-4, 1)
            # Each endpoint of (G1) has the same linear term -a*t.
            lower = -half_log_energy(a, t)
            upper = half_log_energy(-a, t)
            self.assertLessEqual(lower, upper + 2e-15)
            ratio = max(abs(lower + a*t), abs(upper + a*t))/t**2
            self.assertLessEqual(ratio, 1 + 2e-8)
            max_remainder_ratio = max(max_remainder_ratio, ratio)

            gap = rng.uniform(1e-4, 1.999)
            midpoint = rng.uniform(-1 + gap/2, 1 - gap/2)
            a1, c1 = midpoint + gap/2, midpoint - gap/2
            t1 = 0.5 * np.arctanh(gap/2)
            ch, sh = np.cosh(2*t1), np.sinh(2*t1)
            product = (ch-a1*sh)*(ch+c1*sh)
            identity = 1 - gap**2/4 - midpoint**2*sh**2
            err = abs(product-identity)
            self.assertAlmostEqual(product, identity, delta=5e-13)
            self.assertLessEqual(product, 1-gap**2/4 + 5e-13)
            self.assertGreater(product, 0)
            max_optimization_error = max(max_optimization_error, err)

        for t in [0, 0.01, 1, 10, 1000]:
            self.assertEqual(-half_log_energy(1, t), -t)
            self.assertEqual(half_log_energy(-1, t), -t)
            self.assertEqual(-half_log_energy(-1, t), t)
            self.assertEqual(half_log_energy(1, t), t)
        REPORT['energy_cases'] = 3000
        REPORT['maximum_remainder_over_t_squared'] = max_remainder_ratio
        REPORT['maximum_sharp_optimization_error'] = max_optimization_error

    def test_half_plane_global_gap_and_covector_norm(self):
        rng = np.random.default_rng(3411)
        max_gradient_error = 0.0
        for _ in range(1200):
            a = np.exp(rng.uniform(0, 3))
            c = np.exp(rng.uniform(-4, 4))
            y = np.exp(rng.uniform(-4, 4))
            ratio = c/(a*y)
            phi = 0.5*np.log1p(ratio)
            covector_norm = ratio/(1+ratio)
            # Hyperbolic metric of curvature -4: vertical unit speed y'=2y.
            eps = 1e-5
            pplus = 0.5*np.log1p(c/(a*y*np.exp(2*eps)))
            pminus = 0.5*np.log1p(c/(a*y*np.exp(-2*eps)))
            numerical_norm = abs((pplus-pminus)/(2*eps))
            error = abs(numerical_norm-covector_norm)
            self.assertLess(error, 9e-11)
            self.assertLessEqual(covector_norm**2, 8*phi + 2e-15)
            self.assertLessEqual(covector_norm**2, -4*np.expm1(-2*phi) + 2e-15)
            max_gradient_error = max(max_gradient_error, error)
        REPORT['half_plane_cases'] = 1200
        REPORT['maximum_central_difference_gradient_error'] = max_gradient_error


if __name__ == '__main__':
    result = unittest.TextTestRunner(verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(GlobalGradientChecks))
    REPORT.update(tests_run=result.testsRun, failures=len(result.failures),
                  errors=len(result.errors),
                  scope='Scalar energy inequalities and affine half-plane models only.')
    Path(__file__).with_name('global_extremal_gradient_results.json').write_text(
        json.dumps(REPORT, indent=2) + '\n', encoding='utf-8')
    raise SystemExit(not result.wasSuccessful())
