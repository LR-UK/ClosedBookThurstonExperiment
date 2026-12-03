"""Exact checks for polynomial_equality_limits.md; no symbolic packages."""

import json
from pathlib import Path
import unittest


def add(a, b):
    result = [0] * max(len(a), len(b))
    for j, value in enumerate(a):
        result[j] += value
    for j, value in enumerate(b):
        result[j] += value
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result


def scale(a, c):
    return [c * value for value in a]


def multiply(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for j, x in enumerate(a):
        for k, y in enumerate(b):
            result[j + k] += x * y
    return result


def derivative(a):
    return [j * a[j] for j in range(1, len(a))]


def chebyshev(d):
    if d == 0:
        return [1]
    previous, current = [1], [0, 1]
    for _ in range(1, d):
        previous, current = current, add(multiply([0, 2], current), scale(previous, -1))
    return current


def partitions(n, lower=1):
    if n == 0:
        yield ()
    for first in range(lower, n + 1):
        for tail in partitions(n - first, first):
            yield (first,) + tail


def ramification_check():
    total_states = 0
    for degree in range(1, 13):
        fibers = {(degree - len(p), p.count(1)) for p in partitions(degree)}
        # All possible (total ramification, total unramified preimages).
        states = {(0, 0)}
        for target_poles in range(1, 9):
            states = {
                (ram + r, simple + t)
                for ram, simple in states
                for r, t in fibers
                if ram + r <= degree - 1
            }
            if target_poles >= 3:
                for ram, simple in states:
                    total_states += 1
                    if simple - 2 < degree * (target_poles - 2):
                        raise AssertionError((degree, target_poles, ram, simple))
    return total_states


class PolynomialEqualityTests(unittest.TestCase):
    def test_chebyshev_pullback_identity(self):
        for degree in range(1, 41):
            poly = chebyshev(degree)
            deriv = derivative(poly)
            lhs = multiply([-1, 0, 1], multiply(deriv, deriv))
            rhs = scale(add(multiply(poly, poly), [-1]), degree**2)
            self.assertEqual(lhs, rhs, msg=f"degree {degree}")

    def test_ramification_partition_bound(self):
        self.assertGreater(ramification_check(), 0)

if __name__ == "__main__":
    count = ramification_check()
    Path(__file__).with_name("polynomial_equality_test_results.json").write_text(
        json.dumps({"ramification_states_checked": count, "exact_chebyshev_degrees": [1, 40]}, indent=2) + "\n",
        encoding="utf-8",
    )
    unittest.main(verbosity=2)
