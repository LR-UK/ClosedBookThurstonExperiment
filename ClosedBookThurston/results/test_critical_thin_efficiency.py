"""Auxiliary calculations for critical_thin_efficiency.md; no network."""

import cmath
import json
import math
from pathlib import Path
import unittest

import numpy as np
from scipy.special import ellipk, ellipkm1


REPORT = {}


def exact_annular_norm(log_ratio):
    parameter = math.exp(-2*log_ratio)
    return float(4*ellipk(parameter)*ellipkm1(parameter))


def q_coefficient(z, r, radius):
    return -(radius**2) / ((z*z-r*r)*(z*z-radius*radius))


def power_push_formula(w, degree, r, radius):
    factor = radius**2 / (radius**2-r*r)
    if degree % 2 == 0:
        return factor*(r**degree-radius**degree) / (
            degree*w*(w-r**degree)*(w-radius**degree)
        )
    return factor*(r**(2*degree)-radius**(2*degree)) / (
        degree*(w*w-r**(2*degree))*(w*w-radius**(2*degree))
    )


def annular_integrals(log_ratio, angular_count=1024, radial_step=1/64):
    """Midpoint quadrature in log radius; both singular boundaries split.

    The truncated tails extend 10 log units beyond both circles. This
    is numerical evidence only; the uniform comparison is proved in text.
    """
    angles = 2*math.pi*(np.arange(angular_count)+0.5)/angular_count
    phase = 2j*angles[None, :]
    norm = 0.0
    defect = 0.0
    for left, right, region in [
        (-log_ratio-10, -log_ratio, "inner"),
        (-log_ratio, 0, "middle"),
        (0, 10, "outer"),
    ]:
        count = math.ceil((right-left)/radial_step)
        dt = (right-left)/count
        for start in range(0, count, 128):
            indices = np.arange(start, min(start+128, count))
            t = (left+(indices+0.5)*dt)[:, None]
            if region == "inner":
                small = np.exp(2*(t+log_ratio)+phase)
                value = -small / ((1-small)*(1-np.exp(2*t+phase)))
            elif region == "outer":
                small = np.exp(-2*t-phase)
                value = -small / (
                    (1-small)*(1-np.exp(-2*log_ratio-2*t-phase))
                )
            else:
                value = 1 / (
                    (1-np.exp(-2*log_ratio-2*t-phase))
                    *(1-np.exp(2*t+phase))
                )
            weight = dt*2*math.pi/angular_count
            norm += float(np.sum(np.abs(value)))*weight
            model = 1 if region == "middle" else 0
            defect += float(np.sum(np.abs(value-model)))*weight
    return norm, defect


def local_cosine(u):
    # pi*(1-cos(u)), evaluated without subtractive cancellation.
    return 2*math.pi*cmath.sin(u/2)**2


def local_nu(u):
    if abs(u) < 1e-3:
        square = u*u
        return 1-square/12+square**2/360-square**3/20160
    return (cmath.sin(u/2)/(u/2))**2


def local_conjugacy(u):
    current = complex(u)
    logarithm = 0j
    for k in range(16):
        logarithm += (2**(-k-1))*cmath.log(local_nu(current))
        current = local_cosine(current)
        if abs(current) < 1e-100:
            break
    return (math.pi/2)*u*cmath.exp(logarithm)


class CriticalThinChecks(unittest.TestCase):
    def test_power_formula_even_and_odd(self):
        worst = 0.0
        for degree in range(1, 10):
            for w in [0.03+0.2j, 0.7+0.1j, 1.5-0.3j]:
                roots = [cmath.exp((cmath.log(w)+2j*math.pi*k)/degree)
                         for k in range(degree)]
                direct = sum(q_coefficient(z, 0.35, 1.2) /
                             (degree*z**(degree-1))**2 for z in roots)
                formula = power_push_formula(w, degree, 0.35, 1.2)
                error = abs(direct-formula)/max(abs(formula), 1e-14)
                worst = max(worst, error)
                self.assertLess(error, 2e-11)
        REPORT["power_formula_max_relative_error"] = worst

    def test_annular_norm_and_long_degree_chain(self):
        cache = {}
        rows = []
        for log_ratio in [2, 5, 10, 20, 40]:
            if log_ratio not in cache:
                cache[log_ratio] = annular_integrals(log_ratio)
            norm, defect = cache[log_ratio]
            exact_norm = exact_annular_norm(log_ratio)
            self.assertLess(defect, 30)
            self.assertLess(abs(norm-2*math.pi*log_ratio), defect+0.03)
            self.assertLess(abs(norm-exact_norm), 0.06)
            efficiencies = {}
            factor = 1/(1-math.exp(-2*log_ratio))
            for degree in [2, 4, 8]:
                target_log_ratio = degree*log_ratio/2
                target_norm = (2*factor/degree)*(-math.expm1(-degree*log_ratio)) \
                    *exact_annular_norm(target_log_ratio)
                efficiencies[str(degree)] = target_norm/exact_norm
                self.assertLessEqual(target_norm/exact_norm, 1+2e-12)
                self.assertGreaterEqual(target_norm,
                                        2*math.pi*log_ratio-defect-0.03)
            self.assertAlmostEqual(efficiencies["2"], 1, places=12)
            rows.append({"log_R_over_r": log_ratio,
                         "quadrature_source_norm": norm,
                         "elliptic_integral_source_norm": exact_norm,
                         "model_L1_error": defect,
                         "power_push_efficiencies": efficiencies})
        REPORT["annular_quadrature"] = rows
        self.assertGreater(rows[-1]["power_push_efficiencies"]["8"],
                           rows[0]["power_push_efficiencies"]["8"])
        late_scaled_gaps = [row["log_R_over_r"] *
                            (1-row["power_push_efficiencies"]["8"])
                            for row in rows[-2:]]
        self.assertLess(abs(late_scaled_gaps[1]/late_scaled_gaps[0]-1), 0.1)
        REPORT["quadrature_scope"] = (
            "Midpoint estimates with angular count 1024 and log-radius step "
            "at most 1/64, truncated tails of 10; not interval certification."
        )
        REPORT["efficiency_evaluation"] = (
            "The reported efficiencies use the independently derived elliptic "
            "integral norm 4*K(exp(-2L))*K(1-exp(-2L)), not midpoint norms."
        )

    def test_entire_map_and_local_product(self):
        c = -math.pi
        self.assertAlmostEqual(math.pi*math.cos(c), c, places=13)
        self.assertAlmostEqual(math.pi*math.cos(math.pi), c, places=13)
        self.assertLess(abs(-math.pi*math.sin(c)), 1e-14)
        worst = 0.0
        for u in [1e-4, 0.01, 0.03+0.02j, -0.07+0.03j, 0.1]:
            lhs = local_conjugacy(local_cosine(u))
            rhs = local_conjugacy(u)**2
            error = abs(lhs-rhs)/abs(rhs)
            worst = max(worst, error)
            self.assertLess(error, 1e-12)
            self.assertLess(abs(local_conjugacy(-u)+local_conjugacy(u)), 1e-14)
        u = 0.01
        relative_fourth = (local_nu(u)-1)/(u*u)
        self.assertLess(abs(relative_fourth+1/12), 1e-6)
        REPORT["conjugacy_max_relative_error"] = worst
        REPORT["relative_quartic_coefficient_estimate"] = relative_fourth.real
        REPORT["marked_set_limitation"] = (
            "The four test poles are not postsingular and have infinite "
            "forward orbits. This is not a counterexample to task.md."
        )


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(CriticalThinChecks)
    outcome = unittest.TextTestRunner(verbosity=2).run(suite)
    REPORT["tests_run"] = outcome.testsRun
    REPORT["success"] = outcome.wasSuccessful()
    Path(__file__).with_name("critical_thin_efficiency_results.json").write_text(
        json.dumps(REPORT, indent=2), encoding="utf-8"
    )
    raise SystemExit(0 if outcome.wasSuccessful() else 1)
