"""Finite diagnostic for the phase-only construction, not a Thurston-map test."""
import json
from pathlib import Path
import unittest

import numpy as np


REPORT = {}


def coefficient(z):
    return 1 / (z * (z - 1) * (z - 2))


def local_root(z, center):
    center_value = coefficient(center)
    ratio = coefficient(z) / center_value
    # Each disk lies in a branch on which this ratio avoids the negative axis.
    return np.sqrt(center_value) * np.sqrt(ratio)


def polynomial_basis(z, degree):
    """A polynomial basis adapted to disks centered at the roots of z^2+1."""
    u = (z * z + 1) / 0.5
    return np.column_stack([(z if k % 2 else np.ones_like(z)) * u ** (k // 2)
                            for k in range(degree + 1)])


class PolynomialPhaseApproximation(unittest.TestCase):
    def test_disjoint_disk_fit_and_independent_interior_validation(self):
        centers = np.array([1j, -1j])
        radius = 0.22
        angles = 2 * np.pi * np.arange(160) / 160
        boundary_parts = [c + radius * np.exp(1j * angles) for c in centers]
        boundary = np.concatenate(boundary_parts)
        values = np.concatenate([local_root(z, c)
                                 for z, c in zip(boundary_parts, centers)])
        ratio_maximum = max(float(np.max(np.abs(coefficient(z) /
                                               coefficient(c) - 1)))
                            for z, c in zip(boundary_parts, centers))
        self.assertLess(ratio_maximum, 0.99)

        rng = np.random.default_rng(182701)
        validation_parts = [c + radius * np.sqrt(rng.random(1800)) *
                            np.exp(2j * np.pi * rng.random(1800))
                            for c in centers]
        validation = np.concatenate(validation_parts)
        expected = np.concatenate([local_root(z, c)
                                   for z, c in zip(validation_parts, centers)])
        q = coefficient(validation)
        weights = np.abs(q)
        rows = []
        for degree in [4, 12, 20, 28, 36]:
            vandermonde = polynomial_basis(boundary, degree)
            coefficients, _, _, singular = np.linalg.lstsq(vandermonde, values,
                                                           rcond=None)
            observed = polynomial_basis(validation, degree) @ coefficients
            h = observed ** 2
            cosine = np.real(h * np.conjugate(q)) / (np.abs(h) * np.abs(q))
            phase_defect = float(np.sum(weights * (1 - cosine)) / np.sum(weights))
            root_error = float(np.max(np.abs(observed - expected) /
                                      np.abs(expected)))
            rows.append({"degree": degree,
                         "relative_root_error": root_error,
                         "weighted_phase_defect": max(0.0, phase_defect),
                         "fit_condition_number": float(singular[0] / singular[-1])})
        REPORT["source_coefficient"] = "1/(z*(z-1)*(z-2))"
        REPORT["disk_centers"] = ["i", "-i"]
        REPORT["disk_radius"] = radius
        REPORT["independent_validation_points"] = len(validation)
        REPORT["maximum_branch_ratio_distance_from_one"] = ratio_maximum
        REPORT["fits"] = rows
        REPORT["scope"] = ("Two-disk illustration only. No full-plane numerical "
                           "approximation, postsingular portrait, fixed marking "
                           "count, or pushforward norm equality is asserted.")
        self.assertLess(rows[-1]["relative_root_error"], 2e-7)
        self.assertLess(rows[-1]["weighted_phase_defect"], 1e-12)
        self.assertLess(rows[-1]["relative_root_error"],
                        rows[0]["relative_root_error"] / 10000)
        self.assertLess(rows[-1]["fit_condition_number"], 40)


if __name__ == "__main__":
    result = unittest.TextTestRunner(verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(PolynomialPhaseApproximation))
    REPORT.update(tests_run=result.testsRun, failures=len(result.failures),
                  errors=len(result.errors))
    Path(__file__).with_name("polynomial_phase_approximation_results.json").write_text(
        json.dumps(REPORT, indent=2) + "\n", encoding="utf-8")
    raise SystemExit(not result.wasSuccessful())
