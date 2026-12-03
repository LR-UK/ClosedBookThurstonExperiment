"""Finite cone and grid diagnostics for the proposed leaf-pair core route.

These do not verify the recurrent-leaf area count or the main theorem.
"""
from collections import deque
import itertools
import json
from pathlib import Path
import unittest

import numpy as np


REPORT = {}


def tree_coordinates(radius, angle, prongs):
    vertical_branch = int(np.floor((angle + np.pi/2)/np.pi))
    horizontal_branch = int(np.floor(angle/np.pi))
    if prongs is not None:
        vertical_branch %= prongs
        horizontal_branch %= prongs
    return ((vertical_branch, radius*abs(np.cos(angle))),
            (horizontal_branch, radius*abs(np.sin(angle))))


def star_distance(a, b):
    return abs(a[1]-b[1]) if a[0] == b[0] else a[1]+b[1]


class LeafPairCoreModels(unittest.TestCase):
    def test_cone_geodesics_and_product_tree_distances(self):
        rng = np.random.default_rng(191203)
        largest_identity_error = 0.0
        largest_ratio = 0.0
        cases = 0
        for prongs in [2, 3, 4, 5, 8, None]:
            for _ in range(900):
                r1, r2 = np.exp(rng.uniform(-3, 3, size=2))
                if prongs is None:
                    theta1, theta2 = rng.uniform(-12*np.pi, 12*np.pi, size=2)
                    adjusted2 = theta2
                else:
                    total_angle = prongs*np.pi
                    theta1, theta2 = rng.uniform(0, total_angle, size=2)
                    difference = (theta2-theta1+total_angle/2) % total_angle-total_angle/2
                    adjusted2 = theta1+difference
                separation = abs(adjusted2-theta1)
                first = tree_coordinates(r1, theta1, prongs)
                second = tree_coordinates(r2, theta2, prongs)
                product_distance = sum(star_distance(a,b) for a,b in zip(first,second))
                if separation < np.pi:
                    dx = r1*np.cos(theta1)-r2*np.cos(adjusted2)
                    dy = r1*np.sin(theta1)-r2*np.sin(adjusted2)
                    euclidean_distance = np.hypot(dx,dy)
                    geodesic_l1 = abs(dx)+abs(dy)
                else:
                    euclidean_distance = r1+r2
                    geodesic_l1 = sum(coordinate[1] for coordinate in first+second)
                error = abs(product_distance-geodesic_l1)
                self.assertAlmostEqual(product_distance, geodesic_l1,
                                       delta=4e-13*(r1+r2))
                ratio = product_distance/euclidean_distance
                self.assertGreaterEqual(ratio, 1-2e-13)
                self.assertLessEqual(ratio, np.sqrt(2)+2e-13)
                largest_identity_error = max(largest_identity_error,error)
                largest_ratio = max(largest_ratio,ratio)
                cases += 1

            # The cone link is a 2m-cycle (or a path for an unwrapped puncture).
            indices = range(2*prongs) if prongs is not None else range(-12,12)
            allowed = set()
            for sector in indices:
                theta = (sector+0.5)*np.pi/2
                pair = tree_coordinates(1,theta,prongs)
                allowed.add((pair[0][0],pair[1][0]))
            vertical = sorted({pair[0] for pair in allowed})
            horizontal = sorted({pair[1] for pair in allowed})
            squares = sum(all((v,h) in allowed for v in vs for h in hs)
                          for vs in itertools.combinations(vertical,2)
                          for hs in itertools.combinations(horizontal,2))
            self.assertEqual(squares, 1 if prongs == 2 else 0)
        REPORT.update(cone_pairs=cases,
                      maximum_l1_identity_absolute_error=largest_identity_error,
                      maximum_product_over_euclidean_distance=largest_ratio)

    def test_exhaustive_four_by_four_quadrant_models(self):
        size = 4
        points = list(itertools.product(range(size),repeat=2))
        tested = 0
        missing_points = 0
        for mask in range(1,1 << len(points)):
            chosen = {p for i,p in enumerate(points) if mask & (1 << i)}
            rows = [[x for x in range(size) if (x,y) in chosen] for y in range(size)]
            cols = [[y for y in range(size) if (x,y) in chosen] for x in range(size)]
            if any(not group or group[-1]-group[0]+1 != len(group)
                   for group in rows+cols):
                continue
            start = next(iter(chosen))
            seen, queue = {start}, deque([start])
            while queue:
                x,y = queue.popleft()
                for q in [(x-1,y),(x+1,y),(x,y-1),(x,y+1)]:
                    if q in chosen and q not in seen:
                        seen.add(q)
                        queue.append(q)
            if seen != chosen:
                continue
            # Check the required monotone-path hypothesis independently by BFS.
            for start in chosen:
                distances, queue = {start:0}, deque([start])
                while queue:
                    x,y = queue.popleft()
                    for q in [(x-1,y),(x+1,y),(x,y-1),(x,y+1)]:
                        if q in chosen and q not in distances:
                            distances[q] = distances[(x,y)]+1
                            queue.append(q)
                for end in chosen:
                    self.assertEqual(distances[end],
                                     abs(start[0]-end[0])+abs(start[1]-end[1]))
            for p in set(points)-chosen:
                has_missing_quadrant = any(
                    not any(sx*(q[0]-p[0]) >= 0 and sy*(q[1]-p[1]) >= 0
                            for q in chosen)
                    for sx,sy in itertools.product([-1,1],repeat=2))
                self.assertTrue(has_missing_quadrant, (chosen,p))
                missing_points += 1
            tested += 1
        self.assertGreater(tested,500)
        REPORT.update(finite_grid_cores=tested,
                      missing_grid_points_checked=missing_points)


if __name__ == '__main__':
    result = unittest.TextTestRunner(verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(LeafPairCoreModels))
    REPORT.update(tests_run=result.testsRun,failures=len(result.failures),
                  errors=len(result.errors),
                  scope='Finite cone/grid models only; no recurrent-leaf area-count verification.')
    Path(__file__).with_name('leaf_pair_core_model_results.json').write_text(
        json.dumps(REPORT,indent=2)+'\n',encoding='utf-8')
    raise SystemExit(not result.wasSuccessful())
