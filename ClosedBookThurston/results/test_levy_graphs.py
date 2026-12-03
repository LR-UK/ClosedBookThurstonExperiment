"""Finite attempts to falsify the combinatorial lemma in levy_reduction.md.

These enumerate abstract nesting-compatible graphs, not entire functions or
all multicurves. The proof is in the Markdown file; enumeration is auxiliary.
Only the Python standard library is used.
"""

from fractions import Fraction
from itertools import permutations
import json
import math
from pathlib import Path
import unittest


FAMILIES = {
    "chain": [{0, 1}, {0, 1, 2}, {0, 1, 2, 3}, {0, 1, 2, 3, 4}],
    "two_children": [{0, 1}, {2, 3}, {0, 1, 2, 3}, {0, 1, 2, 3, 4}],
    "separate_chains": [{0, 1}, {0, 1, 2}, {3, 4}, {3, 4, 5}],
    "disjoint": [{0, 1}, {2, 3}, {4, 5}, {6, 7}],
}


def incompatible_pairs(sets):
    n = len(sets)
    edges = [(i, j) for i in range(n) for j in range(n)]
    forbidden = []
    for a, (i, j) in enumerate(edges):
        for b in range(a + 1, n * n):
            k, l = edges[b]
            bad = (sets[i] < sets[k] and not sets[j] < sets[l])
            bad |= (sets[k] < sets[i] and not sets[l] < sets[j])
            bad |= (i == k and j != l and not (
                sets[j] < sets[l] or sets[l] < sets[j]))
            if bad:
                forbidden.append((1 << a) | (1 << b))
    return forbidden


def strong_components(adj):
    # Transitive closure, independent of the innermost-vertex proof.
    n = len(adj)
    reach = [[adj[i][j] or i == j for j in range(n)] for i in range(n)]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                reach[i][j] |= reach[i][k] and reach[k][j]
    remaining = set(range(n))
    result = []
    while remaining:
        i = min(remaining)
        comp = {j for j in remaining if reach[i][j] and reach[j][i]}
        remaining -= comp
        result.append(sorted(comp))
    return result


def determinant(matrix):
    n = len(matrix)
    total = Fraction(0)
    for perm in permutations(range(n)):
        inversions = sum(perm[i] > perm[j] for i in range(n) for j in range(i + 1, n))
        term = Fraction((-1) ** inversions)
        for i, j in enumerate(perm):
            term *= matrix[i][j]
        total += term
    return total


class LevyGraphTests(unittest.TestCase):
    report = {}

    def test_exhaustive_nesting_compatible_graphs(self):
        for name, sets in FAMILIES.items():
            with self.subTest(family=name):
                n = len(sets)
                forbidden = incompatible_pairs(sets)
                valid = 0
                cycle_blocks = 0
                max_cycle_length = 0
                for mask in range(1 << (n * n)):
                    if any(mask & pair == pair for pair in forbidden):
                        continue
                    valid += 1
                    adj = [[bool(mask & (1 << (n * i + j)))
                            for j in range(n)] for i in range(n)]
                    for comp in strong_components(adj):
                        if len(comp) == 1 and not adj[comp[0]][comp[0]]:
                            continue
                        cycle_blocks += 1
                        max_cycle_length = max(max_cycle_length, len(comp))
                        for i in comp:
                            self.assertEqual(sum(adj[i][j] for j in comp), 1,
                                             (name, mask, comp, "outdegree"))
                            self.assertEqual(sum(adj[j][i] for j in comp), 1,
                                             (name, mask, comp, "indegree"))
                        for i in comp:
                            for j in comp:
                                if i != j:
                                    self.assertTrue(sets[i].isdisjoint(sets[j]),
                                                    (name, mask, comp))
                self.report[name] = {
                    "patterns_examined": 1 << (n * n),
                    "compatible_patterns": valid,
                    "cyclic_components_checked": cycle_blocks,
                    "maximum_cycle_length": max_cycle_length,
                }

    def test_characteristic_polynomial_sign_and_reciprocals(self):
        # Evaluate det(tI-B) directly by the Leibniz formula, using exact
        # fractions. Cases include a self-loop, all degrees one, and a
        # single degree two on cycles of several different lengths.
        for degrees in ([1], [3], [1, 1], [2, 1], [1, 2, 1], [1, 1, 1, 2]):
            n = len(degrees)
            product = 1
            for degree in degrees:
                product *= degree
            block = [[Fraction(0) for _ in range(n)] for _ in range(n)]
            for i, degree in enumerate(degrees):
                block[i][(i + 1) % n] = Fraction(1, degree)
            for t in (Fraction(-2), Fraction(0), Fraction(1, 3), Fraction(1), Fraction(2)):
                matrix = [[(t if i == j else 0) - block[i][j]
                           for j in range(n)] for i in range(n)]
                self.assertEqual(determinant(matrix), t ** n - Fraction(1, product))

    def test_longest_cycle_is_worst_gap(self):
        # Compare the powers exactly: for ell<=r and D>=2,
        # D^(-1/ell)<=2^(-1/r) iff D^r>=2^ell.
        for r in range(1, 21):
            for ell in range(1, r + 1):
                for degree_product in range(2, 31):
                    self.assertGreaterEqual(degree_product ** r, 2 ** ell)

    def test_uniform_power_bound_with_large_transient(self):
        # A larger algebraic class than the nesting-compatible matrices:
        # each component is a 1/2 self-loop, with every possible forward
        # edge of weight 1. This stresses transient growth before decay.
        for size in range(1, 7):
            matrix = [[Fraction(1, 2) if i == j else Fraction(i < j)
                       for j in range(size)] for i in range(size)]
            power = [[Fraction(i == j) for j in range(size)] for i in range(size)]
            for exponent in range(0, 81):
                norm = max(sum(row) for row in power)
                walk_count = sum(math.comb(exponent, t) * size ** t
                                 for t in range(min(size - 1, exponent) + 1))
                # Raise to size to avoid fractional exponents and rounding:
                # norm <= 4*2^(-exponent/size)*walk_count.
                self.assertLessEqual(norm ** size * 2 ** exponent,
                                     (4 * walk_count) ** size)
                power = [[sum(power[i][k] * matrix[k][j] for k in range(size))
                          for j in range(size)] for i in range(size)]

    def test_individual_spectral_gaps_do_not_bound_mixed_products(self):
        left = [[0, 1], [0, 0]]
        right = [[0, 0], [1, 0]]
        multiply = lambda a, b: [[sum(a[i][k] * b[k][j] for k in range(2))
                                 for j in range(2)] for i in range(2)]
        self.assertEqual(multiply(left, left), [[0, 0], [0, 0]])
        self.assertEqual(multiply(right, right), [[0, 0], [0, 0]])
        product = multiply(left, right)
        self.assertEqual(product, [[1, 0], [0, 0]])
        self.assertEqual(multiply(product, product), product)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(LevyGraphTests)
    outcome = unittest.TextTestRunner(verbosity=2).run(suite)
    result = {
        "purpose": "Auxiliary finite search for counterexamples to the nesting graph lemma",
        "scope": "Four laminar families; all 65536 directed graphs on each family",
        "families": LevyGraphTests.report,
        "tests_run": outcome.testsRun,
        "successful": outcome.wasSuccessful(),
        "limitation": "Does not construct entire maps or establish the analytic sufficiency implication",
    }
    Path(__file__).with_name("levy_graph_test_results.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8")
    raise SystemExit(0 if outcome.wasSuccessful() else 1)
