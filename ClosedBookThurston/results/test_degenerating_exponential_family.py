"""Independent numerical consistency checks for the explicit family."""

import cmath
import math
import unittest

from degenerating_exponential_family import local_pullback, parameters, run


class DegeneratingExponentialTests(unittest.TestCase):
    def test_postsingular_portrait_and_root_residual(self):
        for row in run()["samples"]:
            with self.subTest(k=row["k"]):
                self.assertLess(row["relative_root_residual"], 2e-12)
                self.assertLess(row["portrait_g_of_a_error"], 3e-12)
                self.assertLess(row["portrait_g_of_1_error_using_exact_integer_period"], 3e-12)
                self.assertLess(row["fixed_point_coordinate_error"], 1e-14)

    def test_derivative_from_local_perturbations(self):
        for k in (10, 100, 1000, 10000):
            w, lam, a, _ = parameters(k)
            c = 2j * math.pi * k
            expected = -c / (w * lam)
            for direction in (1, 1j, (1 + 1j) / math.sqrt(2)):
                h = 1e-5 * abs(a) * direction
                actual = (local_pullback(a + h, a, w, k) - local_pullback(a - h, a, w, k)) / (2 * h)
                with self.subTest(k=k, direction=direction):
                    self.assertLess(abs(actual - expected) / abs(expected), 2e-8)

    def test_direct_entire_function_evaluation_at_moderate_k(self):
        for k in (10, 100, 1000):
            w, lam, a, _ = parameters(k)
            self.assertLess(abs(a * cmath.exp(lam) - 1), 2e-11)
            self.assertLess(abs(a * cmath.exp(lam * a) - 1), 2e-12)
            self.assertGreater(abs(a), 0)
            self.assertLess(2 * abs(a), 0.5)

    def test_deep_annuli_and_strong_contraction(self):
        rows = run()["samples"]
        self.assertTrue(all(row["annulus_modulus"] > 0 for row in rows))
        self.assertTrue(all(a["annulus_modulus"] < b["annulus_modulus"] for a, b in zip(rows, rows[1:])))
        self.assertTrue(all(a["derivative_norm_at_fixed_point"] > b["derivative_norm_at_fixed_point"] for a, b in zip(rows, rows[1:])))
        self.assertGreater(rows[-1]["annulus_modulus"], 60)
        self.assertLess(rows[-1]["derivative_norm_at_fixed_point"], 0.003)

    def test_new_source_neck_for_a_fixed_map(self):
        k = 10
        c = 2j * math.pi * k
        values = []
        for radius in (1e3, 1e4, 1e6, 1e9, 1e12):
            # Avoid exp(-radius) underflow and subtraction of near-equal points.
            epsilon = abs(c) / abs(radius + c)
            source_modulus = math.log(1 / (4 * epsilon)) / (2 * math.pi)
            target_modulus = (radius - math.log(4)) / (2 * math.pi)
            self.assertLess(2 * epsilon, 0.5)
            self.assertGreater(source_modulus, 0)
            values.append((source_modulus, source_modulus / target_modulus))
        self.assertTrue(all(a[0] < b[0] for a, b in zip(values, values[1:])))
        self.assertTrue(all(a[1] > b[1] for a, b in zip(values, values[1:])))
        self.assertLess(values[-1][1], 3e-11)

    def test_fixed_target_configuration_and_unbounded_twists(self):
        k = 10
        c = 2j*math.pi*k
        real_part = math.log(2)
        heights = []
        for n in (100, 1000, 10000, 1000000, 100000000):
            logarithm = real_part-2j*math.pi*n
            u = logarithm/(logarithm+c)
            separation = abs(c)/abs(logarithm+c)
            self.assertLess(abs(abs(1-u)-separation), 3e-16)
            self.assertLess(2*separation, 0.5)
            height = math.log(1/(4*separation))/(2*math.pi)
            self.assertGreater(height, 0)
            heights.append(height)
            # exp(2*pi*i*n)=1 exactly, so the target position is 1/2
            # at every integer n. Avoid large-argument roundoff.
            self.assertAlmostEqual(math.exp(-real_part), 0.5)
            asymptotic = math.log(n/(4*k))/(2*math.pi)
            self.assertLess(abs(height-asymptotic), 2*k/n)
        self.assertTrue(all(b>a for a,b in zip(heights, heights[1:])))


if __name__ == "__main__":
    unittest.main(verbosity=2)
