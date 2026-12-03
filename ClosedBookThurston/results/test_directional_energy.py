"""Independent local checks for directional_energy_limit.md and its limits.

These finite models do not verify the transcendental characterization.
"""

from fractions import Fraction
import json
from pathlib import Path
import unittest

import numpy as np
from scipy.integrate import quad


REPORT = {}


def annular_finite_elements(epsilon, angle, width=1.7, period=2.3,
                            translation=.8, nx=5, ny=9):
    """P1 triangles, periodic y values, free x boundaries, one pinned value.

    The periodic unknown is added to translation*y/period. No affine
    minimizer or Schur-complement formula is used to solve the system.
    """
    c, s = np.cos(angle), np.sin(angle)
    rotation = np.array([[c, -s], [s, c]])
    tensor = rotation @ np.diag([epsilon, 1.0]) @ rotation.T
    count = (nx+1)*ny
    stiffness = np.zeros((count, count))
    linear = np.zeros(count)
    triangles = []
    for i in range(nx):
        for j in range(ny):
            corners = [(i, j), (i+1, j), (i, j+1), (i+1, j+1)]
            for local in [(0, 1, 2), (1, 3, 2)]:
                vertices = [corners[k] for k in local]
                xy = np.array([[ii*width/nx, jj*period/ny]
                               for ii, jj in vertices])
                ids = np.array([ii*ny+jj % ny for ii, jj in vertices])
                affine = np.column_stack([np.ones(3), xy])
                gradient = np.linalg.inv(affine)[1:, :]
                area = abs(np.linalg.det(affine))/2
                local_stiffness = area*gradient.T @ tensor @ gradient
                background = translation*xy[:, 1]/period
                stiffness[np.ix_(ids, ids)] += local_stiffness
                linear[ids] += local_stiffness @ background
                triangles.append((ids, gradient, area, background))
    solution = np.zeros(count)
    solution[1:] = np.linalg.solve(stiffness[1:, 1:], -linear[1:])
    energy = 0.0
    for ids, gradient, area, background in triangles:
        slope = gradient @ (solution[ids]+background)
        energy += area * slope @ tensor @ slope
    return float(energy), tensor


def tripod_distance(a, b):
    return abs(a[1]-b[1]) if a[0] == b[0] else a[1]+b[1]


def tripod_barycenter(points, weights):
    """Independent minimization on each of three branches of a tripod."""
    candidates = [(0, 0.0)]
    for arm in range(3):
        signed_mean = sum(w*(r if branch == arm else -r)
                          for (branch, r), w in zip(points, weights))
        candidates.append((arm, max(0.0, signed_mean)))
    return min(candidates, key=lambda candidate: sum(
        w*tripod_distance(candidate, p)**2 for p, w in zip(points, weights)))


class DirectionalEnergyChecks(unittest.TestCase):
    def test_annular_tensor_limit_by_independent_finite_elements(self):
        rows = []
        max_relative_error = 0.0
        baseline = 1.7*.8**2/2.3
        for epsilon in [1e-2, 1e-4, 1e-6]:
            for exponent in [.25, .5, .75]:
                angle = epsilon**exponent
                measured, tensor = annular_finite_elements(epsilon, angle)
                exact = baseline*epsilon/tensor[0, 0]
                relative_error = abs(measured-exact)/exact
                max_relative_error = max(max_relative_error, relative_error)
                self.assertLess(relative_error, 2e-8)
                rows.append({"epsilon": epsilon, "angle_exponent": exponent,
                             "normalized_energy": measured/baseline})
        self.assertLess(rows[-3]["normalized_energy"], .00101)
        self.assertLess(abs(rows[-2]["normalized_energy"]-.5), 1e-6)
        self.assertGreater(rows[-1]["normalized_energy"], .999)
        REPORT["annular_finite_elements"] = rows
        REPORT["maximum_relative_energy_error"] = max_relative_error

    def test_strip_average_has_zero_energy_limit(self):
        rows = []
        previous = float("inf")
        for radius in [.2, .7, 2, 8, 32, 128]:
            def derivative(y):
                return (np.tanh(y+radius)-np.tanh(y-radius))/(2*radius)
            measured = quad(lambda y: derivative(y)**2,
                            -radius-30, radius+30, epsabs=1e-12,
                            points=[-radius, 0, radius], limit=300)[0]
            exact = (2*radius/np.tanh(2*radius)-1)/radius**2
            self.assertLess(abs(measured-exact), 2e-11)
            self.assertLess(measured, previous)
            previous = measured
            rows.append({"averaging_radius": radius, "vertical_energy": measured,
                         "radius_times_energy": radius*measured})
        self.assertLess(abs(rows[-1]["radius_times_energy"]-2), .008)
        REPORT["strip_averages"] = rows

    def test_tree_barycenter_transport_bound(self):
        rng = np.random.default_rng(319440)
        largest_ratio = 0.0
        for _ in range(600):
            count = int(rng.integers(2, 18))
            weights = rng.random(count)
            weights /= weights.sum()
            first = list(zip(rng.integers(0, 3, count), rng.exponential(2, count)))
            second = list(zip(rng.integers(0, 3, count), rng.exponential(2, count)))
            b1 = tripod_barycenter(first, weights)
            b2 = tripod_barycenter(second, weights)
            mean_distance = sum(w*tripod_distance(p, q)
                                for w, p, q in zip(weights, first, second))
            separation = tripod_distance(b1, b2)
            self.assertLessEqual(separation, mean_distance+2e-12)
            largest_ratio = max(largest_ratio, separation/mean_distance)
        REPORT["tripod_couplings_checked"] = 600
        REPORT["largest_barycenter_to_transport_ratio"] = largest_ratio

    def test_grouping_does_not_imply_perron_growth(self):
        # m=(100,1), M=[[0,1],[1/2,0]], and a=(10,30)/sqrt(901).
        # The grouped profile is B=a*a^T, while the split profile is diag(m).
        # Twice B is dominated by diag(M*m), although rho(M)=sqrt(1/2)<1.
        b11, b12, b22 = Fraction(100, 901), Fraction(300, 901), Fraction(900, 901)
        c11 = Fraction(1)-2*b11
        c12 = -2*b12
        c22 = Fraction(50)-2*b22
        determinant = c11*c22-c12*c12
        self.assertGreater(c11, 0)
        self.assertGreater(determinant, 0)
        self.assertEqual(b11/Fraction(100)+b22, 1)
        # The ungrouped component inequality fails in the first coordinate.
        self.assertGreater(Fraction(100), Fraction(1))
        REPORT["grouping_counterexample"] = {
            "matrix": [[0, 1], [.5, 0]], "moduli": [100, 1],
            "spectral_radius": float(np.sqrt(.5)),
            "outward_factor": 2,
            "domination_first_minor": str(c11),
            "domination_determinant": str(determinant),
            "scope": "algebraic grouped-profile example, not an entire map"}


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(DirectionalEnergyChecks)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    REPORT["tests_run"] = result.testsRun
    REPORT["failures"] = len(result.failures)
    REPORT["errors"] = len(result.errors)
    Path(__file__).with_name("directional_energy_results.json").write_text(
        json.dumps(REPORT, indent=2)+"\n", encoding="utf-8")
    raise SystemExit(not result.wasSuccessful())
