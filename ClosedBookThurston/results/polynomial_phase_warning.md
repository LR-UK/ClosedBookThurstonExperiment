Phase agreement does not give logarithmic compactness
====================================================

This construction concerns phase estimates alone. It neither
constructs a postsingularly finite counterexample nor gives a
sequence of efficient quadratic-differential pushforwards.

1. The assertion.

Let Q=q(z)dz^2 be any nonzero integrable meromorphic differential
on the sphere. There are polynomials H_n such that

 integral_C |q| * [1-Re(H_n^2*conj(q))/(|H_n|^2*|q|)] dA ->0.     (P1)

The integrand can be assigned any bounded value at its isolated
undefined points. More strongly, the construction below gives
H_n->s in measure on every compact set, where s is one fixed
measurable square root of q. It is analytic off a set of area zero
and satisfies |s|^2=|q|.

Set A_n to be any polynomial antiderivative of H_n and let

                              G_n=exp(A_n).

These are entire, omit zero, and satisfy G_n'/G_n=H_n. Thus (P1)
is precisely phase agreement with the pullback of dw^2/w^2.
Nevertheless, for arbitrary positive c_n and real b_n, any finite
L1_loc(C) limit of

                 c_n*log|G_n|-b_n=c_n*Re A_n-b_n                  (P2)

must be constant. There is no nonconstant global logarithmic limit
of this form to which subharmonic_phase_rigidity.md could be applied.

2. Building the disjoint approximation sets.

Take the principal measurable square root s of q. Away from the
finite zeros and poles of q and the preimage of the negative real
axis, s is analytic. The latter preimage has planar area zero:
off the finite critical points of a nonconstant rational q it is
locally a real analytic arc. The resulting removed set also has
zero |Q|-area.

For epsilon_n->0 choose finitely many pairwise disjoint closed
squares K_(n,j), with disjoint neighborhoods in this analytic
region, whose union K_n has |Q|-area at least ||Q||_1-epsilon_n.
To do so first truncate the finite measure to a large disk, delete
small neighborhoods of the exceptional set there, use a sufficiently
fine finite grid, and shrink the selected squares slightly. Absolute
continuity of the measure makes the deleted grid bands arbitrarily
small. The complement of a finite union of such separated squares
is connected and path connected. The function s is holomorphic on
a neighborhood of each square, and has a positive minimum modulus
on their union.

3. Polynomial approximation here, derived directly.

The special approximation fact needed is: a function holomorphic
on disjoint neighborhoods of finitely many separated closed squares
can be approximated uniformly on their union K by polynomials.

Choose one contour in each neighborhood enclosing its square.
The sum of the Cauchy integrals over these contours equals the
specified function on K: the other contours contribute zero on
each square. Uniform Riemann-sum approximation of these integrals
gives rational functions with finitely many poles in C minus K.

Move each pole through C minus K along a path to a common distant
point B. A finite chain of sufficiently short steps suffices,
because the chosen path is compact and has positive distance from
K. At a step from a to b use

 1/(z-a)=sum_(j>=0) (a-b)^j/(z-b)^(j+1),
                   provided |a-b|<dist(b,K).

This geometric series, and the corresponding binomial series for
higher pole orders, converge uniformly on K. Truncate each series
with a prescribed small error. There are only finitely many steps
and terms, so their errors can be assigned to sum to any desired
tolerance. Finally choose |B|>sup_K |z| and expand each remaining
(z-B)^(-k) in powers of z/B, again uniformly on K. Truncating these
last series gives a polynomial. This proves the approximation fact
used here without importing a general approximation theorem.

Apply it to s on K_n, with tolerance at most
epsilon_n*min_(K_n)|s|. The resulting H_n obeys
|H_n/s-1|<=epsilon_n there. For epsilon_n<=1/4 the phase defect
in (P1) is at most 8*epsilon_n^2 on K_n. It is at most 2 outside
K_n. Its full integral is therefore at most

                    8*epsilon_n^2*||Q||_1+2*epsilon_n.

This proves (P1). It also proves convergence in measure to s on
each compact set: away from small neighborhoods of the finitely
many zeros and poles, |q| is bounded above and below, so small
|Q|-measure of the complement implies small ordinary area there.

4. Why no nonconstant normalized potential limit exists.

Suppose (P2) converges in L1_loc to a finite limit u. Each function
in (P2) is harmonic, so its limit is harmonic, and interior estimates
for harmonic functions give locally uniform convergence of their
derivatives. In particular c_n*H_n converges locally uniformly to
the entire function 2*partial_z u.

Pass to a subsequence on which c_n converges in [0,infinity].
If c_n->c with 0<c<infinity, convergence in measure of H_n to s
identifies the entire derivative with c*s. Squaring would extend
c^2*q to an entire coefficient, which is impossible: a nonzero
integrable sphere differential has finite poles. If c_n->infinity,
H_n->s in measure, with s nonzero almost everywhere, contradicts
local boundedness of c_n*H_n. If c_n->0, convergence in measure
gives c_n*H_n->0 in measure, so the locally uniform derivative
limit is zero. Hence u is constant. These cases exhaust the
possibilities and prove the claim.

5. Exact limits of the construction.

Each G_n has finitely many singular values: its critical points
are the zeros of H_n, and its only possible finite asymptotic value
is zero. Indeed a curve on which exp(A_n) tends to a nonzero value
would eventually lie in the domain of one logarithm near that
value. Continuity would then make A_n bounded along that curve,
contradicting properness of a nonconstant polynomial. Zero is an
asymptotic value along a suitable polynomial tract.

No uniform bound on the number of critical values is established
by this construction, and their orbits are not prescribed. The
poles of Q are not asserted to be postsingular. The target model
dw^2/w^2 has infinite area on C*. Most importantly, no identity
G_(n*)Q=p_n with efficient L1 norm and specified marked target
differentials is asserted. Thus (P1) does not refute the desired
characterization or the stronger, still-open compactness step
with all its dynamical assumptions included.

It does show that an attempted compactness argument must use those
extra assumptions. Phase agreement on almost all the source area
alone remains insufficient even for exponential polynomials.

The degrees of H_n in this construction necessarily tend to infinity
along every convergent-in-measure subsequence as above. Indeed, if
they were bounded by D and their coefficient norms were unbounded,
division by those norms would give a subsequence converging locally
uniformly to a nonzero polynomial of degree at most D. Convergence
of H_n to the finite function s in measure would force that normalized
limit to be zero almost everywhere, a contradiction. The coefficients
would therefore be bounded, and a further subsequence would converge
to a polynomial H with H^2=q, again impossible at the finite poles.
This argument proves degree growth. It does not prove that the
critical values of exp(A_n) are all distinct or that their number
must grow; no such unstated counting inference is used.

6. Local numerical diagnostic and its scope.

test_polynomial_phase_approximation.py uses
q(z)=1/[z*(z-1)*(z-2)] and the two disks centered at +/-i with
radius 0.22. It fits local square roots on 320 boundary points and
checks the resulting polynomials at 3,600 independently sampled
interior points. These disks are only a finite illustration; no
claim that they carry nearly all |Q|-area is made.

An initial degree-20 monomial fit failed the requested root-error
threshold 2e-7: its observed error was 8.50504023140184e-5. Increasing
degree in that basis also caused large condition numbers. The
final calculation uses the exact polynomial basis
u^k and z*u^k, u=(z^2+1)/0.5, adapted to the two disks, and degrees
4,12,20,28,36. At degree 36 the condition number is about 31.21,
the maximum tested relative root error is 7.825533279608767e-8,
and the weighted phase defect is 2.2338752871234695e-16. The latter
is at floating-point precision and should not be read as a
certified error of that size. The revised test passes in 0.081 s.

The independent interior check diagnoses finite approximation;
the arbitrary-accuracy construction is proved in Sections 2-3.
It does not numerically validate the main realization theorem.
