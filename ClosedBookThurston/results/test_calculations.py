"""Independent examples and boundary cases for the auxiliary mathematical checks."""

from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import io
import math
import sys
import unittest

from calculations import (
    annulus_modulus, approximating_map, cycle_matrix, hyperbolic_distance,
    matvec, numerical_winding_of_power, thurston_matrix, translation,
    translation_derivative_norm,
)


class MathematicalChecks(unittest.TestCase):
    def test_covering_modulus_inverse_degree_from_radii(self):
        for r, R in ((0.1, 2.0), (1.0, 10.0), (0.002, 0.7)):
            for d in (1, 2, 7, 30):
                with self.subTest(r=r, R=R, degree=d):
                    self.assertAlmostEqual(annulus_modulus(r ** (1/d), R ** (1/d)),
                                           annulus_modulus(r, R) / d, places=13)

    def test_modulus_is_scale_invariant(self):
        for scale in (1e-8, 0.2, 1e8):
            self.assertAlmostEqual(annulus_modulus(scale, 4 * scale),
                                   math.log(4) / (2 * math.pi), places=14)

    def test_annulus_excludes_degenerate_and_punctured_cases(self):
        for radii in ((0, 1), (1, 1), (2, 1), (1, math.inf)):
            with self.assertRaises(ValueError):
                annulus_modulus(*radii)

    def test_power_covering_orientation_and_degree(self):
        for degree in (1, 2, 7, 30):
            self.assertAlmostEqual(numerical_winding_of_power(degree), degree, places=10)

    def test_matrix_indices_match_hubbard_diagram(self):
        M = thurston_matrix(4, [(0, 1, 2), (0, 2, 3), (0, 3, 5)])
        # Three different target annuli lift into the same source homotopy class.
        self.assertEqual(matvec(M, [Q(7), Q(2), Q(3), Q(5)]), [Q(3), Q(0), Q(0), Q(0)])
        self.assertEqual([M[i][0] for i in range(4)], [Q(0)] * 4)

    def test_series_modulus_with_gaps(self):
        # Concentric annuli in series give equality when there are no gaps;
        # deleting the middle layer gives a strict lower bound.
        m1 = annulus_modulus(1, 2)
        gap = annulus_modulus(2, 3)
        m2 = annulus_modulus(3, 7)
        total = annulus_modulus(1, 7)
        self.assertAlmostEqual(total, m1 + gap + m2, places=14)
        self.assertGreater(total, m1 + m2)

    def test_degree_one_cycle_includes_equality_threshold(self):
        M = cycle_matrix([1, 1, 1])
        v = [Q(1)] * 3
        self.assertEqual(matvec(M, v), v)  # rho = 1, so equality is obstructing.

    def test_cycle_with_degree_two_has_spectral_radius_below_one(self):
        M = cycle_matrix([1, 2])
        # M squared = (1/2) I, so rho(M) = sqrt(1/2) < 1.
        for e in ([Q(1), Q(0)], [Q(0), Q(1)]):
            self.assertEqual(matvec(M, matvec(M, e)), [x / 2 for x in e])

    def test_reducible_perron_vector_may_have_zero_coordinate(self):
        M = thurston_matrix(2, [(0, 0, 1), (1, 1, 2)])
        v = [Q(1), Q(0)]
        self.assertEqual(matvec(M, v), v)
        self.assertEqual(matvec(M, [9 * x for x in v]), [9 * x for x in v])

    def test_nonfinite_covering_components_cannot_be_entered_as_degrees(self):
        for degree in (0, -1, math.inf):
            with self.assertRaises(ValueError):
                thurston_matrix(1, [(0, 0, degree)])

    def test_translation_strictly_decreases_sampled_distances(self):
        points = [complex(x, y) for x in (-3, 0, 5) for y in (0.01, 0.5, 1, 10, 100)]
        for z, w in combinations(points, 2):
            self.assertLess(hyperbolic_distance(translation(z), translation(w)),
                            hyperbolic_distance(z, w))

    def test_translation_has_no_fixed_point(self):
        for z in (1j, 1 + 4j, -3 + 7j):
            self.assertEqual(translation(z) - z, 1j)

    def test_translation_has_no_uniform_factor_below_one(self):
        # Exact rational witnesses: for every listed k<1 choose y>k/(1-k).
        for k in (Q(1, 2), Q(9, 10), Q(99, 100), Q(999999, 1000000)):
            y = k / (1 - k) + 1
            self.assertTrue(k < y / (y + 1) < 1)
        for y in (0.1, 1, 10):
            z, w = complex(0, y), complex(1e-6, y)
            ratio = hyperbolic_distance(translation(z), translation(w)) / hyperbolic_distance(z, w)
            self.assertAlmostEqual(ratio, translation_derivative_norm(z), places=10)

    def test_translation_orbit_escapes_with_logarithmic_distance(self):
        for n in (0, 1, 10, 100, 10000):
            self.assertAlmostEqual(hyperbolic_distance(1j, (n + 1) * 1j), math.log(n + 1), places=12)

    def test_approximating_fixed_points_escape(self):
        for n in (2, 10, 100, 10000):
            a = Q(n - 1, n)
            self.assertEqual(a * n + 1, n)
            self.assertAlmostEqual(abs(approximating_map(n * 1j, n) - n * 1j), 0, places=10)
            self.assertAlmostEqual(hyperbolic_distance(1j, n * 1j), math.log(n), places=12)
        # On |z|<=R, the error from z+i is exactly |z|/n, hence <=R/n.
        for n in (2, 10, 100):
            for z in (1j, 2 + 3j, -4 + 2j):
                self.assertAlmostEqual(abs(approximating_map(z, n) - translation(z)), abs(z) / n, places=13)


if __name__ == "__main__":
    buffer = io.StringIO()
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(MathematicalChecks)
    result = unittest.TextTestRunner(stream=buffer, verbosity=2).run(suite)
    output = buffer.getvalue()
    Path(__file__).with_name("test_report.txt").write_text(output, encoding="utf-8")
    print(output, end="")
    sys.exit(0 if result.wasSuccessful() else 1)
