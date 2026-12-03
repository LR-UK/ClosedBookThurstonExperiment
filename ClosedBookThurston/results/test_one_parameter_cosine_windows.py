"""Checks of section 6 of marked_cosine_thin_windows.md.

This verifies a realized one-parameter cosine example, not a counterexample
to the characterization. Epsilon is used to avoid rounding 1-epsilon to 1.
"""

import cmath
import json
import math
from pathlib import Path
import unittest

from scipy.optimize import brentq
from scipy.special import ellipk, ellipkm1


REPORT = {}


def theta_from_epsilon(epsilon):
    return 2 * math.asin(math.sqrt(epsilon/2))


def epsilon_pullback(epsilon, m):
    theta = theta_from_epsilon(epsilon)
    return 2*theta/(2*math.pi*m+theta)


def height(epsilon):
    parameter = epsilon/2
    return float(ellipkm1(parameter)/ellipk(parameter))


def norm(epsilon):
    parameter = epsilon/2
    return float(4*ellipk(parameter)*ellipkm1(parameter))


def scalar(epsilon):
    theta = theta_from_epsilon(epsilon)
    return math.sin(theta)/(2*theta)


class OneParameterCosineChecks(unittest.TestCase):
    def test_actual_one_parameter_postsingular_portrait(self):
        rows = []
        for m in (1, 2, 5, 20):
            b0 = 2*math.pi*m
            d = brentq(lambda z: z/math.tan(z/2)**2-b0,
                       1e-9, math.pi/2, xtol=1e-14)
            parameter = b0+d
            p = b0-d
            self.assertAlmostEqual(parameter*math.cos(parameter), p, places=11)
            self.assertAlmostEqual(parameter*math.cos(-parameter), p, places=11)
            self.assertAlmostEqual(parameter*math.cos(p), p, places=11)
            self.assertGreater(parameter*math.sin(d), 1)
            epsilon_fixed = 1-p/parameter
            self.assertAlmostEqual(epsilon_pullback(epsilon_fixed,m), epsilon_fixed, places=13)
            rows.append({"m": m, "d": d, "lambda": parameter,
                         "p_fixed": p, "epsilon_fixed": epsilon_fixed,
                         "fixed_point_multiplier": parameter*math.sin(d)})
        REPORT["one_parameter_realizations"] = rows

    def test_full_pushforward_and_three_residues(self):
        rows = []
        truncation = 1800
        for m in (1, 3):
            for epsilon in (0.02, 0.2):
                theta = theta_from_epsilon(epsilon)
                b = 2*math.pi*m+theta
                u = 1-epsilon_pullback(epsilon,m)
                s = 1-epsilon
                self.assertAlmostEqual(math.cos(b), s, places=13)
                self.assertAlmostEqual(math.cos(b*u), s, places=13)
                # The two nearby source poles straddle the critical point.
                self.assertAlmostEqual((b+b*u)/2, 2*math.pi*m, places=13)
                residue = (-1/(2*(1-u)) + 1/(2*(1+u)) + 1/(u*u-1))/(b*math.sin(theta))
                self.assertAlmostEqual(residue*(s*s-1), scalar(epsilon), places=12)
                for w in (0.25+0.4j, -0.5+0.7j):
                    angle = cmath.acos(w)
                    denominator = (b*cmath.sin(angle))**2
                    terms = []
                    for k in range(-truncation, truncation+1):
                        for sign in (-1,1):
                            z = (sign*angle+2*math.pi*k)/b
                            terms.append(1/((z*z-1)*(z-u))/denominator)
                    calculated = complex(math.fsum(z.real for z in terms),
                                         math.fsum(z.imag for z in terms))
                    exact = scalar(epsilon)/((w*w-1)*(w-s))
                    error = abs(calculated-exact)
                    # b/(2*pi)<m+1. The same four-tail bound as for (C10)
                    # applies with m+1 replacing m.
                    tail_bound = 64*(m+1)**3/(abs(denominator)*truncation**2)
                    self.assertLess(error, tail_bound+2e-12)
                    rows.append({"m": m,"epsilon":epsilon,"w":[w.real,w.imag],
                                 "absolute_error":error,"analytic_tail_bound":tail_bound})
        REPORT["one_parameter_full_pushforwards"] = rows

    def test_bounded_displacement_and_efficient_critical_windows(self):
        rows = []
        m = 2
        delta = math.log(4*math.pi*m)/math.pi
        for logarithm in (10,40,160,640):
            epsilon = math.exp(-logarithm)
            original_height = height(epsilon)
            accumulated_norm = 1.0
            for k in range(1,4):
                next_epsilon = epsilon_pullback(epsilon,m)
                step_norm = scalar(epsilon)*norm(epsilon)/norm(next_epsilon)
                self.assertGreater(step_norm,0)
                self.assertLess(step_norm,1)
                accumulated_norm *= step_norm
                next_height = height(next_epsilon)
                displacement = 0.5*abs(math.log(next_height/height(epsilon)))
                self.assertLess(displacement,0.5*math.log(2))
                predicted_height = 2**(-k)*original_height + 2*delta*(1-2**(-k))
                predicted_norm = 2**(-k)*original_height/predicted_height
                if logarithm >=160:
                    self.assertLess(abs(next_height-predicted_height),2e-6)
                    self.assertLess(abs(accumulated_norm-predicted_norm),2e-6)
                rows.append({"log_inverse_epsilon_start":logarithm,"k":k,
                             "one_step_displacement_half_log_K":displacement,
                             "iterate_derivative_norm":accumulated_norm,
                             "predicted_iterate_norm":predicted_norm,
                             "new_epsilon":next_epsilon})
                epsilon = next_epsilon
        REPORT["one_parameter_thin_windows"] = rows


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(OneParameterCosineChecks)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    REPORT["tests_run"] = result.testsRun
    REPORT["successful"] = result.wasSuccessful()
    REPORT["scope"] = "Realized cosine examples; DS Proposition 3.7 with its mass condition is not contradicted."
    Path(__file__).with_name("one_parameter_cosine_window_results.json").write_text(
        json.dumps(REPORT,indent=2)+"\n",encoding="utf-8"
    )
    raise SystemExit(0 if result.wasSuccessful() else 1)
