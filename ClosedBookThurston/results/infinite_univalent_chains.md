A necessary condition phrased as univalent pullback chains
=========================================================

This file records a necessary condition and the counterexample route
it originally suggested. That route has now been excluded by the
independent proof in univalent_chain_reduction.md: an infinite chain
already forces a disjoint Levy cycle. The present file is retained for
its direct hyperbolic-length proof and the marked-set restrictions.
Neither file proves the analytic converse in task.md.

Call gamma_0,gamma_1,... a univalent essential pullback chain if every
gamma_n is an essential curve class relative to A=P union {infinity}
and gamma_{n+1} has a closed lift representative mapping to gamma_n
with degree 1. A realized transcendental entire map with finite P
cannot have such an INFINITE chain, even if no periodicity or
disjointness of these curve classes is assumed.

1. Proof of the necessary condition.

Let g be an entire realization and set Y=C minus P and
Z=C minus g^{-1}(P). Essential curves require |P|>=3; thus Y is
hyperbolic. The map g:Z->Y is a holomorphic covering, so its pullback
of the hyperbolic metric is the hyperbolic metric of Z. The inclusion
Z->Y strictly decreases the hyperbolic metric because Z is a proper
subdomain. Equality at one point in Schwarz-Pick would make the
inclusion a covering onto Y, which it is not.

For clarity, g^{-1}(P) is infinite in this setting. Otherwise Z would
be a finite-type punctured plane. An infinite-degree cover of the
finite-positive-area hyperbolic surface Y has infinite hyperbolic
area, while a finite-type punctured plane, when hyperbolic, has finite
area by Gauss-Bonnet. A parabolic punctured plane cannot be a
holomorphic covering of the hyperbolic surface Y either. Consequently
Z is indeed a proper subdomain of Y.

Represent gamma_n by its closed geodesic in Y and lift it with degree
1. Its lift is compact and has the same length in Z. Strict metric
decrease along that compact lift, followed by geodesic minimization
in Y, gives

    length_Y(gamma_{n+1}) < length_Y(gamma_n).           (L1)

The analogous argument for exponential maps is explicitly written in
HSS.pdf, physical p. 12, the final Remark beginning near the bottom
of the page. That page was searched as text and visually inspected.
The present argument uses only the covering and proper-inclusion
facts, so it applies to the entire maps considered here as well.

A finite-area punctured hyperbolic surface has only finitely many
closed geodesics of length at most any fixed L. One elementary
justification is to truncate disjoint cusp neighborhoods. A closed
nonperipheral geodesic entering depth h in a cusp must spend at least
2h in entering and leaving it; geodesics of length at most L therefore
stay in a fixed compact truncation K_L. Join a basepoint to a point
of such a geodesic by a path of uniformly bounded length in a fixed
connected compact neighborhood of K_L. The resulting based loop
has uniformly bounded length. Proper discontinuity of the deck group
on the hyperbolic plane gives only finitely many such based group
elements, hence only finitely many geodesic conjugacy classes.

All curves in a putative infinite chain have length at most
length_Y(gamma_0), so some class would repeat. This contradicts the
strict inequalities (L1). The chain is therefore finite. For each
fixed starting curve there is also a finite maximum length of such a
chain: the number of essential degree-one lifts at any step is finite,
so arbitrarily long chains would give an infinite branch by the
elementary finitely branching tree argument.

The same conclusion applies to an infinite essential pullback chain
whose PRODUCT of degrees is bounded. All but finitely many of its
positive integer degrees would then equal 1, giving an impossible
infinite tail.

2. Restrictions on a hypothetical topological example.

Suppose an infinite univalent chain did exist for a map in the task's
topological class. Let S_n be the finite marked points in the bounded
disk of gamma_n. The no-poles disk-lift argument in levy_reduction.md
makes f a homeomorphism from the lift disk onto the preceding disk.
In particular

    f(S_{n+1}) subset S_n,   |S_{n+1}|<=|S_n|.          (L2)

The integers |S_n| eventually stabilize at some k>=2. Thereafter the
inclusions in (L2) are equalities and f is a bijection between these
sets. Each S_n then has arbitrarily long prehistories inside the
finite functional graph f:P->P. A vertex with arbitrarily long
prehistories in such a graph is periodic: beyond |P| iterates every
vertex lies on a cycle. Hence all points of these S_n are periodic.
On the finite periodic set f is a permutation, so the sequence S_n
is periodic as well. Passing to a suitable iterate of f and a tail
subsequence gives a constant subset S, |S|>=2, fixed pointwise by that
iterate. Its points are noncritical for the iterate, because each
selected pullback disk is univalent.

If the curve classes themselves belonged to one finite disjoint
multicurve, repetition would give a degree-one cycle. Thus a proposed
unobstructed example would need infinitely many changing, intersecting
curve classes enclosing these periodic marked subsets. An abstract
acyclic graph of degree-one arrows is not such an example: it does
not construct a planar covering, verify parabolic conformal type,
or exclude all other Levy cycles.

The combinatorial question originally left here is now resolved in
univalent_chain_reduction.md. Intersection counts are nonincreasing
under degree-one pullback. When they stabilize at a positive value,
the outer boundary of the bounded hull of an intersecting pair lifts
with degree one and encloses more marked points. Repeating this
finite-cardinality increase forces a periodic univalent curve, and
the same pair-hull operation turns any such periodic list into a
disjoint Levy cycle. This excludes the proposed counterexample route
without asserting the analytic estimate (U).
