"""Auxiliary half-plane and product-model checks; not entire-map realizations."""
import json
from pathlib import Path
import unittest

import numpy as np


REPORT = {}


def teich_distance(z, w):
    return 0.5 * np.arccosh(1 + abs(z - w) ** 2 / (2 * z.imag * w.imag))


class RadialProfileChecks(unittest.TestCase):
    def test_half_plane_scale_drift_and_companion_product(self):
        rng = np.random.default_rng(139921)
        largest_profile_error = 0.0
        largest_reciprocal_error = 0.0
        largest_distance_error = 0.0
        for case in range(600):
            scale = 1.0 if case % 6 == 0 else np.exp(rng.uniform(0.03, 1.7))
            shift = rng.uniform(-2, 2) + 1j * rng.uniform(0.01, 2)
            iterate = int(rng.integers(1, 8))
            power = scale ** iterate
            shift_sum = iterate if scale == 1 else np.expm1(iterate * np.log(scale)) / (scale - 1)
            delta = 0.5 * np.log(scale)
            t = 18.0
            height = np.exp(2 * t)
            z = 1j * height
            w = power * z + shift_sum * shift
            horizontal = abs(w) ** 2 / w.imag
            vertical = 1 / w.imag
            profile_error = abs(horizontal / height / power - 1)
            reciprocal_error = abs(vertical * height * power - 1)
            distance_error = abs(teich_distance(1j, w) - t - iterate * delta)
            self.assertLess(profile_error, 2e-13)
            self.assertLess(reciprocal_error, 2e-13)
            self.assertLess(distance_error, 2e-13)
            self.assertAlmostEqual(horizontal * vertical,
                                   1 + (w.real / w.imag) ** 2, places=13)
            largest_profile_error = max(largest_profile_error, profile_error)
            largest_reciprocal_error = max(largest_reciprocal_error, reciprocal_error)
            largest_distance_error = max(largest_distance_error, distance_error)

            # Check the global inequality away from the distinguished ray as well.
            test_z = rng.normal() + 1j * np.exp(rng.uniform(-3, 3))
            test_w = scale * test_z + shift
            h_difference = -0.5 * np.log(test_w.imag / test_z.imag)
            self.assertLessEqual(h_difference, -delta + 2e-15)
            self.assertGreaterEqual(teich_distance(test_z, test_w), delta - 2e-14)
        REPORT["half_plane_cases"] = 600
        REPORT["maximum_relative_forward_profile_error"] = largest_profile_error
        REPORT["maximum_relative_reciprocal_profile_error"] = largest_reciprocal_error
        REPORT["maximum_distance_offset_error"] = largest_distance_error

    def test_almost_product_equality_ignores_a_vanishing_mass_component(self):
        rows = []
        for distance in [1.0, 2.0, 4.0, 6.0, 8.0, 10.0]:
            weight = np.exp(-4 * distance)
            a = 1 - weight + weight * np.exp(2 * distance)
            b = 1 - weight + weight * np.exp(-2 * distance)
            # Exact cancellation-free formula for the product defect.
            defect = 4 * weight * (1 - weight) * np.sinh(distance) ** 2
            self.assertAlmostEqual(a * b - 1, defect, delta=6e-16)
            self.assertLessEqual(defect, np.exp(-2 * distance))
            rows.append({"component_distance": distance, "component_area": weight,
                         "horizontal_energy": a, "vertical_energy": b,
                         "product_defect": defect})
        self.assertLess(rows[-1]["product_defect"], 3e-9)
        self.assertEqual(rows[-1]["component_distance"], 10.0)
        REPORT["product_models"] = rows
        REPORT["scope"] = ("The affine half-plane maps check metric factors and signs. "
                           "The second calculation is a disconnected product model, "
                           "not a connected-surface or entire-map counterexample.")


if __name__ == "__main__":
    result = unittest.TextTestRunner(verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(RadialProfileChecks))
    REPORT.update(tests_run=result.testsRun, failures=len(result.failures),
                  errors=len(result.errors))
    Path(__file__).with_name("uniquely_ergodic_profile_results.json").write_text(
        json.dumps(REPORT, indent=2) + "\n", encoding="utf-8")
    raise SystemExit(not result.wasSuccessful())
