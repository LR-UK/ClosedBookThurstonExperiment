Marked fat embeddings from almost equality of the companion product
==================================================================

This uses the leaf-pair area lemma in leaf_pair_area.md. It supplies
the geometric injection needed in almost_intersection_stability_gap.md.
The general realization theorem remains unresolved; the application
below is to one additional conditional case of the radial construction.

1. Geometric statement and normalization.

Let X_n,Y_n be marked spheres with the same finite label set A,
including infinity. Let q_n be unit integrable differentials on X_n.
Suppose

 a_n=Ext_(Y_n)(H(q_n)), b_n=Ext_(Y_n)(V(q_n)),
 0<c<=a_n,b_n<=C<infinity,  a_n*b_n->1.

Let r_n,s_n be unit differentials at Y_n with
H(r_n)=H(q_n)/sqrt(a_n) and V(s_n)=V(q_n)/sqrt(b_n).
The intersection calibration gives ||r_n-s_n||_1->0.

There is an INJECTION from the nonzero source fat components of
r_n to the target fat components of q_n. It preserves their masses,
their numbers of finite poles, and their outer marked curve classes.
All statements are after the usual common subsequence extraction.
No bound on d_T(X_n,Y_n) is asserted.

For the proof first deform q_n affinely with horizontal/vertical
coordinate factors 1/sqrt(b_n),1/sqrt(a_n). Call the resulting
surface X'_n and differential Q_n. Its pair is exactly
(V(s_n),H(r_n)), and its area is

                         I_n=1/sqrt(a_n*b_n)->1.

The Teichmuller distance from X_n to X'_n is
(1/4)*|log(a_n/b_n)|, uniformly bounded. Its affine deformation
preserves the marked fat decomposition and pole orders, and
multiplies every flat area by I_n. Thus it suffices to compare
source r_n with target Q_n. This use of bounded displacement is
only for the explicit deformation of q_n to Q_n, not for Y_n.

2. Compatible local maps on every regular source fat compact set.

Fix a nonzero source fat chart, with r_n->R. Its coordinate is
affine, so the global marking infinity stays at coordinate infinity.
Let S be the finite set of all special points of this source
component, together with the zeros of R, and put Omega=sphere-S.
In particular infinity belongs to S. The L1 closeness makes
s_n->R locally uniformly, with all coefficient derivatives, on
Omega. This follows from the submean estimate for holomorphic
coefficients on compact sets avoiding the limiting marked points.

Take a small disk in an R-natural coordinate. The product F_n of
the two source collapse maps has scalar coordinates converging
smoothly, up to independent signs and additive constants, to the
two Euclidean coordinates. It is locally a diffeomorphism and
contains a tree-arc product rectangle of fixed positive size.

The leaf-pair area lemma bounds the total raw area outside the
canonical image C_(Q_n) by 1-I_n. If an inner point of this local
rectangle were outside C_(Q_n), the missing-quadrant lemma would
give a fixed positive amount of such area. Hence the inner
rectangle lies in C_(Q_n) for all large n. Its inverse under the
canonical target leaf-pair map defines a local surface map h_n.

These local maps agree on overlaps: their two tree coordinates
agree and the canonical target leaf-pair map is injective. They
therefore define h_n on every compact subset of Omega, for all
sufficiently large n. They lift equivariantly for the ORIGINAL
marking action of pi_1(sphere-A). In particular every loop in
their domain has the same marked conjugacy class before and
after applying h_n.

The maps have positive orientation on each fixed disk. Otherwise
the negative-crossing area bound in the area lemma would be
bounded below by a fixed positive number, whereas it tends to
zero. In local coordinates their Beltrami coefficients tend
smoothly to zero. Their quadratic-differential pullback satisfies

                            h_n^*Q_n -> R                       (B1)

in the local affine-coordinate sense. Explicitly the target
natural coordinate is u_V+i*u_H; its differential is asymptotic
to either sign of sqrt(R) dz. The positive orientation fixes
the relative signs. Thus no uncontrolled phase factor occurs
in (B1).

The maps are eventually injective on any fixed compact subset
of Omega. If not, take coincident-image points with subsequential
limits. Coinciding limits are excluded by local injectivity on
one slightly larger disk. Distinct limits have disjoint source
disks whose images each contain a target flat disk of a common
positive radius about the coincident image point. Their overlap
has fixed positive area, counted twice in the leaf-pair area
formula. This contradicts the vanishing excess 1-I_n.

3. A target fat normalization and a conformal limit.

Choose a base disk in Omega. Normalize the target by affine maps
using the value and nonzero conformal derivative of h_n on this
disk. A precise local normalization is obtained by removing its
Beltrami coefficient: extend that coefficient by zero outside a
slightly larger fixed disk and take normalized solutions of the
Beltrami equation. They tend to the identity, with first
derivatives on the base disk, since the coefficients tend
smoothly to zero there. The corrected maps are univalent and
holomorphic on the disk. Normalize their value to zero and their
derivative to one.

The univalent distortion bound puts a fixed Euclidean disk about
zero inside the normalized image. There are no target markings
there, because h_n maps to the punctured target. By (B1) the
normalized target coefficient is nonzero at the basepoint in the
limit. The bounded L1 norm and finite number of marked poles
therefore give a nonzero integrable rational limit Q in this
affine target chart. It is a target fat chart in the sense of
Section 2 of fat_component_budget.md. This argument does not
assume a bound on the full marking distance.

Keep this same affine target normalization. The local univalent
normal-family argument extends along a finite chain of overlapping
disks in any fixed compact part of Omega. On each such part the
Beltrami coefficients tend to zero and injectivity was proved in
Section 2. A diagonal subsequence therefore gives a nonconstant
univalent holomorphic map H:Omega->sphere, with

                              R=H^*Q.                            (B2)

One can perform the Beltrami correction on each fixed larger
compact domain; its limit is the identity, so the holomorphic
limits agree on overlaps. The base normalization prevents a
constant limit. Univalence passes to a nonconstant limit by the
usual local zero-count argument.

A univalent holomorphic function on a finitely punctured sphere
has no essential isolated singularity. Indeed density of its
image near an essential singularity would meet the open image
of a disjoint regular disk, contradicting injectivity. Removable
singularities and simple poles are the only possibilities. Thus
H extends to a meromorphic injective map of the sphere and is
Mobius. Equation (B2) extends meromorphically as well.

4. The infinity marking forces the limiting map to be affine.

This point is necessary: total pole count alone would not preserve
the finite-pole capacity used for an entire map.

Suppose H(infinity)=b is finite. Take a sufficiently large source
circle, enclosing all finite source special points. Its image
under H is a small CLOCKWISE circle about b, after increasing
the radius if necessary. Choose it so that its image avoids
every finite target special point other than possibly b inside.
Uniform convergence gives the same winding numbers for h_n.

The source circle is counterclockwise around a nonempty cluster
I of actual finite marked labels. Its homology class in the
punctured plane is the vector with coefficient +1 at labels in
I and zero elsewhere. The target image has coefficient -1 at
labels whose normalized positions tend to b, and zero elsewhere;
if none tends to b it is the zero vector. These two vectors
cannot be equal. But equivariance of h_n for the original marking
requires equality of these oriented homology classes. This is
a contradiction. Therefore H(infinity)=infinity, so H is affine.

This argument works for a root component as well: its outer loop
encloses all finite labels and is still nonzero in the homology
of the punctured plane. It uses the actual infinity marking,
not just an unordered partition of sphere labels.

It now follows from (B2) that the masses and numbers of FINITE
poles of R and Q agree. A large source circle maps to a large
counterclockwise target circle enclosing precisely the finite
target cluster of this fat chart. The equivariance shows that
these two outer curves have the SAME marked conjugacy class,
and hence the same isotopy class as simple curves. Equality of
label partitions alone is not the reason for this conclusion.

For completeness, regular special points cause no hidden merging.
If a source special point carrying a nonempty marked branch were
sent to a nonspecial target point, a small surrounding loop would
become contractible, contrary to its marked conjugacy class.
Conversely a target special point cannot lie in H(Omega): local
univalent convergence would put its nearby actual target markings
inside h_n's puncture-free image. Thus all special-point branches
are retained; the limits are not obtained by forgetting nodes.

5. Distinct source fat components have distinct target components.

If two source components had the same target fat component, their
affine limits in Section 3 would both cover the target sphere
apart from finitely many points. Choose a small target disk away
from all those points. Exhausting both source components and
using local univalent convergence would put that disk in both
images for large n. Its positive area would be duplicate
intersection area. This again contradicts the excess bound.

We have therefore obtained the asserted injection, preserving
mass, finite-pole capacity, and the outer marked curve classes.
Applying the explicit bounded affine deformation back from
Q_n to q_n proves the statement of Section 1.

6. One-step consequence for a norm-efficient entire pushforward.

Suppose in addition g_n:Y_n->X_n are the entire representatives
of the fixed topological map and

                         ||(g_n)_*r_n-q_n||_1->0.               (B3)

Let C_Y,C_X be the sums of finite-pole capacities m_v-2 over
the source and target fat components. The geometric injection
gives C_Y<=C_X. The analytic transfer lemma in Section 3 of
fat_component_budget.md gives C_Y>=C_X, and every target fat
component receives a finite-degree polynomial source component.
Thus equality holds. There are no unused source fat components;
each target has exactly one source; every polynomial degree is
one; and every capacity is preserved.

The geometric injection is consequently a bijection. Identify
source and target components by its preserved marked outer
curves. The affine limits of g_n give a permutation of these
components. A root target cannot receive a polynomial limit,
and an affine root source cannot map to a proper target cluster,
by the root exclusions already proved in fat_component_budget.md.
Hence every component in the permutation is nonroot.

For large fixed n, Rouche's theorem on large circles in the
affine charts gives actual degree-one inverse disks between the
outer cluster curves. The geometric maps identify the endpoint
families with the same marked curve classes. These classes form
a finite multicurve, and a nonempty permutation has a cycle.
It is a Levy cycle for the original topological map.

Therefore an unobstructed map satisfying the companion-product
hypotheses and (B3) has NO target fat component along such a
sequence. This one-step conclusion does not require a bound on
d_T(X_n,Y_n). It uses both the geometric injection and the analytic
transfer lemma; the geometric injection alone is not an exclusion
of source fat mass feeding target thin mass under g_n.

7. Scope and remaining work.

The inputs above are the independent leaf-pair area lemma, the
previous finite-pole fat decomposition and analytic transfer,
ordinary univalent compactness, and the fixed infinity marking.
There is no conclusion for arbitrary almost norming covectors,
for phase efficiency without (B3), or for small companion-product
defect without bounded companion scales. The vanishing-mass
product warning remains valid.

This geometric lemma does not address the principal remaining
closed-annulus-transfer problem in the general realization
argument. Its radial application is recorded separately.
