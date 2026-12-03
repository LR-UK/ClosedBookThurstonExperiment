Leaf-pair rectangles and the marked fat-component problem
========================================================

STATUS: the initial route and its audit questions are retained below.
Section 1 is the proved abstract metric lemma. The completion and
area-counting arguments have subsequently been supplied in
leaf_pair_area.md; the marked fat injection and its efficient-push
application are in marked_fat_embedding.md. In particular the
nonproper quotient of nonintersecting leaf pairs is NOT used.
The general realization theorem remains unresolved.

The intended improvement over a projection to a product-of-trees core
is to use rectangles already lying in that core. No nonexpansive
retraction of the whole product is asserted or needed.

1. An abstract quadrant lemma (proved).

Let T1,T2 be metric trees and C a closed subset of T1 x T2, projecting
onto each tree. Assume that every two points of C can be joined in C
by a path whose coordinate projections traverse the corresponding
tree segments monotonically. Assume also that each fiber of C is a
complete subtree. Then every point outside C is in an open product
of two tree directions disjoint from C; a whole tree is allowed as
one of the factors. A direction is a component of T minus one point.

Proof. Let (a,b) be outside C. The nonempty complete convex fiber
C_a has a gate b0 for b. Choose b_cut strictly between b and b0 and
let D2 be the direction at b_cut containing b. Set

                 K=projection_1(C intersect (T1 x D2)).

Monotone paths show that K is connected, hence convex: the second
coordinate of such a path stays in D2, and its first coordinate
traverses the entire segment between the two first coordinates.
Clearly a is not in K. In fact a is not in its closure. Otherwise
take a_n->a and (a_n,b_n) in C with b_n in D2. A monotone path in C
from (a,b0) to (a_n,b_n) crosses second coordinate b_cut at a point
(x_n,b_cut), where d(x_n,a)<=d(a_n,a). Closedness would put
(a,b_cut) in C, contrary to the definition of the gate b0.

If K is empty, use T1 x D2. Otherwise the convex subtree K stays
a positive distance from a. Choose a cut point between a and its
closure, and let D1 be the direction containing a. It is disjoint
from K, so D1 x D2 is the required missing quadrant. QED.

A quantitative consequence is useful. Suppose I1 x I2 is a product
of finite tree arcs, with its ordinary product length measure. If a
point of the inner rectangle, at distance at least eta from every
side, is outside C, a missing quadrant through it removes at least
eta^2 of that rectangle. Intersecting a tree direction with an arc
gives an end interval (or the whole arc). Consequently

  area((I1 x I2) minus C)<eta^2
        implies inner_eta(I1 x I2) is contained in C.             (L1)

This is stronger than a statement that almost every point belongs
to C. Missing slits through the interior are ruled out by the
quadrant structure, not by an area bound alone.

2. Proposed canonical core for one flat differential.

Let Q be an integrable differential on a finite marked surface and
let U be the flat metric completion of its punctured universal cover.
Let T_V,T_H be its two foliation-dual trees, including the fixed
points at completed peripheral ends. Consider

                  P:U -> T_V x T_H,   C_Q=P(U).

The proposed elementary verification is as follows.

* U is complete and CAT(0). Zeros have angle (k+2)*pi>=3*pi;
  a removed marked point is unwrapped in the universal cover, so
  its completion has infinite angle, even for a simple pole of Q.
  Thus no positive cone curvature remains in U. This needs to be
  formulated for the possibly non-locally-compact completion.
* A completed vertical or horizontal leaf is convex. Its prongs
  are separated by angles at least pi, so its intrinsic paths are
  local geodesics, hence geodesics. A nonsingular complete leaf is
  a proper geodesic line. Critical leaves are completed trees.
* A flat geodesic crosses any regular leaf at most once. Such a
  leaf separates the universal cover, so each crossed leaf must be
  crossed by every joining path. Therefore its two projections
  have no backtracking, and

   d_TV(P_V x,P_V y)+d_TH(P_H x,P_H y)
      = length_(flat L1) of that geodesic.                        (L2)

  The right side lies between its Euclidean flat length and
  sqrt(2) times that length. In particular P is injective and
  bi-Lipschitz for these two intrinsic metrics.
* Completeness and (L2) make C_Q closed. Its fibers are complete
  subtrees, and projected flat geodesics give the monotone paths
  of Section 1. Its projections are onto the actual leaf spaces.
  The treatment of tree-completion points must be checked rather
  than silently assuming every completion point is a leaf.

If these assertions are established with their stated completions,
(L1) applies to C_Q. An open product rectangle contained in C_Q
is an ordinary flat rectangle of U. In particular its interior
cannot include a zero or a completed puncture: the local link at
such a point has respectively more than four quadrant sectors or
infinitely many, and cannot contain the closed four-sector link of
an embedded product rectangle. At a regular point the inverse of
P is exactly the usual pair of flat coordinates.

This last assertion also needs care at trees with dense branch
points: a product of two chosen arcs is meant, not an open set in
the entire product of trees.

3. The area-counting statement still to be audited.

Let q have unit area on X, and let Y carry unit differentials r,s
with

 H(r)=H(q)/sqrt(a),  V(s)=V(q)/sqrt(b),
 a=Ext_Y(H(q)),      b=Ext_Y(V(q)).

Set I=1/sqrt(a*b)<=1. The affine deformation of q with coordinate
scales 1/sqrt(b),1/sqrt(a) has area I and precisely the pair
(V(s),H(r)). Call this differential Q on a surface X'. The
marking distance from X to X' is (1/4)*|log(a/b)|; this remains
bounded when a,b are bounded above and below. Its area factor I
tends to one in the application.

Identify the two source foliation trees with those of Q using the
given MF classes. The two collapse maps on the universal cover of
Y define a product map F. Its raw unsigned intersection area is

 D=integral_Y |du_V wedge du_H|
  =integral_Y sqrt(|r*s|)*|cos((arg s-arg r)/2)| <=1.             (L3)

The geometric intersection number of these foliations is I, so
I<=D. The stronger assertion needed here is

 area counted by F outside C_Q <=D-I,                            (L4)

together with the same excess bound for duplicate intersections
inside the core (and half that bound for negative intersections).

The proposed proof is an intersection count on generic pairs of
lifted leaves, modulo the deck action. The canonical Q leaves
intersect at most once. For an intersecting pair their signed
intersection count is one; for a nonintersecting pair it is zero.
The same counts hold for representatives of the same two MF
classes on Y. Integrate the unsigned counts against the product
of transverse measures. The canonical count integrates to I and
the source count to D. Nonessential crossings, opposite-sign
pairs, and duplicate crossings account for the excess D-I.

For weighted multicurves this is the ordinary bigon/intersection
count. For general foliations the intended justification is either
the corresponding count for proper lifted leaves or a finite
train-track approximation followed by coarea and monotone limits.
The following details must not be skipped: almost-everywhere
leaf identification through Whitehead moves; signed counts for
possibly noncompact recurrent leaves; quotient multiplicities;
and exclusion of positive-measure failures at completion points.
There is no invocation of an unavailable general core theorem.

4. Why (L4) would yield marked local maps on every source fat piece.

Assume a_n,b_n have positive upper/lower bounds, a_n*b_n->1, and
take a nonzero source fat limit R of r_n. The already proved
intersection calibration gives ||r_n-s_n||_1->0, so s_n has the
same coefficient limit R in this chart.

Choose a small simply connected rectangle D in the R-coordinate,
away from its zeros, poles, and all marked limit points. The two
source collapse maps map D into two tree arcs; their scalar
coordinates tend smoothly to Re integral sqrt(R) and
Im integral sqrt(R). Hence F_n is a local diffeomorphism on D,
and its image contains a product rectangle of fixed positive size.

If an inner point of this product rectangle were outside C_(Q_n),
(L1) would force a fixed positive amount of raw intersection area
outside the core. This contradicts (L4), since D_n-I_n->0.
Therefore the whole inner rectangle lies in C_(Q_n) for large n.
On a smaller source rectangle define

                        h_n=P_(Q_n)^(-1) o F_n.                 (L5)

It is a flat local map with dilatation tending to one, and its
pullback of Q_n tends to R. A negative orientation on a fixed
rectangle would consume a fixed amount of the signed-count
excess, so the orientation must be positive for large n.

Finitely many such rectangles cover any compact part of the
source fat component away from its finite singular/special set.
Their maps agree on overlaps because P_(Q_n) is injective. The
maps are equivariant for the ORIGINAL marking action. Thus this
construction retains the full marked homotopy information; it is
not an identification based only on subsets of puncture labels.

Two distinct fixed source disks cannot have overlapping images
of fixed area: that would give duplicate essential crossings,
again contradicting the excess bound. This should give injective
maps on every fixed fat compact set for sufficiently large n.
The argument must also handle sequences of image coincidences by
using the uniform local flat radius around both preimages.

5. Proposed consequence sufficient for the efficient pushforward.

The preceding maps would send each source fat component to one
target fat component. An embedded disk of fixed flat radius
cannot lie in the all-thin region, whose long flat cylinders have
circumference tending to zero. After normalization and exhaustion
of the source component, (L5) would give a univalent holomorphic
map between the two finite-pole models. It extends across their
finitely many missing points and is Mobius. The pulled-back
quadratic differentials therefore agree, preserving the area and
the number of poles. Duplicate-excess exclusion makes this an
INJECTION from source fat components to target fat components.

One does not need to prove the reverse geometric injection for
the intended application. For a norm-efficient entire pushforward,
the earlier analytic fat budget already gives

       total source pole capacity >= total target pole capacity.

The proposed injection gives the reverse inequality, since each
matched capacity is equal. Equality then forces the analytic fat
maps to be affine and to permute the matched components. The
equivariance of (L5) would supply the full marked curve matching
formerly obtained from bounded displacement. The old root-component
exclusion and boundary-cycle argument would then give a Levy cycle.

If this route survives the audits, global_extremal_gradient.md
would let it exclude an arational uniquely ergodic radial limit
for an unobstructed map: all efficient fixed windows have common
vertical data and nearly equal companion products; fat exclusion
would make the fixed ray entirely cylindrical, hence Strebel,
contradicting arational unique ergodicity. The remaining radial
limits without unique ergodicity would still need separate work.

Nothing in Sections 2-5 is yet used to mark that case, or the main
goal, as completed. In particular the area-counting and completion
issues must be settled first, and the exhaustion/marked embedding
step must be written with the precise fat-chart definitions.

Source audit: Ant.pdf physical p. 11, the paragraph headed
Extremal length horocycles, was searched in text and inspected as
a PNG. It states the embedding q -> (F(q),F(-q)), the area equality
||q||_1=i(F(q),F(-q)), and the diagonal scaling (exp(t),exp(-t)).
The exponent in the next extremal-length formula is 2(t-s).
Theorem 7.3 on the same page concerns two actual geodesics and is
not being applied to an image path F(r(t)). There are no figures
or tables on that page, and the relevant formulas are readable.
