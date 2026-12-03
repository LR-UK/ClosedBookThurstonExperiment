"""Finite checks for the directional annulus-energy argument.

The tree enumeration concerns disjoint multicurves only; it does not
identify arbitrary punctured-sphere curves by their enclosed subsets.
These are auxiliary tests, not a proof of the realization theorem.
"""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
import json
from math import gcd
from pathlib import Path
import unittest


@lru_cache(None)
def binary_clusters(labels):
    """All rooted binary trees, recorded as their nonsingleton clusters."""
    if len(labels) == 1:
        return (frozenset(),)
    first, remaining = labels[0], labels[1:]
    result = set()
    for left_extra_count in range(len(remaining)):
        for extra in combinations(remaining, left_extra_count):
            left = (first,) + extra
            right = tuple(x for x in remaining if x not in extra)
            for one in binary_clusters(tuple(sorted(left))):
                for two in binary_clusters(right):
                    result.add(one | two | {frozenset(labels)})
    return tuple(result)


def all_edge_subfamilies(n):
    # Infinity is a separate leaf. The full finite cluster is peripheral.
    whole = frozenset(range(n))
    result = set()
    for tree in binary_clusters(tuple(range(n))):
        edges = tuple(tree - {whole})
        for mask in range(1 << len(edges)):
            result.add(frozenset(edges[j] for j in range(len(edges))
                                 if mask & (1 << j)))
    return result


class FourMarkDetectorTests(unittest.TestCase):
    report = {}

    def test_every_edge_has_a_four_mark_detector(self):
        # Exhaust all rooted binary trees through six finite markings,
        # and all their edge subfamilies (hence also higher-valence trees).
        counts = {}
        for n in range(3, 7):
            families = all_edge_subfamilies(n)
            four_sets = [frozenset(b) for b in combinations(range(n+1), 4)]
            edge_checks = 0
            for family in families:
                for edge in family:
                    good = [b for b in four_sets
                            if len(b & edge) == 2
                            and all(len(b & other) != 2
                                    for other in family if other != edge)]
                    self.assertTrue(good, (n, family, edge))
                    edge_checks += 1
            counts[str(n)] = {"families": len(families),
                              "edge_checks": edge_checks}
        self.report["tree_enumeration"] = counts

    def test_torus_energy_detects_all_tested_primitive_slopes(self):
        # On C/(Z+tau Z), the two disjoint lifts of a sphere annulus
        # with primitive core p+q*tau have maximal common modulus
        # Im(tau)/(2*|p+q*tau|^2). Check each period-energy inequality
        # separately, not just the weaker sum bound.
        checked = 0
        for u in (Q(-100), Q(-3, 2), Q(0), Q(7, 3), Q(100)):
            for v in (Q(1, 1000), Q(2, 3), Q(1), Q(1000)):
                energy_a = (u*u+v*v)/v
                energy_b = 1/v
                for p in range(-20, 21):
                    for q in range(-20, 21):
                        if gcd(p, q) != 1:
                            continue
                        length_square = (p+q*u)**2+(q*v)**2
                        mu = v/(2*length_square)
                        self.assertGreaterEqual(energy_a, 2*mu*p*p)
                        self.assertGreaterEqual(energy_b, 2*mu*q*q)
                        self.assertGreaterEqual(energy_a+energy_b,
                                                2*mu*(p*p+q*q))
                        self.assertGreaterEqual(p*p+q*q, 1)
                        checked += 1
        self.report["primitive_slope_checks"] = checked


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(FourMarkDetectorTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    output = {"tests_run": result.testsRun,
              "failures": len(result.failures), "errors": len(result.errors),
              "checks": FourMarkDetectorTests.report,
              "scope": "Finite detector and exact energy checks; not a theorem verifier."}
    Path(__file__).with_name("four_mark_detector_results.json").write_text(
        json.dumps(output, indent=2) + "\n", encoding="utf-8")
    raise SystemExit(0 if result.wasSuccessful() else 1)
