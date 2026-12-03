"""Independent series and norm checks for the analytic investigation.

These check explicit entire maps and thin annulus models, not the requested
realization theorem. Standard library only; no network or external data.
"""

import cmath
import json
import math
from pathlib import Path
import unittest


def q(z):
    return 1 / (z * (z * z - 1))


def sine_series(n, w, cutoff):
    a = cmath.asin(w)
    terms = [q(((-1) ** k * a + k * math.pi) / (n * math.pi))
             for k in range(-cutoff, cutoff + 1)]
    numerator = complex(math.fsum(t.real for t in terms),
                        math.fsum(t.imag for t in terms))
    return numerator / ((n * math.pi) ** 2 * (1 - w * w))


def sine_tail_bound(n, w, cutoff):
    # If |k|>K, |z_k|>=|k|/(2n)>=2 and
    # |q(z_k)| <= (32/3) n^3/|k|^3. Integrate x^-3 for the tail.
    if cutoff < max(4 * n, 2 * abs(cmath.asin(w)) / math.pi):
        raise ValueError("cutoff too small for the stated bound")
    return 32 * n / (3 * math.pi ** 2 * abs(1 - w * w) * cutoff ** 2)


class PushforwardModelTests(unittest.TestCase):
    samples = []

    def test_sine_pushforward_against_residue_formula(self):
        cutoff = 4000
        for n in (1, 2, 3, 4, 7, 8):
            coefficient = (1 - (-1) ** n) / (n * math.pi)
            for w in (0.2 + 0.3j, 1.4 + 0.7j, -0.4 + 0.5j):
                actual = sine_series(n, w, cutoff)
                expected = coefficient * q(w)
                error = abs(actual - expected)
                bound = sine_tail_bound(n, w, cutoff)
                self.assertLessEqual(error, bound + 1e-12)
                self.samples.append({
                    "n": n,
                    "w": [w.real, w.imag],
                    "coefficient": coefficient,
                    "absolute_error": error,
                    "absolute_tail_bound": bound,
                    "cutoff": cutoff,
                })

    def test_power_map_preserves_thin_model_mass(self):
        for degree in (1, 2, 3, 8, 31):
            for inner, outer in ((1.0, math.e), (0.1, 10.0), (2.0, 20.0)):
                coefficient = 1 / (2 * math.pi * math.log(outer / inner))
                source_mass = 2 * math.pi * coefficient * math.log(outer / inner)
                # p(w)=(coefficient/degree) dw^2/w^2, with target
                # log-radius interval degree times the source interval.
                target_mass = (2 * math.pi * coefficient / degree
                               * degree * math.log(outer / inner))
                self.assertAlmostEqual(source_mass, 1.0, places=14)
                self.assertAlmostEqual(target_mass, source_mass, places=14)

    def test_integrable_end_primitive_has_no_logarithm(self):
        # With p=zeta^k d zeta^2, integrability at the puncture means k>=-1.
        # The primitive on the log cover is exp((k+2)t/2)/((k+2)/2).
        for order in range(-1, 8):
            exponent = (order + 2) / 2
            self.assertGreater(exponent, 0)
            t = -1.2 + 0.4j
            value = cmath.exp(exponent * t) / exponent
            shifted = cmath.exp(exponent * (t + 4j * math.pi)) / exponent
            self.assertLess(abs(value - shifted), 1e-13)
        # The excluded double-pole case has primitive t and additive monodromy.
        self.assertEqual((-1.2 + 4j * math.pi) - (-1.2), 4j * math.pi)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(PushforwardModelTests)
    outcome = unittest.TextTestRunner(verbosity=2).run(suite)
    report = {
        "tests_run": outcome.testsRun,
        "successful": outcome.wasSuccessful(),
        "sine_series_samples": PushforwardModelTests.samples,
        "maximum_series_error": max((s["absolute_error"] for s in PushforwardModelTests.samples), default=None),
        "limitation": "Explicit model checks; not a verification of the general analytic compactness argument or realization theorem",
    }
    Path(__file__).with_name("pushforward_model_results.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8")
    raise SystemExit(0 if outcome.wasSuccessful() else 1)
