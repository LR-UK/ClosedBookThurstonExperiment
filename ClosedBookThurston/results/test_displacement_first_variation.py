"""Independent half-plane checks of the endpoint signs and normalization.

These check the elementary formula used in the variational reduction.
They do not test the general realization theorem or its thin case.
"""

import cmath
import json
import math
from pathlib import Path
import random
import unittest


REPORT = {}


def distance(z, w):
    # Curvature -4: ds=|dz|/(2 Im z), agreeing with (1/2) log K.
    # asinh is more stable than acosh near the diagonal.
    return math.asinh(abs(z-w)/(2*math.sqrt(z.imag*w.imag)))


def initial_covector(z, w):
    disk = (w-z)/(w-z.conjugate())
    return -1j*disk.conjugate()/(2*z.imag*abs(disk))


def terminal_covector(z, w):
    return -initial_covector(w, z)


class FirstVariationChecks(unittest.TestCase):
    def test_affine_maps_against_finite_differences(self):
        rng = random.Random(69107)
        worst = 0.0
        count = 0
        for _ in range(450):
            slope = rng.uniform(.2, 2.5)
            offset = complex(rng.uniform(-3, 3), rng.uniform(.1, 3))
            z = complex(rng.uniform(-4, 4), rng.uniform(.2, 6))
            def f(w):
                return slope*w+offset
            if distance(z, f(z)) < .01:
                continue
            p = initial_covector(z, f(z))
            r = terminal_covector(z, f(z))
            covector = slope*r-p
            h = 2e-6*min(1.0, z.imag)
            dx = (distance(z+h, f(z+h))-distance(z-h, f(z-h)))/(2*h)
            dy = (distance(z+1j*h, f(z+1j*h))
                  -distance(z-1j*h, f(z-1j*h)))/(2*h)
            error = abs(complex(dx, -dy)-covector)
            worst = max(worst, error)
            self.assertLess(error, 2e-8)
            self.assertAlmostEqual(2*z.imag*abs(p), 1, places=13)
            self.assertAlmostEqual(2*f(z).imag*abs(r), 1, places=13)
            # The adjoint and differential use the complex derivative,
            # with no extra conjugation and no extra factor of two.
            expected_operator_norm = slope*z.imag/f(z).imag
            self.assertAlmostEqual(2*z.imag*abs(slope*r),
                                   expected_operator_norm, places=13)
            count += 1
        REPORT["affine_map_cases"] = count
        REPORT["maximum_covector_finite_difference_error"] = worst

    def test_inward_and_outward_vertical_directions(self):
        rows = []
        for slope, shift in [(1.0, 1.0), (.5, 1.0), (2.0, 1.0)]:
            for height in [3.0, 10.0, 1e3, 1e7]:
                image_height = slope*height+shift
                z, w = 1j*height, 1j*image_height
                p, r = initial_covector(z, w), terminal_covector(z, w)
                gradient_norm = 2*height*abs(slope*r-p)
                expected = shift/image_height
                self.assertAlmostEqual(gradient_norm, expected, delta=4e-16)
                orientation = 1 if image_height>height else -1
                self.assertAlmostEqual((p*(2j*height*orientation)).real, 1)
                rows.append({"slope": slope, "shift": shift,
                             "height": height,
                             "displacement": distance(z, w),
                             "gradient_norm": gradient_norm,
                             "outward": orientation==1})
        REPORT["vertical_examples"] = rows
        # The inward example also has gradient tending to zero at infinity,
        # although its true minimum is zero at the interior fixed point 2i.
        # Stationarity alone is therefore weaker than global minimality.
        self.assertEqual(distance(2j, .5*2j+1j), 0)


if __name__ == "__main__":
    result = unittest.TextTestRunner(verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(FirstVariationChecks))
    REPORT["tests_run"] = result.testsRun
    REPORT["failures"] = len(result.failures)
    REPORT["errors"] = len(result.errors)
    Path(__file__).with_name("displacement_first_variation_results.json").write_text(
        json.dumps(REPORT, indent=2)+"\n", encoding="utf-8")
    raise SystemExit(not result.wasSuccessful())
