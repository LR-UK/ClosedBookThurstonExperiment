Near-minimal displacement: the direction itself has only thin mass
================================================================

This is a further reduction, not a realization theorem. Unlike the
earlier efficient-window argument, it identifies the nearly invariant
covector with the ACTUAL initial differential of a displacement
geodesic. The use of a variational near-minimum is essential; the
counterexample in duality_degeneracy_example.md still applies to
arbitrary almost norming covectors.

Throughout this file d=(1/2)*log K. A unit Teichmuller tangent is
represented by mu=conj(q)/|q| with integral |q|=1, and the real
cotangent pairing is Re integral(q*mu). Thus the real dual norm of q
is its L1 norm. The half-log convention agrees with BMW.pdf physical
p. 12, the unnumbered metric equation and diagonal stretch matrix.
HSS.pdf physical p. 8, Section 3.2, supplies the integrable-quadratic-
differential cotangent description, but writes its distance with
log K. The factor conventions are not mixed below. Both pages were
searched in their extracted text and inspected as images.

1. An elementary variational selection.

Let F be the entire pullback sigma, assumed to have no fixed point,
and put Delta(X)=d(X,F(X)), delta=inf Delta. Fix 0<epsilon<1 and
choose Z with Delta(Z)<delta+epsilon^2. Minimize

                    Delta(X)+epsilon*d(X,Z).          (V1)

Teichmuller space is proper, Delta is continuous and nonnegative,
and the second summand is proper, so a minimum X_epsilon exists.
The compact-ball argument in initial-differential coordinates is
also recorded in radial_resolution_ray.md, with the visually checked
formula from FMarg.pdf physical pp. 354-355.
Comparison with Z gives

 Delta(X_epsilon)<delta+epsilon^2,
 d(X_epsilon,Z)<epsilon.

The triangle inequality in the minimizing inequality also gives,
for EVERY Y,

 Delta(Y)>=Delta(X_epsilon)-epsilon*d(X_epsilon,Y).    (V2)

No metric convexity or nonexpansiveness of a radial retraction is
used. This direct penalty argument is sufficient here; a general
variational principle is unnecessary.

2. First variation and the actual endpoint covectors.

For X!=Y let q_X,q_Y be the unit initial and terminal quadratic
differentials of the oriented geodesic from X to Y. The endpoint
first variation, with the indicated half-log and real-pairing
conventions, is

 Dd_(X,Y)(v,w)=-Re integral(q_X*v)+Re integral(q_Y*w). (V3)

Here the terminal differential points FORWARD along the extension
of the same geodesic. In particular the initial sign is minus and
the terminal sign is plus. The normalization can also be checked by
moving the endpoints a small distance along that geodesic: moving
the initial endpoint forward decreases length at rate one, while
moving the terminal endpoint forward increases it at rate one.

For completeness, the differential assertion is the elementary
Finsler endpoint variation in this particular setting. On the
finite-dimensional space of holomorphic quadratic differentials,
the L1 norm is differentiable away from zero: differentiate |q|
off its isolated zeros, use | |q+t*p|-|q| |<=|t*p|, and integrate.
Equality in its triangle inequality for two nonzero differentials
requires their quotient to be nonnegative real almost everywhere;
holomorphicity then makes the quotient a positive constant. Thus
its unit ball is strictly convex as well as C1. Duality gives the
unique supporting covector of each unit Teichmuller tangent. Along
the Teichmuller geodesic those covectors are precisely q_X,q_Y,
transported by the diagonal affine stretch in natural coordinates.

One obtains (V3) by varying short initial and terminal portions of
a length-minimizing segment. Differentiating their lengths gives
the displayed endpoint terms; interior terms cancel by minimality
under variations fixing endpoints. The reverse inequality comes
from the minimizing segments for the perturbed endpoints. Their
initial differentials converge to that of the original segment by
the existence/uniqueness and continuous dependence of Teichmuller
maps. This proves the matching one-sided bounds, hence (V3). Only
C1 norm differentiation at nonzero velocities is required; no C2
regularity of distance at a multiple zero is assumed.

At X_epsilon let q_epsilon and r_epsilon be the unit initial and
terminal differentials from X_epsilon to F(X_epsilon). Applying
(V2) to both tangent directions and using (V3) gives

        ||DF_X_epsilon^*(r_epsilon)-q_epsilon||_1
                                      <=epsilon.     (V4)

The adjoint DF^* is the pushforward under the corresponding entire
representative, with the same direction as in the earlier files:
terminal/source cotangents push to initial/target cotangents. In
particular its pushed norm is at least 1-epsilon. More strongly,
(V4) gives L1 closeness to the specified initial differential, not
just near equality in a norming pairing.

Strict pointwise contraction of DF rules out an attained positive
minimum of Delta: at such a minimum (V3) would give DF^*r=q with
both endpoint norms one. A zero attained minimum is a fixed point.
Therefore, under the no-fixed-point assumption, these near-minimum
points escape every compact set in Teichmuller space. The existing
uniform compact-target contraction also implies that their marked
configurations escape every compact moduli set, since (V4) makes
the operator norms tend to one.

3. Balanced fat components under a bounded Teichmuller stretch.

Pass to epsilon_n->0 and a subsequence with displacement lengths
Delta(X_n)->delta<infinity. The geodesic maps from X_n to F(X_n)
have uniformly bounded dilatation, and send q_n to r_n by the
area-preserving affine stretch diag(exp(Delta_n),exp(-Delta_n)).

The fat component decompositions of q_n and r_n correspond, have
the same component masses, and have the same pole capacities
c_v=(number of finite poles)-2. Here is why the last assertion is
stronger than a comparison of total L1 norms. Normalize a fat chart
of q_n by affine maps so that its nonzero limit is Q. Normalize the
corresponding target chart using the images of two distinct finite
special points and the global marking at infinity. Uniformly
quasiconformal plane maps so normalized have a subsequence with a
nondegenerate quasiconformal limit. In that chart their Beltrami
coefficients tend almost everywhere off the special points to
k*conj(Q)/|Q|, where k=tanh(delta). The limit is therefore the
Teichmuller deformation of Q. Its terminal quadratic differential
has the same orders of zeros and poles, including at infinity.
Area preservation identifies the nonzero fat masses. Applying the
same argument to the inverses gives a bijection of all fat pieces.

Uniformly bounded quasiconformal distortion also preserves the
proper cluster separations: ratios of scales tending to zero still
tend to zero, and comparable scales remain comparable. Hence the
correspondence respects the rooted cluster tree and its outer curve
classes under the marking. This includes nodes where the limiting
differential is regular. No count of the infinitely many preimages
of the postsingular points is used.

Let C_X and C_Y be the sums of the positive integer capacities of
the nonzero fat pieces of q_n and r_n. The preceding correspondence
shows C_X=C_Y. Write p_n=DF_X_n^*(r_n). By (V4), p_n and q_n have
the same fat limits, after the same chart normalizations: on compact
sets away from limiting poles, the submean bound turns L1 closeness
of the rational coefficients into local uniform closeness.

Apply the proved one-step fat transfer lemma from Section 3 of
fat_component_budget.md to r_n and p_n. Every target fat piece has
a source fat piece, a contributing source has only one fat target,
and a degree-d polynomial limit satisfies

                       c_source>=d*c_target.          (V5)

Since the two total capacities are equal, every fat source must
contribute, each target has exactly one source, every degree is one,
and every capacity is preserved. Thus the fat transfer is a
permutation by affine limiting maps after identifying endpoint
components with the bounded geodesic stretch.

4. Fat mass would produce an actual Levy cycle.

The root exclusions in Section 5 of fat_component_budget.md apply
to each affine arrow. A target root cannot receive a finite-degree
polynomial limit, because a bounded finite-degree component over a
disk containing all singular values is impossible for the connected
infinite-degree covering. An affine source root mapping to a proper
target cluster would be injective on a disk containing all N source
markings and send them to fewer than N target markings. Therefore
all the fat components in this permutation are nonroot components.

Each has an essential outer cluster curve, separated from its parent
by an annulus whose modulus tends to infinity. Local uniform
convergence to an affine map on a sufficiently large disk, followed
by Rouche's theorem, supplies an actual degree-one inverse disk of
a large target disk. Its boundary is the outer source cluster curve.
Consequently each affine arrow is an actual degree-one closed lift
between these curve classes for all sufficiently large n.

The bounded geodesic stretch identifies the endpoint families of
outer curves with the same isotopy classes on the marked sphere.
At a fixed sufficiently large n they are a finite multicurve. The
transfer permutation contains a cycle if it is nonempty; its actual
unit lifts give a Levy cycle for f. Thus, if f has no obstruction,
the nonempty-fat alternative is impossible:

             q_n and r_n have only thin limiting mass. (V6)

This needs only one balanced near-stationary step. It is not a claim
that arbitrary one-step norm efficiency excludes fat components.
For those arbitrary pairs the source and target capacity sums need
not be equal, and polynomial critical-point concentration remains
possible.

5. The precise remaining case.

Combining (V6) with thin_models_to_cylinders.md, these ACTUAL
displacement directions have flat cylinders of moduli tending to
infinity that carry asymptotically all their area. The cylinders at
the two endpoints have the same marked core classes and exactly the
same individual flat areas, since the endpoint map is the affine
Teichmuller stretch. There are at most |P|-2 distinct essential core
classes. The classes may still depend on n.

What has NOT been proved is that norm-efficient transfer of this
cylindrical mass must be through closed annular lifts, or that a
finite set of these classes persists as n varies. The local spiral-
slit examples still warn against concluding global closed lifting
from phase and mass alone. Nor does (V6) identify these varying
short displacement segments with one fixed Teichmuller ray; the
fixed-ray rigidity lemma cannot yet be applied.

Accordingly this narrows the no-fixed-point alternative to almost
stationary, fully cylindrical displacement directions. It does not
eliminate that alternative and does not complete task.md.

There is also a useful uniform formulation. Fix D, a positive area
tolerance eta, and a finite cylinder-modulus threshold M. Then there
is epsilon_0>0 such that, whenever 0<Delta(X)<=D and
||D Delta_X||<epsilon_0, the actual initial displacement differential
has cylinders of modulus at least M carrying area at least 1-eta.
Otherwise choose a sequence with gradient tending to zero and use
(V3)-(V6), followed by the actual-cylinder extraction lemma, to get
a contradiction. The constants depend on the fixed map and the
specified thresholds. This is a statement about the direction of
the displacement segment, not about a fixed ray or forward orbit.

test_displacement_first_variation.py checks the endpoint formula
against independent half-plane finite differences, including both
opening and pinching vertical directions. Near-stationarity also
occurs near a repelling boundary point for an affine map with an
interior fixed point; this explicitly illustrates why the global
near-minimum selection, and the unresolved thin analysis, must not
be replaced by small gradient alone.
