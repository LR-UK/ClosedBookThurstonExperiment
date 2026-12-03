"""Edge-by-edge checks for the gap-closing tree-bundle construction.

Random models include core translations with no global fixed point,
outside reflections/permutations with a common fixed point, and loops.
The independent mathematical proof is bounded_tree_competitors.md.
"""

import json
import math
from pathlib import Path
import random
import unittest


REPORT = {}


def line_distance(x,y):
    return abs(x-y)


def line_move(x,p,t):
    difference = x-p
    return p+math.copysign(max(0,abs(difference)-t),difference)


def tripod_distance(x,y):
    return abs(x[1]-y[1]) if x[0]==y[0] else x[1]+y[1]


def tripod_move(x,p,t):
    t = min(t,tripod_distance(x,p))
    if x[0]==p[0]:
        return (x[0],x[1]+math.copysign(t,p[1]-x[1]))
    if t<=x[1]:
        return (x[0],x[1]-t)
    return (p[0],t-x[1])


def gap_close(values, reference, core_edges, outside_vertices, center,
              distance, move):
    core_count = len(reference)
    bound = max((distance(reference[i],action(reference[j]))
                 for i,j,action in core_edges),default=0.0)
    values = list(values)
    changes = 0
    while True:
        ordered = sorted((distance(values[i],reference[i]),i)
                         for i in range(core_count))
        previous = 0.0
        selected = None
        for j,(radius,index) in enumerate(ordered):
            if radius-previous>bound+1e-10:
                selected = (j,previous,radius-previous-bound)
                break
            previous=radius
        if selected is None:
            break
        j,threshold,amount=selected
        for radius,index in ordered[j:]:
            values[index]=move(values[index],reference[index],amount)
        # s_{R,t}(r)=r-min(t,max(0,r-R)); boundary vertices have
        # already been modified as core vertices, so act here only outside.
        for index in outside_vertices:
            radius=distance(values[index],center)
            reduction=min(amount,max(0.0,radius-threshold))
            values[index]=move(values[index],center,reduction)
        changes+=1
        if changes>core_count:
            raise AssertionError("More than n gaps were closed")
    return values,bound,changes


class BoundedTreeCompetitorChecks(unittest.TestCase):
    def check_graph(self,values,reference,core_edges,outside_edges,center,distance,move):
        all_edges=core_edges+outside_edges
        before=[distance(values[i],action(values[j])) for i,j,action in all_edges]
        modified,bound,changes=gap_close(values,reference,core_edges,
                                        range(len(reference),len(values)),center,distance,move)
        after=[distance(modified[i],action(modified[j])) for i,j,action in all_edges]
        largest_excess=max((new-old for old,new in zip(before,after)),default=0.0)
        self.assertLessEqual(largest_excess,2e-8)
        max_radius=max(distance(modified[i],reference[i]) for i in range(len(reference)))
        self.assertLessEqual(max_radius,len(reference)*bound+2e-8)
        self.assertLessEqual(changes,len(reference))
        return largest_excess,max_radius,bound,changes

    def test_line_bundles_with_translations_and_reflections(self):
        rng=random.Random(41273)
        worst=-math.inf
        for _ in range(600):
            n=rng.randrange(4,11)
            reference=[0.0]+[rng.uniform(-3,3) for _ in range(n-2)]+[0.0]
            values=[rng.uniform(-1500,1500) for _ in range(n+7)]
            core_edges=[]
            for i,j in [(i,i+1) for i in range(n-1)]+[(0,n-1),(2,2),(1,n-2)]:
                sign=rng.choice((-1,1)); shift=rng.uniform(-4,4)
                core_edges.append((i,j,lambda z,sign=sign,shift=shift:sign*z+shift))
            # Include a core translation loop, so the full action need not
            # have any common fixed point.
            core_edges.append((1,1,lambda z:z+1.25))
            outside_path=[0]+list(range(n,n+7))+[n-1]
            outside_edges=[]
            for i,j in zip(outside_path,outside_path[1:]):
                sign=rng.choice((-1,1))
                outside_edges.append((i,j,lambda z,sign=sign:sign*z))
            outside_edges.append((n+2,n+2,lambda z:-z))
            excess,*_=self.check_graph(values,reference,core_edges,outside_edges,0.0,
                                      line_distance,line_move)
            worst=max(worst,excess)
        REPORT["line_bundle_cases"]=600
        REPORT["largest_line_edge_increase"]=worst

    def test_branching_tree_bundles(self):
        rng=random.Random(31073)
        worst=-math.inf
        center=(0,0.0)
        for _ in range(600):
            n=rng.randrange(4,11)
            reference=[center]+[(rng.randrange(3),rng.uniform(0,4)) for _ in range(n-2)]+[center]
            values=[(rng.randrange(3),rng.uniform(0,1500)) for _ in range(n+7)]
            core_edges=[]
            for i,j in [(i,i+1) for i in range(n-1)]+[(0,n-1),(2,2),(1,n-2)]:
                permutation=rng.sample(range(3),3)
                core_edges.append((i,j,lambda z,permutation=permutation:(permutation[z[0]],z[1])))
            outside_path=[0]+list(range(n,n+7))+[n-1]
            outside_edges=[]
            for i,j in zip(outside_path,outside_path[1:]):
                permutation=rng.sample(range(3),3)
                outside_edges.append((i,j,lambda z,permutation=permutation:(permutation[z[0]],z[1])))
            excess,*_=self.check_graph(values,reference,core_edges,outside_edges,center,
                                      tripod_distance,tripod_move)
            worst=max(worst,excess)
        REPORT["tripod_bundle_cases"]=600
        REPORT["largest_tripod_edge_increase"]=worst

    def test_linear_dependence_on_core_size(self):
        n=9
        reference=[0.0]*n
        values=[float(i) for i in range(n)]+[0.0]
        core_edges=[(i,i+1,lambda z:z-1.0) for i in range(n-1)]
        outside_edges=[(0,n,lambda z:z),(n,n,lambda z:-z)]
        excess,max_radius,bound,changes=self.check_graph(values,reference,core_edges,
                                                        outside_edges,0.0,
                                                        line_distance,line_move)
        self.assertEqual(excess,0.0)
        self.assertEqual(bound,1.0)
        self.assertEqual(changes,0)
        self.assertEqual(max_radius,n-1)
        REPORT["zero_energy_chain"]={"core_vertices":n,"L":bound,
                                     "maximum_radius":max_radius,
                                     "edge_energy":0.0}


if __name__=="__main__":
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(BoundedTreeCompetitorChecks)
    result=unittest.TextTestRunner(verbosity=2).run(suite)
    REPORT["tests_run"]=result.testsRun
    REPORT["successful"]=result.wasSuccessful()
    REPORT["scope"]="Uniform bounded competitors for fixed graph/tree bundles only."
    Path(__file__).with_name("bounded_tree_competitor_results.json").write_text(
        json.dumps(REPORT,indent=2)+"\n",encoding="utf-8")
    raise SystemExit(0 if result.wasSuccessful() else 1)
