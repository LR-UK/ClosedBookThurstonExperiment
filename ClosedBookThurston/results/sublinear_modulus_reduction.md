This is a proved conditional reduction of the FULL sufficiency problem.
The hypothesis (U) below is not proved. The reduction shows that changing
short curve classes does not require an additional compactness theorem
once this particular analytic estimate is available.

Let N>=3 be the number of finite postsingular points and R=N-2. Write
tau_n=sigma_f^n(tau_0), and use the curvature -1 hyperbolic metric and
the Teichmuller normalization d_T=inf log K. For each essential curve
class alpha put

    h_alpha(tau)=1/length(alpha,tau),
    H(tau)=max_alpha h_alpha(tau),
    H_n=H(tau_n).

The maximum is attained by a shortest geodesic. Fix h_0 greater than
1/log(3+2*sqrt(2)), and let S(tau) be the set of curve classes with
h_alpha(tau)>h_0. It is a multicurve of at most R elements, by
HSS.pdf, physical p. 37, Corollary A.2(b), checked visually.
Let D=d_T(tau_0,tau_1). Nonexpansion and the logarithmic length
distortion estimate give, for every class alpha and integers j>=0,

    exp(-jD)*h_alpha(tau_n)
      <= h_alpha(tau_{n+j})
      <= exp(jD)*h_alpha(tau_n).                         (U0)

The length estimate is in SY-Canonical.pdf, physical p. 6, section 3,
checked visually. In particular (U0) also holds for H.

For arbitrary essential classes alpha,beta, let M_{alpha,beta} be the
sum of reciprocal degrees of the closed lifts of beta in class alpha.
This is defined without requiring alpha and beta to be disjoint on the
same marked surface. The no-poles disk argument gives

    0<=M_{alpha,beta}<=1,

with each nonzero entry equal to 1/d for one lift. When both indices
range over one multicurve Gamma this is the restricted matrix M_Gamma.
The proof in levy_reduction.md applies to these restricted matrices
without assuming Gamma stable.

Here is the missing analytic estimate, stated only along this orbit.

    (U) There is a nonnegative function r(x)=o(x) as x->infinity
    such that for every n and every essential alpha,

      h_alpha(tau_{n+1})
        <= sum_{beta in S(tau_n)}
                M_{alpha,beta} h_beta(tau_n) + r(H_n).

Changing finitely many values of r on a bounded interval is harmless.
It is enough to establish this estimate at large H_n; the proof below
uses it only there. A stronger, uniform version on all points satisfying
d_T(tau,sigma_f(tau))<=D would suffice, but is not required. Constants
and the function r may depend on the FIXED map f and its orbit. The
varying-map exponential examples do not refute this formulation.
The fixed-map, fixed-target-configuration path (E9)-(E10) in
degenerating_exponential_family.md disproves a version on ALL of
Teichmuller space: unbounded marking twists create new source annuli
while target moduli stay fixed. Its displacement tends to infinity,
so it does not refute either formulation stated in this paragraph.

Conditional theorem. If f has no obstruction and (U) holds, then H_n
is bounded. The compact-target contraction result then gives a fixed
point and hence realization.

Proof of the boundedness assertion. By the independently proved
matrix-power bound in levy_reduction.md, there is an integer m=m(N)
such that for every multicurve Gamma of size at most R,

    ||M_Gamma^m||_infinity <= 1/2.                      (U1)

Again, stability of Gamma is not a premise. Also ||M_Gamma||<=R, so

    sum_{s=0}^{m-1} ||M_Gamma^s|| <= K,
    K=sum_{s=0}^{m-1} R^s.                              (U2)

This sum includes the identity term s=0. No mixed-matrix bound is used.

Suppose H_n is unbounded. For arbitrarily large C, take n to be the
first time with H_n>C. Taking C above the first m orbit heights ensures
n>=m. Then

    H_j<=C for j<n,
    C<H_n<=exp(D)*C,
    H_j>=exp(-mD)*C for n-m<=j<=n.                      (U3)

The last two inequalities follow from (U0).

Use ONE multicurve throughout this m-step window:

    Gamma={alpha: h_alpha(tau_n)>sqrt(H_n)}.             (U4)

For large C, this is a nonempty multicurve with at most R elements and
contains a shortest-curve class at tau_n. Each of its classes lies in
S(tau_j) throughout n-m<=j<=n, since its height there is at least
exp(-mD)*sqrt(H_n)>h_0. Conversely every class beta outside Gamma
satisfies throughout that window

    h_beta(tau_j) <= exp(mD)*sqrt(H_n).                  (U5)

This statement is valid for ALL classes beta, by (U0), so it does not
assume that the short-curve set itself stays constant.

Let z_j=(h_alpha(tau_j))_{alpha in Gamma} and M=M_Gamma. Applying (U),
the terms with beta in Gamma give M z_j. There are at most R remaining
short classes, each of height bounded by (U5) and each with coefficient
at most one. Thus, coordinatewise,

    z_{j+1} <= M z_j + E_C * 1,
    E_C = R*exp(mD)*sqrt(exp(D)*C) + eta_C*C,
    eta_C = sup_{x>=exp(-mD)*C} r(x)/x -> 0,             (U6)

for n-m<=j<n. The bounds (U3) justify r(H_j)<=eta_C*C.
Hence E_C/C tends to zero.

Iterating the SAME matrix M exactly m times, and using (U1)-(U2),

    H_n = ||z_n||_infinity
      <= ||M^m||*||z_{n-m}|| +
                     E_C*sum_{s=0}^{m-1}||M^s||
      <= C/2 + K*E_C < C                               (U7)

for all sufficiently large C. This contradicts H_n>C. Therefore the
orbit heights are bounded.

To pass from bounded H_n to compact moduli, one may use the usual
compactness of the thick part of finite-type moduli space. The direct
marked-sphere version also follows from compactness of normalized
configurations: escaping configurations have a colliding proper cluster
with at least two markings, hence an essential annulus of modulus
tending to infinity and a geodesic length tending to zero. Applying
the recurrence implication in analytic_derivation.md gives the fixed
point. This completes the conditional reduction, not the proof of (U).

The argument explains precisely which prior obstacle is removed.
There need not be one invariant short multicurve along the whole orbit.
At a first large record, the square-root cutoff selects a common finite
multicurve for the fixed number m of preceding steps. Omitted curves
have height O(sqrt(C)), so their contributions are sublinear. Individual
matrix-power bounds are enough on this window.

The finite-degree analogue uses an additive error bounded by a count
of deleted punctures. See Sel.pdf, physical pp. 17-18, Propositions
7.3-7.4, already checked visually. BMW.pdf, physical p. 22, Case 2 with
d>1, uses the same record-height strategy with a finite-degree error
bound. That page was also checked visually; its displayed additive
series omits the identity term, so no formula was copied from it.
The correct series in (U7) is sum_{s=0}^{m-1} M^s.

For infinite degree, (U) is not a consequence of the lower pullback
annulus inequality. The fixed-map exponential example (E8) creates a
new neck with sublinear growth, so a bounded additive error is already
too strong along arbitrary rays. The present statement allows that
growth, but still requires uniform control along the orbit. Establishing
such control, or finding a genuine counterexample to realization,
remains the outstanding task.
