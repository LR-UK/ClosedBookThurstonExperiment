"""Convex-model diagnostic for the component-area selection argument."""
import json
from pathlib import Path
import unittest

import numpy as np
from scipy.optimize import minimize
from scipy.special import logsumexp


REPORT = {}


def smooth_max(value, v, old_area, power):
    logs = np.log(old_area) + power * np.log(value / v)
    log_total = logsumexp(logs)
    norm = np.exp(log_total / power)
    areas = np.exp(logs - log_total)
    gradient = norm * areas / value
    return norm, gradient, areas


class AreaSelectionModel(unittest.TestCase):
    def test_prescribed_areas_including_zero_limits(self):
        rng = np.random.default_rng(615080)
        max_final_area_error = 0.0
        max_final_coefficient_error = 0.0
        max_stationarity_error = 0.0
        outcomes = []
        for case in range(16):
            size = int(rng.integers(2, 7))
            v = rng.uniform(0.7, 1.4, size)
            old_area = rng.uniform(0.1, 1, size)
            old_area /= np.sum(old_area)
            desired = rng.uniform(0.01, 1, size)
            if case % 2 == 0:
                desired[rng.integers(size)] = 0.0
            desired /= np.sum(desired)
            u = desired / v
            point = v.copy()
            first_error = None
            for power in [16, 64, 256, 1024, 4096]:
                def objective(w):
                    norm, gradient, _ = smooth_max(w, v, old_area, power)
                    shift = w - v
                    return (norm - u @ w + 0.5 * (shift @ shift),
                            gradient - u + shift)

                result = minimize(objective, point, jac=True, method="L-BFGS-B",
                                  bounds=list(zip(v / 2, v * 1.5)),
                                  options={"ftol": 1e-15, "gtol": 2e-10,
                                           "maxiter": 3000, "maxls": 100})
                point = result.x
                norm, gradient, areas = smooth_max(point, v, old_area, power)
                factors = v / point
                restored = factors * areas
                restored /= np.sum(restored)
                error = float(np.sum(abs(restored - desired)))
                if first_error is None:
                    first_error = error
                stationarity = float(np.max(abs(gradient - u + point - v)))
                if power == 4096:
                    self.assertGreater(np.min(point - v / 2), 0.1)
                    self.assertGreater(np.min(v * 1.5 - point), 0.1)
                    self.assertLess(stationarity, 5e-7)
                    self.assertLess(error, 0.02)
                    self.assertLess(error, first_error)
                    self.assertLess(np.max(abs(point - v)), 0.025)
                    max_final_area_error = max(max_final_area_error, error)
                    max_final_coefficient_error = max(
                        max_final_coefficient_error, float(np.max(abs(point - v))))
                    max_stationarity_error = max(max_stationarity_error, stationarity)
                    outcomes.append({"size": size, "zero_target": bool(np.any(desired == 0)),
                                     "initial_area_error": first_error,
                                     "final_area_error": error})
        REPORT["cases"] = outcomes
        REPORT["maximum_final_area_L1_error"] = max_final_area_error
        REPORT["maximum_final_coefficient_error"] = max_final_coefficient_error
        REPORT["maximum_final_stationarity_error"] = max_stationarity_error
        REPORT["scope"] = "Weighted Lp smooth-max models; not computations on Teichmuller space."


if __name__ == "__main__":
    outcome = unittest.TextTestRunner(verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(AreaSelectionModel))
    REPORT["tests_run"] = outcome.testsRun
    REPORT["successful"] = outcome.wasSuccessful()
    Path(__file__).with_name("busemann_area_selection_results.json").write_text(
        json.dumps(REPORT, indent=2), encoding="utf-8")
    raise SystemExit(not outcome.wasSuccessful())
