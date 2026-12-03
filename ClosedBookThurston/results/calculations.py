"""Local checks of auxiliary formulas, not a decision procedure for Thurston maps.

Only the Python standard library is used. Matrix records use the convention
(lift class i, target class j, positive finite degree d), contributing 1/d to M[i][j].
"""

from fractions import Fraction
from itertools import combinations
from pathlib import Path
import cmath
import json
import math


def annulus_modulus(inner, outer):
    if not 0 < inner < outer or not math.isfinite(outer):
        raise ValueError("Require finite radii 0 < inner < outer")
    return (math.log(outer) - math.log(inner)) / (2 * math.pi)


def thurston_matrix(size, lifts):
    matrix = [[Fraction(0) for _ in range(size)] for _ in range(size)]
    for i, j, degree in lifts:
        if not (0 <= i < size and 0 <= j < size):
            raise ValueError("Class index outside the matrix")
        if not isinstance(degree, int) or degree <= 0:
            raise ValueError("Only positive finite covering degrees contribute")
        matrix[i][j] += Fraction(1, degree)
    return matrix


def matvec(matrix, vector):
    return [sum((a * b for a, b in zip(row, vector)), Fraction(0))
            for row in matrix]


def cycle_matrix(degrees):
    n = len(degrees)
    return thurston_matrix(n, [(i, (i + 1) % n, d) for i, d in enumerate(degrees)])


def hyperbolic_distance(z, w):
    """Upper half-plane distance for ds = |dz| / Im(z), curvature -1."""
    if z.imag <= 0 or w.imag <= 0:
        raise ValueError("Both points must lie in the open upper half-plane")
    return 2 * math.asinh(abs(z - w) / (2 * math.sqrt(z.imag * w.imag)))


def translation(z):
    return z + 1j


def translation_derivative_norm(z):
    if z.imag <= 0:
        raise ValueError("Point must lie in the open upper half-plane")
    return z.imag / (z.imag + 1)


def approximating_map(z, n):
    if n < 2:
        raise ValueError("Require n >= 2")
    return (1 - 1 / n) * z + 1j


def numerical_winding_of_power(degree, samples=1024):
    if degree < 1 or samples <= 2 * degree:
        raise ValueError("Need a positive degree and enough angular samples")
    values = [cmath.exp(2j * math.pi * k / samples) ** degree
              for k in range(samples + 1)]
    return sum(cmath.phase(b / a) for a, b in zip(values, values[1:])) / (2 * math.pi)


def main():
    modulus_checks = []
    for m in (0.01, 0.25, 1.0, 3.5):
        for degree in (1, 2, 7, 30):
            target_inner = math.exp(-2 * math.pi * m)
            source_inner = target_inner ** (1 / degree)
            computed = annulus_modulus(source_inner, 1)
            expected = m / degree
            modulus_checks.append({"target_modulus": m, "degree": degree,
                                   "source_modulus": computed, "expected": expected,
                                   "absolute_error": abs(computed - expected)})
    # The arrangement is the row structure in Hub.pdf, physical pp. 140-141,
    # Fig. 10.8.1. The numerical degrees and moduli below are our test choices.
    figure_matrix = thurston_matrix(4, [(0, 1, 2), (0, 2, 3), (0, 3, 5)])
    figure_vector = list(map(Fraction, [7, 2, 3, 5]))
    points = [complex(x, y) for x in (-3, 0, 5) for y in (0.01, 0.5, 1, 10, 100)]
    pairs = list(combinations(points, 2))
    ratios = [hyperbolic_distance(translation(z), translation(w)) /
              hyperbolic_distance(z, w) for z, w in pairs]
    report = {
        "scope": "Auxiliary formula checks only; neither a proof nor a counterexample to the proposed equivalence.",
        "annulus_checks": modulus_checks,
        "power_map_winding": {str(d): numerical_winding_of_power(d) for d in (1, 2, 7, 30)},
        "figure_row_matrix": [[str(a) for a in row] for row in figure_matrix],
        "figure_row_moduli": [str(a) for a in figure_vector],
        "figure_row_result": [str(a) for a in matvec(figure_matrix, figure_vector)],
        "translation_pairs_checked": len(pairs),
        "translation_all_sampled_distances_strictly_decrease": all(r < 1 for r in ratios),
        "translation_sample_distance_ratio_range": [min(ratios), max(ratios)],
        "translation_derivative_norms": {str(y): translation_derivative_norm(complex(0, y))
                                         for y in (1, 10, 100, 1000, 1000000)},
        "translation_orbit": [{"n": n, "height": n + 1,
                               "distance_from_i": hyperbolic_distance(1j, (n + 1) * 1j),
                               "exact_formula_log_n_plus_one": math.log(n + 1)}
                              for n in (0, 1, 10, 100, 10000)],
        "approximants": [{"n": n, "fixed_point_height": n,
                          "fixed_point_residual": abs(approximating_map(n * 1j, n) - n * 1j),
                          "distance_fixed_point_from_i": hyperbolic_distance(1j, n * 1j)}
                         for n in (2, 10, 100, 10000)],
    }
    output = Path(__file__).with_name("calculation_results.json")
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Saved {output.name}: {len(modulus_checks)} modulus checks; {len(pairs)} distance checks.")


if __name__ == "__main__":
    main()
