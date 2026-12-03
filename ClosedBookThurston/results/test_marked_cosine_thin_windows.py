"""Checks for the realized, postsingularly marked cosine thin-window example.

The proofs are in marked_cosine_thin_windows.md. Numerical checks do not
establish the general characterization theorem.
"""

import cmath
import json
import math
from pathlib import Path
import unittest

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import ellipk, ellipkm1


REPORT = {}


def pullback(x, m):
    return math.asin(math.sqrt(2 * x / (1 + x))) / (math.pi * m)


def pullback_derivative(x, m):
    return 1 / (math.pi * m * (1 + x) * math.sqrt(2 * x * (1 - x)))


def elliptic_pair(x):
    parameter = 2 * x / (1 + x)
    return float(ellipk(parameter)), float(ellipkm1(parameter))


def torus_height(x):
    k, complementary = elliptic_pair(x)
    return complementary / k


def q_norm(x):
    k, complementary = elliptic_pair(x)
    return 8 * k * complementary / (1 + x)


def push_scalar(x, m):
    y = pullback(x, m)
    return x * (x*x - 1) * pullback_derivative(x, m) / (y * (y*y - 1))


def derivative_norm(x, m):
    y = pullback(x, m)
    return push_scalar(x, m) * q_norm(x) / q_norm(y)


def logpolar_norm(x, radial_count=3200, angular_count=1536, padding=13):
    lower, upper = math.log(x) - padding, padding
    ds = (upper - lower) / radial_count
    dtheta = 2 * math.pi / angular_count
    theta = (np.arange(angular_count) + 0.5) * dtheta
    phase = np.exp(1j * theta)
    total = 0.0
    for start in range(0, radial_count, 80):
        stop = min(radial_count, start + 80)
        radii = np.exp(lower + (np.arange(start, stop) + 0.5) * ds)
        z = radii[:, None] * phase[None, :]
        density = radii[:, None] ** 2 / np.abs((z*z - x*x) * (z - 1))
        total += float(np.sum(density))
    return total * ds * dtheta


class MarkedCosineChecks(unittest.TestCase):
    def test_realized_postsingular_portrait(self):
        rows = []
        for m in (1, 2, 5, 20):
            t = 2 * math.pi * m
            p = brentq(lambda z: z * (2 / math.sin(z/2)**2 - 1) - t,
                       1e-8, math.pi/2, xtol=1e-14)
            # This equivalent formula avoids subtracting two large cos terms.
            def entire(z):
                return -p + (t + p) * math.sin(z/2)**2
            self.assertAlmostEqual(entire(-p), p, places=11)
            self.assertAlmostEqual(entire(p), p, places=11)
            self.assertAlmostEqual(entire(t), -p, places=11)
            self.assertAlmostEqual(entire(math.pi), t, places=11)
            multiplier = 2 * p / math.tan(p/2)
            self.assertGreater(multiplier, 1)
            fixed_x = p/t
            self.assertAlmostEqual(pullback(fixed_x, m), fixed_x, places=13)
            rows.append({"m": m, "p": p, "x_fixed": fixed_x,
                         "regular_fixed_multiplier": multiplier,
                         "pullback_derivative_at_fixed_point": derivative_norm(fixed_x, m)})
        REPORT["realized_portraits"] = rows

    def test_marked_inverse_branches(self):
        largest_relative_error = 0.0
        for m in (1, 3, 11):
            for x in (0.2, 0.01, 1e-8, 1e-80, 1e-240):
                y = pullback(x, m)
                image = -x + (1 + x) * math.sin(math.pi*m*y)**2
                relative_error = abs(image - x) / x
                largest_relative_error = max(largest_relative_error, relative_error)
                self.assertLess(relative_error, 2e-14)
                self.assertLess(y, 1/(2*m))
        REPORT["largest_inverse_branch_relative_error"] = largest_relative_error

    def test_full_inverse_branch_pushforward(self):
        rows = []
        truncation = 1800
        for m in (1, 3):
            for x in (0.03, 0.15):
                y = pullback(x, m)
                t = 2 * math.pi * m
                amplitude = (1 + x)/2
                offset = (1 - x)/2
                for w in (0.3+0.4j, -0.6+0.7j):
                    theta = cmath.acos((offset-w)/amplitude)
                    denominator = (amplitude*t*cmath.sin(theta))**2
                    terms = []
                    for k in range(-truncation, truncation+1):
                        for sign in (-1, 1):
                            z = (sign*theta + 2*math.pi*k)/t
                            terms.append(1 / ((z*z-y*y)*(z-1)) / denominator)
                    calculated = complex(math.fsum(z.real for z in terms),
                                         math.fsum(z.imag for z in terms))
                    exact = push_scalar(x, m) / ((w*w-x*x)*(w-1))
                    error = abs(calculated-exact)
                    # Outside the truncation, |z|>=|k|/(2m)>=2 and
                    # |q_y(z)|<=4/|z|^3. Four tails, and
                    # sum_{k>K} k^-3 <=1/(2K^2), give this bound.
                    tail_bound = 64*m**3/(abs(denominator)*truncation**2)
                    self.assertLess(error, tail_bound + 1e-13)
                    rows.append({"m": m, "x": x, "w": [w.real,w.imag],
                                 "absolute_error": error,
                                 "analytic_absolute_tail_bound": tail_bound})
        REPORT["full_pushforward_checks"] = rows

    def test_period_norm_by_plane_quadrature(self):
        rows = []
        for x in (0.05, 0.2, 0.6):
            exact = q_norm(x)
            numerical = logpolar_norm(x)
            relative_error = (numerical-exact)/exact
            # A diagnostic quadrature tolerance, not a rigorous integration bound.
            self.assertLess(abs(relative_error), 0.008)
            parameter = 2*x/(1+x)
            first_period_integral = quad(
                lambda theta: 2/math.sqrt(1-parameter*math.sin(theta)**2),
                0, math.pi/2, epsabs=1e-11, epsrel=1e-11)[0]
            self.assertAlmostEqual(first_period_integral, 2*ellipk(parameter), places=10)
            rows.append({"x": x, "exact_norm": exact,
                         "logpolar_norm": numerical,
                         "relative_quadrature_error": relative_error})
        REPORT["norm_quadrature"] = rows

    def test_bounded_displacement_and_iterated_efficiency(self):
        m = 2
        delta = math.log(2*math.pi*m)/math.pi
        rows = []
        for log_inverse_x in (8, 20, 80, 320, 640):
            start = math.exp(-log_inverse_x)
            x = start
            accumulated_norm = 1.0
            v_start = torus_height(start)
            for k in range(1, 4):
                y = pullback(x, m)
                norm = derivative_norm(x, m)
                self.assertGreater(norm, 0)
                self.assertLess(norm, 1)
                accumulated_norm *= norm
                v_next = torus_height(y)
                displacement = 0.5*abs(math.log(v_next/torus_height(x)))
                self.assertLess(displacement, 0.5*math.log(2))
                asymptotic_v = 2**(-k)*v_start + 2*delta*(1-2**(-k))
                asymptotic_norm = 2**(-k)*v_start/asymptotic_v
                if log_inverse_x >= 80:
                    self.assertLess(abs(v_next-asymptotic_v), 2e-6)
                    self.assertLess(abs(accumulated_norm-asymptotic_norm), 2e-6)
                rows.append({"log_inverse_start": log_inverse_x, "k": k,
                             "one_step_displacement": displacement,
                             "iterate_derivative_norm": accumulated_norm,
                             "asymptotic_iterate_norm": asymptotic_norm,
                             "height": v_next})
                x = y
        # Independently compare the cotangent norm to the rectangular-period
        # derivative, differentiating the period ratio by centered differences.
        h = 1e-4
        largest_difference = 0.0
        for x in (0.01, 1e-6, 1e-40, 1e-100):
            y = pullback(x, m)
            dx = (torus_height(x*math.exp(h))-torus_height(x*math.exp(-h)))/(2*h)
            dy = (torus_height(y*math.exp(h))-torus_height(y*math.exp(-h)))/(2*h)
            period_norm = torus_height(x)/torus_height(y)*abs(
                dy*(x*pullback_derivative(x,m)/y)/dx)
            discrepancy = abs(period_norm-derivative_norm(x,m))
            largest_difference = max(largest_difference, discrepancy)
            self.assertLess(discrepancy, 2e-7)
        REPORT["thin_window_limits"] = rows
        REPORT["largest_period_derivative_discrepancy"] = largest_difference
        REPORT["limiting_one_step_displacement_half_log_K"] = 0.5*math.log(2)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(MarkedCosineChecks)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    REPORT["tests_run"] = result.testsRun
    REPORT["successful"] = result.wasSuccessful()
    REPORT["scope"] = "A realized example; no counterexample to characterization."
    Path(__file__).with_name("marked_cosine_thin_window_results.json").write_text(
        json.dumps(REPORT, indent=2) + "\n", encoding="utf-8"
    )
    raise SystemExit(0 if result.wasSuccessful() else 1)
