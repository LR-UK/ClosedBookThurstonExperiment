"""Check the slit-annulus model, which is explicitly NOT an entire map."""

import cmath
import json
import math
from pathlib import Path
import unittest


class SlitAnnulusModelTests(unittest.TestCase):
    samples = []

    def test_inverse_branches_phase_and_mass(self):
        for kappa in (0.5, 1.0, 3.0, 16.0, 128.0):
            for m in (1, 2, 7, 64):
                length = 2 * math.pi * m / kappa
                a = 1 / (2 * math.pi * length)
                b = -1 / (4 * math.pi**2 * kappa)
                for fraction in (0.13, 0.47, 0.89):
                    s = -2 * math.pi * kappa * fraction
                    phi = 2 * math.pi * (1 - fraction)
                    target_log = complex(s, phi)
                    total = 0j
                    for j in range(m):
                        u = complex((phi + 2*math.pi*j)/kappa, -s/kappa)
                        self.assertGreater(u.real, 0)
                        self.assertLess(u.real, length)
                        self.assertGreater(u.imag, 0)
                        self.assertLess(u.imag, 2 * math.pi)
                        log_difference = 1j*kappa*u - target_log
                        self.assertAlmostEqual(log_difference.real, 0, places=10)
                        self.assertAlmostEqual(log_difference.imag,
                                               2*math.pi*j, places=10)
                        total += a / (1j*kappa)**2
                    self.assertLess(abs(total-b), abs(b)*1e-12)
                self.assertAlmostEqual(a * 2*math.pi*length, 1)
                self.assertAlmostEqual(abs(b) * 4*math.pi**2*kappa, 1)
                self.assertAlmostEqual((b*(1j*kappa)**2/a).real, m)
                self.assertLess(b, 0)

    def test_comparable_heights_and_failed_monodromy(self):
        for kappa in (1, 2, 10, 100, 1000):
            m = kappa*kappa
            source_height = m/kappa
            target_height = kappa
            self.assertEqual(source_height, target_height)
            self.assertEqual(source_height*target_height, m)
            inverse_scale = 1/(1j*kappa)
            self.assertEqual(abs(inverse_scale), 1/kappa)
            # Work with the logarithm of the monodromy multiplier so
            # that exp(-2*pi*kappa) need not underflow at large kappa.
            log_multiplier = 1j*kappa*(2j*math.pi)
            self.assertAlmostEqual(log_multiplier.real, -2*math.pi*kappa)
            self.assertEqual(log_multiplier.imag, 0)
            self.assertLess(log_multiplier.real, 0)
            self.samples.append({"kappa": kappa, "m": m,
                                 "source_height": source_height,
                                 "target_height": target_height,
                                 "inverse_scale": abs(inverse_scale),
                                 "log_monodromy_multiplier": log_multiplier.real})

    def test_spiral_slit_can_have_asymptotically_positive_phase(self):
        for n in (1, 2, 10, 100, 1000):
            a, b, m = n*n, n, n**4+n*n
            c = complex(a, b)
            length = 2*math.pi*m*b/(a*a+b*b)
            q_coefficient = 1/(2*math.pi*length)
            p_coefficient = m*q_coefficient/(c*c)
            self.assertAlmostEqual(length/(2*math.pi), b, places=10)
            self.assertAlmostEqual(abs(p_coefficient)*4*math.pi**2*b, 1)
            self.assertLess(abs(p_coefficient*c*c/(m*q_coefficient)-1), 1e-12)
            theta, chi = 0.71*2*math.pi, 0.37*2*math.pi
            v = complex(-b*theta, a*theta+chi)
            for j in sorted(set((0, 1, m//2, m-1))):
                u = (v+2j*math.pi*j)/c
                expected_t = b*(chi+2*math.pi*j)/(a*a+b*b)
                self.assertAlmostEqual(u.real, expected_t, places=9)
                self.assertGreater(u.real, 0)
                self.assertLess(u.real, length)
                self.assertAlmostEqual(u.imag-(a/b)*u.real, theta, places=6)
            phase = p_coefficient/abs(p_coefficient)
            if n >= 10:
                self.assertGreater(phase.real, 0.98)
                self.assertLess(abs(phase-1), 2.01/n)
            self.samples.append({"spiral_n": n, "a": a, "b": b, "m": m,
                                 "source_height": length/(2*math.pi),
                                 "target_height": b, "slit_turns": n*n,
                                 "inverse_scale": 1/abs(c),
                                 "phase": [phase.real, phase.imag]})


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(SlitAnnulusModelTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    report = {"tests_run": result.testsRun,
              "failures": len(result.failures), "errors": len(result.errors),
              "samples": SlitAnnulusModelTests.samples,
              "scope": "A slit-domain model, not an entire map or counterexample."}
    Path(__file__).with_name("slit_annulus_model_results.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8")
    raise SystemExit(0 if result.wasSuccessful() else 1)
