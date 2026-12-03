"""Local metric and positive-cone diagnostics, not a theorem verification."""
import json
from pathlib import Path
import unittest

import numpy as np
from scipy.integrate import quad


REPORT = {}


def profile_cost(a, b):
    """One-sided detour cost with the auxiliary normalization C(a)=sum(a)."""
    if np.any((a == 0) & (b > 0)):
        return np.inf
    keep = b > 0
    ratio = np.max(b[keep] / a[keep])
    return 0.5 * np.log(np.sum(a) * ratio / np.sum(b))


class BusemannProfileModels(unittest.TestCase):
    def test_half_plane_offset_and_time_shift(self):
        rng = np.random.default_rng(615078)
        max_error = 0.0
        for _ in range(2000):
            a, c = np.exp(rng.uniform(-5, 5, 2))
            beta = 0.5 * np.log(a / (a + c))
            u = rng.uniform(2, 18)
            v = u + rng.uniform(0, 15)
            s, t = u - beta, v - beta
            log_ys = np.logaddexp(np.log(a) + 2 * s, np.log(c))
            log_yt = np.logaddexp(np.log(a) + 2 * t, np.log(c))
            d0s = 0.5 * (log_ys - np.log(a + c))
            dst = 0.5 * (log_yt - log_ys)
            es = 0.5 * np.log1p((c / a) * np.exp(-2 * s))
            et = 0.5 * np.log1p((c / a) * np.exp(-2 * t))
            defect = d0s + dst - v
            self.assertGreaterEqual(defect, et - 8e-14)
            self.assertLessEqual(defect, es + 8e-14)
            max_error = max(max_error, abs(defect - et))
            # With common base i, the source offset is instead (1/2)log(a).
            target_height = np.exp(2 * t)
            source_height = a * target_height + c
            self.assertLessEqual(-0.5 * np.log(source_height),
                                 -t - 0.5 * np.log(a) + 2e-14)
        REPORT["half_plane_cases"] = 2000
        REPORT["maximum_shift_identity_error"] = max_error

    def test_almost_geodesic_need_not_fellow_travel(self):
        # Unit tangent angle theta(t)=(1+t)^(-3/4). Its horizontal
        # length loss is integrable, but its vertical displacement diverges.
        def loss_integrand(v):
            if v == 0:
                return 0.0
            return -8 * np.sin(v ** 3 / 2) ** 2 / v ** 5

        beta = quad(loss_integrand, 0, 1, epsabs=1e-12)[0]

        def point(t):
            lower = (1 + t) ** (-0.25)
            x = t + quad(loss_integrand, lower, 1, epsabs=1e-11)[0]
            y = 4 * quad(lambda v: np.sin(v ** 3) / v ** 5,
                         lower, 1, epsabs=1e-10)[0]
            return np.array([x, y])

        times = np.geomspace(10, 1e7, 16)
        offsets = np.array([np.linalg.norm(point(t)) - t for t in times])
        self.assertTrue(np.all(np.diff(offsets) < 0))
        self.assertTrue(np.all(offsets > beta))
        self.assertLess(offsets[-1] - beta, 0.004)
        self.assertGreater(point(times[-1])[1], 200)
        max_slack_error = 0.0
        for s in times[:-1]:
            for t in times[times >= s]:
                ps, pt = point(s), point(t)
                excess = np.linalg.norm(ps) + np.linalg.norm(pt - ps) - t
                low = np.linalg.norm(pt) - t
                high = np.linalg.norm(ps) - s
                max_slack_error = max(max_slack_error, low - excess, excess - high)
                self.assertGreaterEqual(excess, low - 4e-9)
                self.assertLessEqual(excess, high + 4e-9)
        REPORT["curved_path_offset"] = float(beta)
        REPORT["curved_path_last_offset_error"] = float(offsets[-1] - beta)
        REPORT["curved_path_vertical_displacement_at_1e7"] = float(point(1e7)[1])
        REPORT["maximum_triangle_slack_error"] = float(max_slack_error)

    def test_positive_cone_offsets_and_boundary_faces(self):
        rng = np.random.default_rng(615079)
        max_violation = 0.0
        for _ in range(2500):
            n = int(rng.integers(2, 8))
            matrix = rng.random((n, n))
            matrix[rng.random((n, n)) < 0.5] = 0
            matrix += np.eye(n) * 0.1  # Every row is nonzero.
            a = np.exp(rng.uniform(-7, 7, n))
            b = np.exp(rng.uniform(-7, 7, n))
            ma, mb = matrix @ a, matrix @ b
            beta_a = 0.5 * np.log(np.sum(ma) / np.sum(a))
            beta_b = 0.5 * np.log(np.sum(mb) / np.sum(b))
            lhs = profile_cost(ma, mb)
            rhs = profile_cost(a, b) + beta_a - beta_b
            max_violation = max(max_violation, lhs - rhs)
            self.assertLessEqual(lhs, rhs + 4e-14)

            face = b.copy()
            face[rng.random(n) < 0.5] = 0
            if not np.any(face):
                face[0] = 1
            eps = 1e-7
            interior = face + eps
            # The normalized forward cost to a face tends to zero.
            self.assertLess(profile_cost(interior, face),
                            0.5 * np.log1p(n * eps / np.sum(face)) + 3e-14)

        # A positive right Perron vector need not have a positive left partner.
        matrix = np.array([[2.0, 0.0], [1.0, 0.5]])
        right = np.array([1.0, 2.0 / 3.0])
        left = np.array([1.0, 0.0])
        np.testing.assert_allclose(matrix @ right, 2 * right, atol=1e-15)
        np.testing.assert_allclose(matrix.T @ left, 2 * left, atol=1e-15)
        # Positive eigenvalues alone also do not assert rho>=1.
        self.assertLess(np.max(np.linalg.eigvals(np.diag([0.5, 0.25]))), 1)
        REPORT["positive_cone_cases"] = 2500
        REPORT["maximum_detour_inequality_violation"] = float(max_violation)
        REPORT["reducible_right_perron_vector"] = right.tolist()
        REPORT["reducible_left_perron_vector"] = left.tolist()


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(BusemannProfileModels)
    outcome = unittest.TextTestRunner(verbosity=2).run(suite)
    REPORT["tests_run"] = outcome.testsRun
    REPORT["successful"] = outcome.wasSuccessful()
    Path(__file__).with_name("busemann_profile_model_results.json").write_text(
        json.dumps(REPORT, indent=2), encoding="utf-8")
    raise SystemExit(not outcome.wasSuccessful())
