"""Local checks of the closed-form cylinder/strip energy construction.

These check signs, periods, factors, and growth in explicit models.
They are not a formal verification of the geometric compactness proof.
Only the Python standard library and local output files are used.
"""

import cmath
from fractions import Fraction as Q
import json
import math
from pathlib import Path
import unittest


def poly_square(coeff):
    out = [Q(0)] * (2 * len(coeff) - 1)
    for i, a in enumerate(coeff):
        for j, b in enumerate(coeff):
            out[i + j] += a * b
    return out


def integral_poly(coeff, lo, hi):
    return sum(c * (hi ** (j + 1) - lo ** (j + 1)) / (j + 1)
               for j, c in enumerate(coeff))


def primitive(x):
    """CDF of rho(x)=3(1-x*x)/4 on [-1,1]."""
    if x <= -1:
        return Q(0)
    if x >= 1:
        return Q(1)
    return Q(1, 2) + Q(3, 4) * x - Q(1, 4) * x ** 3


def rho(x):
    return Q(3, 4) * (1 - x * x) if abs(x) <= 1 else Q(0)


def primitive_difference_energy(width):
    """Integral (CDF(x)-CDF(x/M))**2 dx, exactly for rational M>=1."""
    m = Q(width)
    if m < 1:
        raise ValueError("width must be at least one")
    inner = [Q(0), Q(3, 4) * (1 - 1 / m), Q(0),
             -Q(1, 4) * (1 - 1 / m ** 3)]
    # On 1<=x<=M change variable t=x/M before integration.
    outer = [Q(1, 2), -Q(3, 4), Q(0), Q(1, 4)]
    return 2 * (integral_poly(poly_square(inner), Q(0), Q(1))
                + m * integral_poly(poly_square(outer), 1 / m, Q(1)))


def collar_energy(width, collar_width=1, period=1):
    """Linear collar interpolation, including its normal derivative.

    alpha=m*rho_1 dx - d(chi*Phi), chi=1-s/a.
    Tangential coefficient: m*((1-chi)*rho_1+chi*rho_M).
    Normal coefficient: Phi/a (the plus sign comes from -chi').
    """
    m, a, p = Q(width), Q(collar_width), Q(period)
    rho_one_l2 = Q(3, 5)
    rho_m_l2 = Q(3, 5) / m
    cross = Q(3, 4) / m - Q(3, 20) / m ** 3
    tangential = a * p ** 2 * (rho_one_l2 + cross + rho_m_l2) / 3
    normal = p ** 2 * primitive_difference_energy(m) / a
    return tangential + normal


def strip_and_collars(height, width, period=1):
    h, m, p = Q(height), Q(width), Q(period)
    strip = p ** 2 * h * Q(3, 5) / m
    return strip + 2 * collar_energy(m, period=p)


class CylinderEnergyTests(unittest.TestCase):
    samples = []

    def test_exact_period_and_compact_primitive(self):
        coeff = [Q(3, 4), Q(0), -Q(3, 4)]
        self.assertEqual(integral_poly(coeff, Q(-1), Q(1)), 1)
        self.assertEqual(integral_poly(poly_square(coeff), Q(-1), Q(1)),
                         Q(3, 5))
        for m in (Q(1), Q(2), Q(13, 2), Q(100)):
            for x in (-2 * m, -m, m, 2 * m):
                self.assertEqual(primitive(x) - primitive(x / m), 0)
            # Matching horizontal integrals make the primitive zero at
            # BOTH ends. A nonzero constant tail would invalidate the
            # compact-support argument in the geometric proof.
            self.assertEqual(primitive(2 * m) - primitive(-2 * m), 1)
            self.assertEqual(primitive(Q(2)) - primitive(Q(-2)), 1)

    def test_torus_metric_and_double_lift_factor(self):
        for u in (Q(-3), Q(0), Q(7, 2)):
            for v in (Q(1, 3), Q(1), Q(17)):
                for c in (Q(-2), Q(0), u, Q(9)):
                    # v*g^{-1} applied to the constant covector (1,c).
                    energy = (u * u + v * v - 2 * u * c + c * c) / v
                    self.assertEqual(energy, v + (c - u) ** 2 / v)
                    self.assertGreaterEqual(energy, v)
                self.assertEqual((u*u + v*v - 2*u*u + u*u)/v, v)
        for d in (1, 2, 3, 17):
            for h in (Q(1), Q(100), Q(10000)):
                # Circumference d, height H, period +/-1 on each lift.
                one_lift = (Q(1, d) ** 2) * (d * h)
                self.assertEqual(2 * one_lift, 2 * h / d)

    def test_strip_energy_is_sublinear_with_both_collar_costs(self):
        ratios = []
        for exponent in range(0, 13, 2):
            h = 10 ** exponent
            width = 10 ** (exponent // 2)
            energy = strip_and_collars(h, width, period=3)
            ratio = energy / h
            ratios.append(ratio)
            # A conservative analytic O(sqrt(H)) bound, including
            # the two normal-energy terms often omitted in this model.
            self.assertLessEqual(energy, 30 * width)
            self.samples.append({"height": h, "width": width,
                                 "energy": float(energy),
                                 "energy_over_height": float(ratio)})
        self.assertTrue(all(b < a for a, b in zip(ratios, ratios[1:])))
        self.assertLess(float(ratios[-1]), 1e-5)

    def test_schwarz_pick_rearrangement_and_boundary_sign(self):
        # Entire affine Pick maps with boundary multiplier >=1 provide
        # exact sign checks for the rearrangement used in (E5).
        for scale, shift in ((1.0, 1.0j), (2.0, 0.5j), (1.25, 2+0.1j)):
            f = lambda z: scale * z + shift
            z = -0.7 + 0.8j
            w = 0.3 + 1.4j
            for _ in range(20):
                fw = f(w)
                lhs = abs(f(z) - fw.conjugate())**2 / (f(z).imag * fw.imag)
                rhs = abs(z - w.conjugate())**2 / (z.imag * w.imag)
                self.assertLessEqual(lhs, rhs * (1 + 1e-13))
                rearranged = (w.imag / fw.imag
                              * abs(f(z)-fw.conjugate())**2
                              / abs(z-w.conjugate())**2)
                self.assertLessEqual(rearranged,
                                     f(z).imag / z.imag * (1 + 1e-13))
                self.assertGreaterEqual(f(z).imag, z.imag)
                w = fw

    def test_sheared_cylinder_keeps_transverse_period(self):
        # In w=x+(k/H)y+iy, dx=d(Re w)-(k/H)d(Im w).
        # The transverse old-coordinate path has zero period, including
        # its negative shear term.  Omitting that term changes periods.
        for h in (Q(1, 3), Q(2), Q(1000)):
            for k in (-10000, -1, 0, 3, 10000):
                for length, period in ((Q(1), Q(1)), (Q(7), Q(-3))):
                    a = period / length
                    b = -a * k / h
                    self.assertEqual(a*k+b*h, 0)
                    self.assertEqual(a*length, period)
                    # Independent metric calculation: det g=1 and
                    # g^{-1}_{xx}=1+(k/H)^2 in old coordinates.
                    energy = a*a*(1+Q(k, 1)**2/h**2)*length*h
                    self.assertEqual(energy,
                                     period**2/length*(h+Q(k*k, 1)/h))
                    if k:
                        self.assertNotEqual(a*k, 0)

    def test_arbitrary_twist_error_requires_denominator_term(self):
        # Exact admissible zero-twist model: u=0, v=2H+1.
        # It satisfies 2H<=v and v+u^2/v<=2H+1.
        # For k=H^3 the error is O(T/H) but is NOT O(sqrt(T)).
        ratios_to_root = []
        for h_int in (10, 100, 1000, 10000):
            h, k = Q(h_int), Q(h_int**3)
            v, u = 2*h+1, Q(0)
            t = h+k*k/h
            target = v+(u+2*k)**2/v
            error = abs(target-2*t)
            self.assertLessEqual(error, 1+t/h)
            ratios_to_root.append(float(error)/math.sqrt(float(t)))
        self.assertTrue(all(b>a for a,b in
                            zip(ratios_to_root, ratios_to_root[1:])))
        self.assertGreater(ratios_to_root[-1], 1e5)

        # Include a cross term near the allowed O(sqrt(H)) size:
        # H=s^2, u=s, v=2H+1; zero-twist energy <=2H+3/2.
        for s in (1, 3, 100):
            h, u = Q(s*s), Q(s)
            v = 2*h+1
            self.assertLessEqual(v+u*u/v, 2*h+Q(3, 2))
            for k_int in (-10**12, -s*s, 0, s*s, 10**12):
                k = Q(k_int)
                t = h+k*k/h
                target = v+(u+2*k)**2/v
                bound = 4*(1+math.sqrt(float(t))+float(t/h))
                self.assertLessEqual(float(abs(target-2*t)), bound)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(CylinderEnergyTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    output = {"tests_run": result.testsRun,
              "failures": len(result.failures), "errors": len(result.errors),
              "samples": CylinderEnergyTests.samples,
              "scope": "Explicit energy and algebra checks; not a theorem verifier."}
    Path(__file__).with_name("cylinder_energy_results.json").write_text(
        json.dumps(output, indent=2) + "\n", encoding="utf-8")
    raise SystemExit(0 if result.wasSuccessful() else 1)
