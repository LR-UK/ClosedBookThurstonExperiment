"""Local checks of the critical cosine model, using only local computation.

The L1 efficiency limit is proved in critical_cosine_efficiency.md.
These tests verify the exact push-forward formula and its scaling.
"""

import cmath
import json
import math
from pathlib import Path
import unittest


def source_q(z, epsilon):
    return epsilon**2/((z*z-epsilon**2)*(z*z-4*epsilon**2))


def cosine_push(w, epsilon):
    one = math.sin(epsilon)/(epsilon*(math.cos(epsilon)-w))
    two = math.sin(2*epsilon)/(2*epsilon*(math.cos(2*epsilon)-w))
    return -(one-two)/(3*(1-w*w))


def scaled_cosine_push(t, epsilon):
    # Algebraically (epsilon^4/4)*cosine_push(1-epsilon^2*t/2),
    # written to avoid subtracting nearly equal cosines near w=1.
    one = ((math.sin(epsilon)/epsilon)
           /(t/2-2*(math.sin(epsilon/2)/epsilon)**2))
    two = ((math.sin(2*epsilon)/(2*epsilon))
           /(t/2-2*(math.sin(epsilon)/epsilon)**2))
    return -(one-two)/(12*t*(1-epsilon**2*t/4))


def q_limit(z):
    return 1/((z*z-1)*(z*z-4))


def p_limit(w):
    return 1/(2*w*(w-1)*(w-4))


class CriticalCosineTests(unittest.TestCase):
    report = {}

    def test_inverse_branch_sum_and_tail_bound(self):
        errors = []
        cutoff = 300
        for epsilon in (0.02, 0.1, 0.2):
            for w in (2+0.3j, 0.2+0.7j, -0.5+1.2j):
                alpha = cmath.acos(w)
                self.assertLess(abs(alpha), math.pi*cutoff)
                approximate = sum(
                    source_q(2*math.pi*k+sign*alpha, epsilon)/(1-w*w)
                    for k in range(-cutoff, cutoff+1) for sign in (-1, 1))
                exact = cosine_push(w, epsilon)
                # Beyond the cutoff, |2*pi*k +/- alpha|>=pi*|k|.
                # |q_epsilon(z)|<=(64/45)*epsilon^2/|z|^4 for |z|>=1.
                # Four tails and sum_{k>K}k^-4<=1/(3K^3) give the bound.
                bound = (4*(64/45)*epsilon**2
                         /(3*math.pi**4*cutoff**3*abs(1-w*w)))
                error = abs(approximate-exact)
                self.assertLessEqual(error, bound+2e-14)
                errors.append({"epsilon": epsilon, "w": [w.real, w.imag],
                               "absolute_error": error, "tail_bound": bound})
        self.report["series_checks"] = errors

    def test_degree_two_identity_and_rescaled_limit(self):
        records = []
        for t in (0.3+0.4j, 2+0.7j, -1+2j, 6-0.5j):
            root = cmath.sqrt(t)
            direct = (q_limit(root)+q_limit(-root))/(4*t)
            self.assertLess(abs(direct-p_limit(t)), 1e-13)
            self.assertLess(abs((2*root)**2*p_limit(root*root)
                                -2*q_limit(root)), 1e-12)
            errors = []
            for epsilon in (0.1, 0.03, 0.01, 0.003, 0.001):
                error = abs(scaled_cosine_push(t, epsilon)-p_limit(t))
                errors.append(error)
                self.assertLess(error, 10*epsilon**2)
            self.assertTrue(all(b<a for a,b in zip(errors, errors[1:])))
            records.append({"t": [t.real, t.imag], "errors": errors})
        self.report["scaled_limit_checks"] = records

    def test_symmetric_poles_with_odd_numerator_cancel(self):
        for epsilon in (0.02, 0.1, 0.2):
            odd = lambda z: epsilon*z/((z*z-epsilon**2)
                                       *(z*z-4*epsilon**2))
            for w in (2+0.3j, 0.2+0.7j, -0.5+1.2j):
                alpha = cmath.acos(w)
                # Pair each preimage with its exact negative. These
                # have identical squared derivatives and opposite
                # differential coefficients, independent of cutoff.
                for k in range(-20, 21):
                    z = 2*math.pi*k+alpha
                    self.assertEqual(odd(z)+odd(-z), 0)
                    self.assertEqual((odd(z)+odd(-z))/(1-w*w), 0)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(CriticalCosineTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    output = {"tests_run": result.testsRun, "failures": len(result.failures),
              "errors": len(result.errors), "checks": CriticalCosineTests.report,
              "scope": "Formula and scaling checks; the norm limit is proved analytically."}
    Path(__file__).with_name("critical_cosine_results.json").write_text(
        json.dumps(output, indent=2) + "\n", encoding="utf-8")
    raise SystemExit(0 if result.wasSuccessful() else 1)
