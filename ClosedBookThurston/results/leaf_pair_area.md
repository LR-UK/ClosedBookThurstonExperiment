The canonical leaf-pair image and its intersection-area excess
=============================================================

This records the independent geometric and area arguments underlying
Sections 2-3 of leaf_pair_core_route.md. The subsequent passage to
marked fat-component embeddings is still being audited separately.
No full realization theorem, or completed uniquely ergodic case, is
claimed here.

1. Flat completion and the two actual leaf spaces.

Let Q be a nonzero integrable quadratic differential on a finite
marked surface X. Write U for the metric completion of the universal
cover of the punctured surface, in its Q-flat metric. It is a complete
geodesic CAT(0) space, including for punctured X: this is stated in
DLR.pdf physical p. 8, Section 2.1, where the extension over the
markings is explicitly infinitely branched. DLR.pdf physical
pp. 9-10, Remark 8, gives the local geodesic criterion, including
the single finite angle at a completed peripheral point.

Define a completed vertical critical leaf by adjoining all its
singular endpoints and vertical prongs, and do the same horizontally.
Nonsingular complete leaves are geodesic lines. Critical leaves
are complete geodesic trees: at each junction the angles between
successive vertical prongs, or horizontal prongs, are at least pi.
Thus their intrinsic paths are local geodesics and hence geodesics
in U. They cannot have cycles. Completeness follows from the finite
base critical graph and its complete rays; the finitely many saddle
connection lengths have a positive minimum. The infinitely many
peripheral prongs meet at their included completion point.

In particular each completed leaf is convex. A flat geodesic
between x,y meets each regular leaf at most once. A regular leaf
is a proper line in the punctured universal cover and separates it.
Consequently every joining path crosses each regular leaf crossed
by the geodesic. Critical leaves have zero transverse measure.
At a completed puncture, approximate the geodesic by a small-radius
detour; its added transverse length tends to zero. The angle to be
traversed is finite for the particular pair of incident rays.

It follows that the usual transverse-distance quotient has as its
zero classes precisely the completed leaves, and that

 d_V(P_V x,P_V y)=integral_[x,y] |Re sqrt(Q)|,
 d_H(P_H x,P_H y)=integral_[x,y] |Im sqrt(Q)|.                    (A1)

The quotients are the actual foliation leaf trees. We do not append
unrealized metric-completion points to these trees. A finite
Whitehead equivalence and marking isotopy identify these actual
leaf trees equivariantly and isometrically: a Whitehead edge is
already contained in one zero-distance critical leaf. This is the
tree identification used below. The finite-Whitehead convention is
Ant.pdf physical p. 5, footnote 3, visually checked.

For P=(P_V,P_H), summing (A1) gives

 d_flat(x,y)<=d_V(P_V x,P_V y)+d_H(P_H x,P_H y)
                         <=sqrt(2)*d_flat(x,y).                 (A2)

The sum is exactly the Manhattan length of the flat geodesic.
Both projections have no backtracking. Thus P is an embedding,
its image C_Q is closed, and every two image points are joined
inside C_Q by a path monotone in both tree coordinates. A fiber
is the other projection of a completed leaf; that projection is
an isometry of the leaf, so the fiber is a complete subtree.
Both projections of C_Q are onto, by the actual-leaf convention.

The abstract quadrant lemma of leaf_pair_core_route.md now applies.
Every point outside C_Q lies in a missing product of tree directions.
If a product rectangle has less than eta^2 of its area outside C_Q,
its inner rectangle at margin eta lies entirely in C_Q.

An embedded product rectangle in C_Q has regular flat interior.
At a zero, the link of U has a cycle of more than four quadrant
sectors; at a completed marked point it has an infinite chain of
sectors. Neither has the closed four-sector link of the interior
of a product rectangle. At ordinary points P is just the pair of
flat coordinates. Therefore the inverse image of such a rectangle
is an ordinary flat rectangle, and P's inverse there is a local
flat isometry. This does not assert a projection of the whole
product of trees onto C_Q.

2. Generic leaves and their endpoint intersection counts.

Here the relevant generic leaves exclude critical leaves, which
are a transverse-null union. Their endpoint description can be
justified on a compact surface with boundary without assuming
properness of the flat completion U.

Choose disjoint small flat cone disks about the marked points.
A noncritical geodesic line meets any lifted disk in at most one
interval, by convexity. In its unwrapped cone this interval is a
straight chord with angular separation less than pi. Replacing
the chord by the shorter boundary arc multiplies its length by

                  theta/(2*sin(theta/2))<=pi/2,
                             0<=theta<=pi.                      (A3)

After these replacements the leaf lies in the universal cover of
the compact surface obtained by deleting the disk interiors. Its
length between boundary points is at most pi/2 times the original
flat geodesic distance, and the intrinsic distance in the truncated
surface is at least that original distance. Up to a bounded error
for endpoints within a replacement arc, it is a uniform
quasigeodesic there. Hence it has two distinct endpoints in the
boundary of this universal cover. One may use the convex cocompact
hyperbolic model of DLR.pdf physical pp. 14-15, Section 2.6, for
this boundary; the group action on its convex hull is cocompact.

The standard foliation-to-lamination straightening records these
endpoints and the transverse measure. The identification MF=ML
is stated in DLR.pdf physical p. 9, Section 2.2 continuation.
Isotopies in the marking and finite Whitehead moves preserve the
endpoint labels of generic leaves. A move changes only a finite
critical graph and transports the complementary regular leaves;
after truncation it is a bounded proper homotopy on the universal
cover. Closed-cylinder leaves retain their individual transverse
parameters, even though their straightened geodesics have the
same endpoints.

For a generic vertical and horizontal leaf of Q that intersect,
the intersection is unique, because both leaves are convex and
their regular directions are transverse. Their endpoints alternate
in the boundary order. Orient the two transverse parameters so
this intersection has positive local sign. Any representatives
of these same two generic leaves on another marked surface have
signed intersection count one. This is the proper-line crossing
count: truncate the lines sufficiently far beyond their finitely
many intersections in a disk and use the alternating boundary
endpoints. When the unsigned count is finite, write it as

                         N=N_++N_-,  N_+-N_-=1.                (A4)

Finiteness is needed only almost everywhere, and follows from the
area formula in the next section. If the unsigned count is infinite,
the lower bound N>=1 remains true. The curve version of the linked-
endpoint count is explicitly stated in DLR.pdf physical p. 11,
immediately after Lemma 9. The above argument explains the generic-
leaf extension used here; it is not a claim that that paragraph
already states the full extension.

3. Area count without a quotient measure on nonintersecting pairs.

Let r,s be integrable differentials on Y, with

                         V(s)=V(Q),  H(r)=H(Q)

as measured-foliation classes in the fixed marking. Identify the
two actual leaf trees by these equivalences. The two source
collapse maps give F:U_Y->T_V x T_H. Its raw unsigned Jacobian
has integral

 D=integral_Y |du_V wedge du_H|
  =integral_Y sqrt(|r*s|)*|cos((arg s-arg r)/2)|.                 (A5)

Here u_V is locally Re integral sqrt(s), and u_H is locally
Im integral sqrt(r). Absolute values remove the independent
choices of square-root sign. In particular
D<=sqrt(||r||_1*||s||_1). Put I=||Q||_1=i(V(Q),H(Q)).

Consider only pairs in C_Q. Modulo the deck action these are
ordinary target points. On the transverse generic locus, the
partial map h=P^(-1)F is locally smooth. To see this even when
the trees have dense branching, note that at a noncritical leaf
point the two local transverse arcs have a common open interval.
Two arcs through the interior of the same valence-two tree point
cannot diverge immediately there. The critical-leaf exceptions
are transverse-null. The zero-Jacobian set is also harmless for
the area formula; if it were identically zero, the two source
foliations would coincide and I would be zero.

Use countably many such local charts and the ordinary area formula
to obtain, with multiplicity,

 D_core=integral_(F^-1(C_Q)/deck) |du_V wedge du_H|
       =integral_X N(x)*|Q(x)| >= I.                            (A6)

Almost every target pair has at least one source crossing by the
endpoint count in Section 2. Since D is finite, (A6) also makes
N finite for almost every target point. Equation (A4) therefore
gives

 D_core-I=2*integral_X N_-(x)*|Q(x)|.

In particular

 D_outside:=D-D_core <=D-I,                                    (A7)

and negative source intersections over the core have total raw
area (D_core-I)/2. Any target set covered by at least two source
crossings uses at least its area in the excess D-I. These bounds
are valid with all multiplicities counted.

No measure on the quotient of the NONintersecting leaf-pair space
was used. Its deck action need not be proper. The only quotient
measure used in (A6) is the ordinary area of the canonical target
surface, through P. This avoids an unjustified global quotient
construction in the first informal version of the argument.

4. Normalization for almost equality of the companion product.

With a=Ext_Y(H(q)), b=Ext_Y(V(q)), ||q||_1=1, take unit r,s with
H(r)=H(q)/sqrt(a), V(s)=V(q)/sqrt(b). The affine deformation with
coordinate factors 1/sqrt(b),1/sqrt(a) gives Q with the same pair
as r,s and area I=1/sqrt(a*b). Thus D<=1 and (A7) is bounded by

                             1-1/sqrt(a*b).                     (A8)

If r_n and s_n have a common nonzero fat coefficient limit, local
source rectangles map diffeomorphically to tree-arc rectangles
of fixed positive size. Equations (A7)-(A8) and the quadrant lemma
put their inner rectangles entirely in C_(Q_n) for all large n.
The maps P^(-1)F therefore exist on compact regular parts of each
source fat piece. They have positive orientation by (A4) and the
vanishing negative-area bound, and their local distortion tends
to one. Their compatibility and equivariance are inherited from
the two global collapse maps and the fixed marking identifications.

Passing from these local maps to an injection of whole marked fat
components, with pole/mass preservation and the boundary isotopies
needed by the entire-map capacity argument, is the next step. It
has not yet been substituted into the main proof.

5. Local tests and source scope.

test_leaf_pair_core_models.py checks 5,400 pairs in finite cones
of angles m*pi and in an unwrapped peripheral cone. The tree-product
distance matches the independent flat-geodesic Manhattan calculation;
maximum absolute error is 3.197442310920451e-14. It also checks
the absence of a four-sector link at every tested singular cone.
An exhaustive 4-by-4 grid check finds 1,110 connected cores with
convex fibers and verifies the missing-quadrant assertion at all
7,168 missing grid points. Both tests pass in 0.852 seconds.
These tests do NOT verify the generic-leaf or marked exhaustion
arguments and do not numerically verify the main theorem.

The DLR pages cited above were read as extracted text and visually
inspected. On physical pp. 10-11, Lemma 9 uses the factor 1/2 and
the integral over [0,pi]; its foliation parameter is exp(i*theta)
times sqrt(q), unlike the half-angle convention for exp(i*theta)q.
The local geodesic angle is at least pi, including at punctures.
Physical p. 15, Lemma 14, is about proper paths and is not being
silently used for recurrent whole leaves. No figures or tables
occur on the inspected pages, and all relevant formulas were
readable. The new area-counting estimates are independent
derivations, not results attributed verbatim to DLR or Ant.
