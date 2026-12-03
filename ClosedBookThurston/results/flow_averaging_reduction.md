Finite invariant flat-area sets are necessary for nonzero ray energy
===================================================================

This is a further directional-energy reduction. It does NOT identify
finite invariant measurable sets with finite topological covers.
That distinction remains essential to the unresolved main problem.

Let g:Y->O, q, Q=g^*q, and J_(g,q)(lambda) have the meanings in
directional_energy_limit.md. The source Y is a plane with the finite
marked set removed. Let pi:Y_hat->Y be the orienting double cover
of Q, allowing branch points at its odd zeros and simple poles.
On it pi^*Q=omega^2. If Q is already a square, use two copies; the
degree-two area and energy convention below is then unchanged.
Write mu=|omega|^2 for flat area and Phi_t for vertical unit-speed
flow in the omega charts.

1. Completeness almost everywhere and averaging on L2.

The corresponding orienting cover of the target carries a finite-
area differential. Its vertical flow is complete outside the
measure-zero union of trajectories through the finitely many zeros,
poles, and target markings. A trajectory avoiding those markings
lifts under g for every finite time interval, since the singular
values of g are among the markings. Consequently Phi_t is complete
almost everywhere on Y_hat and preserves mu. All uses of this flow
are on this full-measure set; exceptional separatrices are not
asserted to be complete.

Its Koopman operators form a strongly continuous unitary group on
L2(Y_hat,mu). Symmetric time averages

 B_T h=(1/(2T))*integral_(-T)^T h o Phi_s ds

converge in L2 to the orthogonal projection P_inv onto invariant
L2 functions. Here is the Hilbert-space argument needed: averages
fix invariant vectors; for h=v-v o Phi_a their norm is bounded by
|a|*||v||/T using the two end intervals. The closed span of these
differences is the orthogonal complement of the invariant vectors.
The contraction norm of B_T then extends convergence by density.
Strong continuity follows first for compactly supported continuous
functions away from the finitely many relevant local flow cuts,
then by density and measure preservation. No finite-total-area
hypothesis on mu is involved.

2. A convenient admissible reference section.

Choose an equivariant tree map u_0 representing lambda whose
gradient is supported in a compact subset of Y, away from the
zeros and poles of Q, and which is locally Lipschitz there. Such
a map can be built directly on a finite cell decomposition of
the punctured sphere. Peripheral elements of the lambda tree
action fix points. Use the corresponding parallel fixed-point
sections near each marking, including infinity, then extend over
the finite compact core by tree geodesics and contractibility.
There are only finitely many zeros and poles of Q in that core;
modify in their small disks to be constant on smaller disks.
All transition annuli are compact and avoid Q's zeros and poles.

Thus u_0 has finite base conformal energy and its directional
derivatives in omega coordinates are uniformly bounded. Its lift
to Y_hat is invariant under the orientation involution as a
section of the pulled-back tree bundle. Set

 A=|partial_y u_0|,    C=sup A<infinity.

Then A has compact support in Y_hat and belongs to L2(mu). The
factor-two convention is

                   ||A||_L2(mu)^2 = 2*V_Q(u_0).       (F1)

3. Symmetric tree-valued flow averages.

On the universal cover use the lifted flow and the lifted u_0,
and take the tree barycenter of u_0(Phi_s(z)), -T<=s<=T. This is
equivariant because deck transformations commute with the lifted
flow and tree barycenters commute with isometries. Symmetry of
the averaging interval also makes the result invariant under the
orientation involution (which reverses flow time). It therefore
descends to a possibly piecewise regular section u_T on Y.

The average-distance barycenter estimate proved in
strebel_directional_energy.md gives, away from flow cuts,

              |partial_y u_T| <= B_T A,
              d(u_T,u_0) <= C*T.                      (F2)

For the second inequality, follow each vertical orbit segment:
the displacement of u_0 is at most C*|s|, then average. The first
inequality follows by coupling equal values of s after shifting
the starting point along its orbit. Its square integrates to

             V_Q(u_T) <= (1/2)*||B_T A||_2^2,          (F3)

where this expression initially means the integral off the flow
cuts. The same coupling in the horizontal coordinate bounds the
ordinary horizontal derivative off cuts by the time average of
|partial_x u_0|. Thus its off-cut energy is finite. The construction
is not simply declared admissible: jumps at separatrices and
behavior near infinity must still be handled as follows.

4. Converting the averaged section into admissible competitors.

For every FIXED T and eta>0 there is an admissible finite-base-energy
map u_(T,eta) with

                    V_Q(u_(T,eta)) <= V_Q(u_T)+eta.   (F4)

First cut off near infinity. Outside a compact set, u_0 is the
parallel section o fixed by the infinity peripheral element. By
(F2), u_T lies within distance C*T of o there, in the local tree
bundle. Interpolate along tree geodesics from u_T to o using a
radial logarithmic cutoff. On an annulus R<|z|<R^2 its ordinary
Dirichlet energy is 2*pi/log R. The vertical interpolation bound
is the sum of the old vertical derivative and C*T times the cutoff
derivative. Cauchy-Schwarz (or Young's inequality with an arbitrary
small parameter), the finite tail energy in (F3), and the vanishing
cutoff capacity make the added vertical energy arbitrarily small.
The section is then exactly u_0 outside a finite disk. This uses
the parabolic PLANE source of the question, not a general infinite
cover of arbitrary conformal type.

At each finite marked puncture, use its fixed-point section in
the same way with logarithmic small-disk cutoffs. Bound (F2)
again controls the displacement. The resulting modifications cost
arbitrarily little vertical energy and preserve the prescribed
equivariance. The same local capacity-zero construction can be
used around the finite collection of singularities and cut endpoints
in the remaining compact region, interpolating to u_0 there.

On that compact region only finitely many flow cuts remain. They
are preimages of finite vertical segments of length at most T
issuing from the target singularities/markings. They are locally
finite: a fixed compact source region meets only finitely many
analytic branches of such finite segments, after the finitely many
critical points and endpoints have been excised. Each cut is
vertical in a flat coordinate. On either side the averaged map
has bounded local horizontal and vertical derivatives, because
u_0 has globally bounded derivatives in flat coordinates and
finite-time flow is a translation away from these cuts. The two
traces along a cut are therefore Lipschitz in the vertical variable.

Interpolate the two traces across a narrow horizontal collar with
a cutoff depending only on the horizontal variable. Its vertical
derivative adds no derivative-of-cutoff term. The vertical cost
in these finitely many collars tends to zero with their widths.
Their horizontal energy can grow as widths shrink, but is finite
for every chosen positive width, which is all admissibility asks.
The cut endpoints and singularities were already excised by the
capacity-zero modifications. This gives a continuous locally
Sobolev equivariant section, equal to u_0 at the ends and having
finite total base conformal energy. The choices above give (F4).

This step is why the off-cut average in (F3) alone was not treated
as an admissible tree map. It also explains why no uniform bound
on the HORIZONTAL energies of these approximations is asserted.

5. The resulting necessary condition.

Take eta->0 in (F4), then T->infinity in (F3), to obtain

            J_(g,q)(lambda) <= (1/2)*||P_inv A||_2^2. (F5)

In particular, if the lifted vertical flow has no invariant
measurable set of positive finite mu-area, then P_inv=0 and

                           J_(g,q)(lambda)=0
                           for every lambda.         (F6)

Indeed a nonzero invariant L2 function has a level set
{|h|>epsilon} of positive finite measure for some epsilon>0.
Conversely, the indicator of a positive finite invariant set is
a nonzero invariant L2 function. The sets and invariance here
are understood modulo measure-zero sets.

The radial lower bound J_(g,q)(H(q))>=1 from
directional_energy_limit.md therefore implies that its limiting
pulled-back vertical flow DOES have a positive finite flat-area
invariant set. For a Strebel target these are supplied by the
finite annular lifts; the universal strip components have none.

6. What finite invariant area does, and does not, imply.

On the target orienting cover, push forward the indicator of such
a set E by counting its selected preimages. Away from the discrete
branch/singular values this yields a nonnegative integer-valued
measurable function n(w), with

 integral n(w)*|omega_target(w)|^2 = mu(E)<infinity.

It is invariant under the target vertical flow. On an ergodic
target flow component it is consequently a constant finite integer
d almost everywhere (possibly zero). Thus E selects d sheets
MEASURABLY along almost every orbit over that component.

It has NOT been proved that those selected sheets form an OPEN
finite-sheeted covering component. A measurable selection can
depend discontinuously on the transverse coordinate; finite total
area does not by itself give properness or compact closure. One
cannot apply the disk-lift lemma, Riemann-Hurwitz, or the finite-pole
capacity argument to E without a further topological/regularity
theorem. This is the exact remaining issue in using (F5) for minimal
components. No such theorem is assumed here.

measurable_sheet_warning.md gives an explicit measurable
permutation extension of an irrational rotation where an invariant
set has area one, constant sheet count one, and unbounded sheet
coordinate, but is not even equal modulo null sets to an open set.
That example has no asserted holomorphic covering structure; it
shows why the measurable conclusions alone cannot supply openness.

There is a useful consequence when all lifted MINIMAL target domains
have no positive finite invariant area sets. In that case the only
nonzero invariant L2 contributions come from finite annular lifts
of the target's vertical cylinders. Formula (S1) of
strebel_directional_energy.md then remains valid even if the target
q also has minimal domains. For the upper bound, choose u_0 to be
nearly axis-linear on each essential annular component, using the
horizontal-collar modifications of that proof. Its gradient remains
compactly supported and bounded in flat coordinates. Projection
P_inv vanishes on the nonperiodic lifted domains by the assumption;
on a finite annular component its squared norm is bounded by the
component's vertical energy by Jensen's inequality. The inessential
annular components can be made constant as before. Formula (F5)
and arbitrarily small collar errors give the matching upper bound;
the closed-circle Cauchy-Schwarz inequality gives the lower bound.

For an outward radial sequence there is also, without any Strebel
assumption, the finite-area target lower bound

 liminf e^(-2R_n) Ext_(F(X_n))(lambda)
                  >=e^(2d_*)*i(V(q),lambda)^2.

If J consisted only of the finite annular terms just described,
the zero-set argument used in radial_strebel_obstruction.md would
force V(q) to be supported on their core multicurve. Indeed testing
each core first makes V(q) disjoint from that multicurve; testing
foliations in each complementary component then excludes every
minimal component and any additional cylinder core. Thus q would
itself be Strebel.

Consequently a NON-STREBEL outward radial limit must have a positive
finite invariant area set over at least one minimal target domain.
In the unobstructed zero-infimum-displacement case, choose the base
with displacement below log(2)/(2(|P|-2)); Section 5 of
radial_strebel_obstruction.md rules out Strebel limits at that base,
so this noncylindrical finite-invariant-set alternative is necessary.
It has not been excluded and does not assert existence of an actual
counterexample.

All equations above are independent derivations. The finite-type
energy/extremal-length normalization is the one already checked
against Ant.pdf physical pp. 5-6, Theorem 5.1, and Wal.pdf physical
p. 6, Lemma 2.1. The strip and barycenter estimates have the local
checks in test_directional_energy.py. No new external source or
unreadable page is used, and these checks do not establish the
missing measurable-to-topological implication.

A source check specifically rules out one shortcut for that implication.
Str.pdf physical pp. 61-62 (printed pp. 50-51), Theorem 11.2 and its
proof, concerns the compact-surface section. Its proof terminates a
sequence of gaps using the bounded total length of finite critical
trajectories. This is not supplied for the infinite-pole differential
Q on the entire covering surface. Str.pdf physical p. 72 (printed
p. 61), Theorem 13.1, does concern arbitrary Riemann surfaces, but
explicitly assumes a HOLomorphic quadratic differential of FINITE
norm. Q has infinite norm, and multiplying it by the indicator of
the invariant measurable set does not give a holomorphic quadratic
differential on a Riemann surface. Neither statement therefore
upgrades E to an open finite covering component. These pages and
their figures were searched and visually inspected; details are
recorded in evidence.md.
