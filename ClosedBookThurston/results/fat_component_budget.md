A finite-area component budget for efficient iterate windows
==========================================================

This extends the normal-inverse-branch argument to finite-area pieces
when other target markings collide or escape. The extra selection and
mass-accounting steps are supplied below. The conclusion only excludes
fat mass at the start of a sufficiently long efficient iterate window.
It leaves the purely thin-to-thin case and the full theorem unresolved.

1. Assertion.

Let N>=3 be the number of finite markings, R=N-2, and
m=R*(R+1). Fix an unobstructed infinite-degree entire topological map
f and a displacement bound D. Suppose tau_n are points with
d_T(tau_n,sigma(tau_n))<=D, and write tau_{j,n}=sigma^j(tau_n).
Let g_{j,n} be the entire map from level j to level j-1 in their
pullback diagrams. Suppose q_{m,n} have norm 1, and define

 q_{j-1,n}=(g_{j,n})_*q_{j,n},       1<=j<=m,
 ||q_{0,n}||_1 -> 1.                                 (F1)

Then all intermediate norms tend to 1. The conclusion is
that q_{0,n} has no nonzero integrable fat limit after affine changes
of coordinates and subsequence extraction. The finite number of
thin components may still carry its entire limiting mass.

2. A common finite budget for fat components.

At each of the finitely many levels j, normalize the finite marking
set to have diameter 1 with one point at 0. Extract its limiting
clusters. Within each collapsed cluster use its own diameter and one
of its marked points as an affine chart, and repeat. Every splitting
reduces the cardinality of the clusters involved, so this gives a
finite rooted tree. The root contains the marking infinity; all
nonroot vertices have their parent node as their infinity point.
Suppress unstable components. This is a direct finite-point cluster
construction, not a compactification of the infinite preimage set.

Let n_v be the number of special points on component v, counting its
actual markings and its incident nodes. Every vertex is stable, so
n_v>=3. If the tree has V vertices, then

 sum_v(n_v-3)=(N+1)+2(V-1)-3V=N-V-1<=N-2.             (F2)

The L1 bound gives normality of the rescaled rational coefficients
away from special points, by the submean estimate. Any nonzero limit
Q_v has finite total L1 mass by Fatou, so it is an integrable sphere
differential with at most simple poles. All its poles are at special
points. If m_v is its number of FINITE poles, then

 1<=c_v:=m_v-2<=n_v-3.

The lower bound follows because a nonzero integrable sphere quadratic
differential has at least four poles in total. Hence the sum C_j of
c_v over all nonzero fat components at level j satisfies

                        0<=C_j<=R.                  (F3)

Every nonzero fat limit in the finite-pole decomposition occurs in
one of these charts, up to bounded affine coordinate changes. Indeed,
it has at least three distinct finite surviving poles, each arising
from some actual marked points. The maximal set of marked points
remaining bounded in that chart has diameter comparable to its scale;
all other marked points escape to infinity in the chart. The finite
cluster construction therefore has exactly the corresponding vertex.
The three surviving pole positions fix its scale up to bounded affine
changes. Two disjoint fat pieces cannot belong to the same vertex:
their rescaled supports would each recover a nonzero rational
differential on the same plane, giving positive overlapping mass.

Conversely, a nonzero limit Q_v cannot be supplied by thin pieces on
a compact set away from its finitely many special points. A thin
model has coefficient c_n->0 in logarithmic coordinates. In a fixed
fat chart its mass on such a compact set tends to zero, unless its
center approaches that set at a vanishing scale, in which case any
remaining mass is concentrated at the center. Such a center must be
a marked cluster point, since the actual rational coefficients are
locally normally convergent elsewhere. Removing small neighborhoods
of those finitely many points removes arbitrarily little |Q_v|-mass.
Thus every nonzero Q_v is accounted for by its corresponding fat
piece. Diagonal compact exhaustions, excluding shrinking child disks
and stopping before parent scales, give disjoint piece supports with
the stated limits. The remaining mass is on thin annuli by HSS.pdf,
physical p. 24, Theorem 5.2, already inspected. This uses the bounded
number of actual marked poles, not any finiteness of the full preimage
set of the map.

3. Analytic transfer lemma.

For one efficient step p_n=(g_n)_*q_n with norm loss tending to zero,
the transfer facts are:

 (a) Positive mass in a target FAT component cannot come from a
     source THIN component.

 (b) A source fat component that contributes positive mass to a
     target fat component has a polynomial limit G of finite degree
     d>=1, and its limiting differentials satisfy

                     Q=c G^*P,  c>0.                (F4)

 (c) All of that source fat component's mass goes to this ONE target
     fat component. Every target fat component receives mass from
     at least one source fat component.

Here target markings may collide at finite nodes and others may tend
to infinity. The assertion is NOT the compact-target lemma as stated;
the following explains the additional argument required.

In the target fat chart, let B be the finite set of finite limits of
all markings, including nodes at which P has no pole. Off B the
coefficients converge to the integrable nonzero P. Choose a compact
set of positive P-mass avoiding B and zeros of P. The push-forward of
|q_n| differs in total mass from |p_n| by the norm defect, so positive
target fat mass must have positive preimage mass in some source piece
after subsequence extraction. There are only finitely many pieces.

Use a good source point and the small cancellation defect as in
uniform_target_contraction.md. Koebe bounds the inverse scale by its
distance to an actual source marking. Continue inverse branches over
the universal cover pi:Disk->C\B. No convergence theorem for varying
universal covers is needed: for each r<1, the compact pi(closed Disk_r)
avoids all target markings for all sufficiently large n. Since Disk_r
is simply connected, pi restricted to Disk_r lifts through g_n with
the chosen initial inverse value. The lifts are consistent on smaller
disks. The same finite-chain Koebe argument gives normality there;
then take a diagonal limit as r increases to 1.

For a fat source with nonshrinking inverse scale the limit is a
covering G:U->C\B and satisfies (F4) by the phase/open-mapping argument.
Since Q and P have finite positive area, its degree is finite. The
compactification and injective-source-inclusion argument makes G
rational. Entire approximants exclude finite poles by their winding
number on a small circle, so G is polynomial. Bounded target singular
values are NOT assumed here, so polynomial limits must be allowed.

A shrinking inverse scale instead gives G^*P=C dz^2. A thin source
gives either that identity or G^*P=C dz^2/z^2. The end argument at
target infinity from uniform_target_contraction.md uses only that P
is integrable there. A square-root primitive has a finite limit and
zero period after at most a double turn. A universal end would make
its source inclusion periodic, contradicting injectivity; a finite
end would produce a finite pole of G, contradicting entire
approximation. Thus these alternatives are excluded even when
other singular values escape to infinity in the target fat chart.
This gives (a) and the nonshrinking alternative in (b).

Once G is polynomial, convergence of g_n extends across the finitely
many excluded source points by the maximum principle on small disks.
On each fixed compact set it is uniform. Except on the finite
preimages of nodes, the mass |Q| then maps into the same target fat
chart. The omitted source neighborhoods have arbitrarily small
|Q|-mass by integrability. This gives the deterministic assertion in
(c). It also shows that the push-forward of this source fat mass is
c*d times the full measure |P|, not an unspecified proper submeasure.

For completeness, only a POSITIVE portion of a source piece needs
to feed the chosen compact target set. Suppose that portion has
limiting mass eta>0. In a thin piece, the bad maximal-function
centers, the piece/model L1 discrepancy, and the deleted zero/pole
scales together have mass o(1), by the estimates in sections 2-3 of
uniform_target_contraction.md. Removing them from a set of mass eta
still leaves good centers. The earlier proof's stronger assertion
that almost all of the piece maps to a compact target is unnecessary.
The resulting full rational coefficient limit is dz^2/z^2, and its
all-centered-disks defect estimate also controls shrinking inverse
scales. In a fat piece, first restrict to a compact subset on which
Q is bounded and bounded away from zero and that avoids ALL source
special points, including nodes where Q is regular. This loses less
than eta/4 of the source mass after choosing sufficiently small
deleted neighborhoods. Euclidean maximal-function selection then supplies
the same good-point property. Small neighborhoods of the finitely
many zeros and poles can be deleted with arbitrarily small mass.

The measure accounting is also finite. Choose diagonal compact
exhaustions of each target fat chart. Since g_*|q_n|-|p_n| is a
nonnegative measure of total mass tending to zero, each exhaustion
receives the correct limiting target mass. The disjoint source-piece
decomposition has L1 error tending to zero and a bounded number of
pieces. Pass to a subsequence for their finitely many mass contributions.
A positive target fat component has a positive contribution from
some source piece. Thin contributions have just been excluded.
For a fat contribution the polynomial limit sends its entire fat
mass into that one target chart; integrability makes the finite
preimages of target nodes carry no mass. Thus distinct target fat
components use disjoint sets of source fat components, and every
target fat component has at least one such source. No counting of
the infinitely many unmarked preimages is involved.

4. The integer budget.

For every arrow from source fat component v to target fat component w,
the finite-pole calculation in polynomial_equality_limits.md gives

                      c_v>=d_v*c_w.                  (F5)

Each source has at most one target fat component, while every target
fat component has at least one source. Summing (F5), and including
any source fat components that feed thin target mass, gives

                      C_j>=C_{j-1}.                  (F6)

If equality holds and C_{j-1}>0, then every target has exactly one
source, every source feeds a target fat component, every d_v=1, and
every capacity is preserved. Indeed any extra positive integer
capacity or any degree >=2 would make the inequality strict.

Assume C_0>0. There are at most R-1 strict increases in m transitions.
The remaining equality transitions split into at most R consecutive
blocks. Since m=R*(R+1), at least one block contains R+1 consecutive
equalities. Through it, choose one fat component and follow its
unique source at each step. All R+1 limiting maps are affine.

5. From an affine fat chain to actual unit curve lifts.

A target ROOT fat component cannot receive a polynomial limit in an
efficient step. In its chart all target singular values are bounded.
Uniform convergence to a polynomial on a sufficiently large source
circle would enclose a bounded finite-degree component over a disk
containing ALL singular values. Such a component is impossible for
a connected infinite-degree covering, by the monodromy argument in
analytic_derivation.md. Thus the target components in this affine
chain are nonroot components.

Nor can its affine source be the root while the target is nonroot.
In a source root chart all N source markings are bounded. Uniform
convergence to an affine map makes g_n injective on a fixed large
disk containing all of them, for large n. Their images would then be
N distinct target markings in the proper target cluster, which has
fewer than N markings. This contradicts f(P) subset P.

Each component in the chosen chain therefore has a proper outer
cluster curve. It encloses at least three distinct finite marked
clusters (the finite poles of Q or P), and excludes at least one
finite marking as well as infinity. It is essential, and the
separating annulus to its parent has modulus tending to infinity.

Choose in a target fat chart a fixed large round disk enclosing all
finite limiting marking positions. Its boundary avoids them. The
affine limit and Rouché's theorem give, for all large n, a single
degree-one inverse disk in the source fat chart. It contains all
markings of that source cluster and no other source markings. Thus
the outer source cluster curve is an ACTUAL essential degree-one
closed lift of the target outer cluster curve under f. This is a
statement about representatives at finite n, not merely about a
formal limiting tree.

There are R+2 curves in the R+1-edge chain. They are all short in
their own marked structures. Distances from tau_{j,n} to tau_n are
at most jD by nonexpansion, so for large n all these curves are
simultaneously shorter than log(3+2*sqrt(2)) on tau_n. The collar
bound permits at most R distinct classes, and makes them pairwise
disjoint. Some class therefore repeats along the unit-lift path;
extracting a simple directed cycle gives a Levy cycle. This contradicts
the hypothesis on f. Thus C_0 must be zero.

The short-curve and length-distortion bounds here are the ones already
checked in HSS.pdf physical p. 37, Corollary A.2(b), and SY-Canonical.pdf
physical p. 6. The matrix and degree directions agree with the earlier
files: source rows/vertices lift target columns/vertices.

6. What this establishes, and its limit.

The result allows polynomial critical-point concentration, with
the exact example in critical_cosine_efficiency.md, while exhausting
its finite-area pole budget over a fixed window. It does not justify
excluding all critical concentration in a single step.

Most importantly, C_0=0 does not contradict ||q_{0,n}||_1->1. All mass
can be on thin cylinders. The slit and spiral-slit models already
show why a local phase calculation does not settle that case. No
claim is made here that those models extend to entire maps. This
argument does not prove (U), boundedness of the full orbit, or realization.
