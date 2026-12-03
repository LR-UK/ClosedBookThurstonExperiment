Companion energies retain a fat pole configuration
=================================================

This proves part of the geometric compactness sought in
almost_intersection_stability_gap.md. It does not prove equality
of fat masses or pole capacities, or exclude merging of pieces.
The full theorem remains unresolved.

1. Statement.

Let q_n be unit integrable differentials on marked spheres X_n
with fixed finite label set A, and suppose a normalized fat chart
has a nonzero integrable limit Q. Retain one actual marked label
from each cluster giving a pole of Q; call their set I. There are
at least four such labels. A pole at the chart's infinity can be
represented by the actual infinity label. Pass to a subsequence
so these choices are fixed.

Let Y_n have the same marking. If

 a_n=Ext_(Y_n)(H(q_n)), b_n=Ext_(Y_n)(V(q_n))

are bounded above, then

                       d_T(X_n^I,Y_n^I) is bounded,               (C1)

where superscript I means forgetting the other labels. The bound
can depend on Q, its fat chart, the number of labels, and the
energy bound; it is not asserted to be universal.

If also a_n*b_n->1, the unit source differentials r_n,s_n defined by
H(r_n)=H(q_n)/sqrt(a_n), V(s_n)=V(q_n)/sqrt(b_n) have a common
NONZERO fat coefficient limit on the source component containing
the distinct I-points. This does not say all those points are
poles of that coefficient.

2. Joint length and a Lipschitz model map.

For any essential full curve alpha,

 ell_(q_n)(alpha)<=i(V(q_n),alpha)+i(H(q_n),alpha).                (C2)

On each flat geodesic segment this is |v|<=|Re v|+|Im v|. The
intersection identification is Ant.pdf physical p. 13, Proposition
7.2, equation (7.3), at angles 0 and pi. Its proof explicitly
uses length-minimizing representatives when simple poles prevent
an attained geodesic. No uniqueness of a cylinder core is needed.

There are homeomorphisms pi_n to the fixed Q sphere, taking the
retained I-points to its poles, uniformly Lipschitz from the flat
q_n metric to the flat Q metric. Here is the construction, including
the behavior at the singular points.

Take disjoint small disks about all finite special points of the
limiting marked configuration and all zeros of Q, and an exterior
disk about infinity. On the remaining compact core and on fixed
transition collars, q_n converges to Q and is bounded away from
zero. All actual zeros and poles in the chart lie in the chosen
disks for large n. Smooth maps on the core therefore have uniform
flat Lipschitz bounds.

Inside each disk use a homeomorphism to a very small disk about
the corresponding limiting point. For each n, a finite cone-metric
disk admits a Lipschitz homeomorphism with the specified boundary
parameterization: triangulate away from its finitely many cone
points and use radial cone coordinates near them. All cone angles
are finite and positive, including angle pi at a simple pole.
The resulting constant can depend on n. Shrink the target disk
enough to make this interior constant at most one. Across the
fixed transition collar interpolate in target flat radius. At a
simple pole this is proportional to square-root Euclidean radius,
so the collar bound remains uniform as the inner image radius
tends to zero. The same argument handles zeros, regular points,
and the exterior disk in a coordinate at infinity.

The maps stay homeomorphisms: whole disks are not collapsed to
marked points. Each modified disk contains at most one retained
label, so the choices are isotopic relative to I to the natural
fat-chart identification. Let Z_n be the fixed complex Q surface
with this inherited marking. Its marking is not independently
chosen. The I-point positions of X_n converge to the Q poles;
a small quasiconformal motion of these finitely many points gives
d_T(X_n^I,Z_n)->0. Denote the common flat Lipschitz bound by L.

For the forgotten class beta of alpha, this proves

                           ell_Q(beta)<=L*ell_(q_n)(alpha).      (C3)

3. Extremal-length comparison after forgetting.

On the fixed Q model there is C_Q with

                           Ext_(Z_n)(beta)<=C_Q*ell_Q(beta)^2.   (C4)

This follows by homogeneity and compactness of projective MF:
flat length is continuous and positive on nonzero MF when all
poles are retained. The rotation formula on Ant.pdf p. 13 also
gives continuity, via
ell_Q(G)=(1/4)*integral_0^(2*pi) i(V(exp(i*theta)Q),G)dtheta.
Positivity is the filling property of the two transverse
foliations of the nonzero flat metric; a finite collection of
transverse rectangles and puncture collars gives a positive length
norm. The inherited marking is the same on both sides of (C4).

The intersection inequality at Y_n gives

 i(V(q_n),alpha)+i(H(q_n),alpha)
       <=(sqrt(a_n)+sqrt(b_n))*sqrt(Ext_(Y_n)(alpha)).

Together with (C2)-(C4), this yields

 Ext_(Y_n)(alpha)
  >=Ext_(Z_n)(beta)/[C_Q*L^2*(sqrt(a_n)+sqrt(b_n))^2].              (C5)

For any essential beta on Y_n^I, its one-curve Hubbard-Masur
differential has a cylinder of modulus 1/Ext_(Y_n^I)(beta).
This is the simple-curve case of Ant.pdf physical p. 6, Theorem
5.1: the single vertical cylinder fills up to its critical graph,
and its width, circumference, and area give the reciprocal formula.
If k=|A minus I| points were forgotten, their height levels split
this annulus into at most k+1 open subannuli. One has modulus at
least 1/((k+1)*Ext_(Y_n^I)(beta)). Its full marked core alpha maps
to beta, and monotonicity gives

                     Ext_(Y_n)(alpha)<=(k+1)*Ext_(Y_n^I)(beta).

The annular conventions H/L and reciprocal core extremal length
are MinskyExt.pdf physical p. 6, equation (2.1) and the following
paragraph, visually reinspected. Thus (C5) gives the same lower
bound for Ext_(Y_n^I)(beta), with an extra factor k+1 in its
denominator. Kerckhoff's formula bounds d_T(Z_n,Y_n^I). Since
d_T(Z_n,X_n^I)->0, this proves (C1).

4. Nonvanishing of a source coefficient under near equality.

The inequality a_n*b_n>=1 and their upper bounds also give
positive lower bounds. The proved intersection calibration gives

 ||r_n-s_n||_1<=2*sqrt(2*(1-1/sqrt(a_n*b_n)))->0.                 (C6)

After extracting the full source marked cluster tree, the selected
I-points lie at distinct special points on one stable component W.
Otherwise forgetting to I would still produce a stable node and
a degenerate I-point surface, contrary to (C1). Rescaled rational
coefficients of r_n,s_n have subsequential integrable limits on W,
and (C6) makes the two limits equal.

If this limit were zero, choose a curve in a fixed compact subset
of W, avoiding every special point, separating two of the selected
labels from at least two others. Coefficient convergence and the
bounded factors sqrt(a_n),sqrt(b_n) would imply

                   i(H(q_n),alpha_n)+i(V(q_n),alpha_n)->0,

by integrating the source differentials along that representative.
Its forgotten class beta_n is essential relative to I. But (C2)
and (C3) would make its Q-flat length tend to zero. The fixed
finite-cone Q metric has positive essential systole: a vanishing-
length loop lies in a small metric disk containing at most one
retained point. This is a contradiction. The common source limit
on W is therefore nonzero.

5. Exact limitations.

The proof retains the MARKED POINTS corresponding to Q's poles,
and shows their source component has some nonzero fat differential.
It does not prove that the source limit has poles at all those
points, preserve its mass, exclude merging of target pieces, or
identify the full marked fat decomposition. These further claims
are still needed to replace bounded-displacement matching in the
Levy-cycle argument. None is inferred from (C1) or (C6) alone.
