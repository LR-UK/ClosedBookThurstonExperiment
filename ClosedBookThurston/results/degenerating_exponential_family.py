"""Local numerical checks for degenerating_exponential_family.md."""

from __future__ import annotations

import cmath
import json
import math
from pathlib import Path


def parameters(k: int) -> tuple[complex, complex, complex, int]:
    if k <= 0:
        raise ValueError("k must be a positive integer")
    c = 2j * math.pi * k
    ell = cmath.log(c)
    w = ell - cmath.log(ell)
    for iteration in range(1, 81):
        ew = cmath.exp(w)
        residual = w * (ew - 1) - c
        correction = residual / ((1 + w) * ew - 1)
        w -= correction
        if abs(correction) <= 4e-15 * max(1.0, abs(w)):
            break
    else:
        raise ArithmeticError("Newton iteration failed to converge")
    lam = w + c
    a = w / lam
    return w, lam, a, iteration


def local_pullback(t: complex, a: complex, w: complex, k: int) -> complex:
    # This branch has L(a)=w; the test points stay near a.
    ell = w - cmath.log(t / a)
    c = 2j * math.pi * k
    return ell / (ell + c)


def sample(k: int) -> dict:
    w, lam, a, iterations = parameters(k)
    c = 2j * math.pi * k
    residual = abs(w * (cmath.exp(w) - 1) - c) / abs(c)
    derivative = -c / (w * (w + c))
    modulus = math.log(1 / (4 * abs(a))) / (2 * math.pi)
    return {
        "k": str(k),
        "w": [w.real, w.imag],
        "a": [a.real, a.imag],
        "iterations": iterations,
        "relative_root_residual": residual,
        "portrait_g_of_a_error": abs(a * cmath.exp(lam * a) - 1),
        "portrait_g_of_1_error_using_exact_integer_period": abs(a * cmath.exp(w) - 1),
        "fixed_point_coordinate_error": abs(local_pullback(a, a, w, k) - a),
        "annulus_modulus": modulus,
        "derivative_norm_at_fixed_point": abs(derivative),
    }


def run() -> dict:
    ks = [10, 100, 1000, 10000, 10**6, 10**12, 10**24, 10**48, 10**96, 10**192]
    return {
        "purpose": "Auxiliary entire examples; not a counterexample to task.md",
        "large_argument_policy": "Use exp(2*pi*i*k)=1 exactly for integer k",
        "samples": [sample(k) for k in ks],
    }


if __name__ == "__main__":
    output = run()
    path = Path(__file__).with_name("degenerating_exponential_results.json")
    path.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    for row in output["samples"]:
        print(
            f"k={row['k']}: modulus={row['annulus_modulus']:.8g}, "
            f"derivative={row['derivative_norm_at_fixed_point']:.8g}, "
            f"residual={row['relative_root_residual']:.3g}"
        )
