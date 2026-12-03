A necessary quantitative witness for an escaping unobstructed orbit
===================================================================

This is an independent consequence of the matrix and record-window
arguments already proved in levy_reduction.md and
sublinear_modulus_reduction.md. It does not prove that the witness is
impossible. In particular it does not prove realization.

Use the conventions of those files: N finite markings, R=N-2,
h_alpha=1/ell_alpha for curvature -1 length, H=max_alpha h_alpha,
and d_T=inf log K. Choose h_0>1/log(3+2*sqrt(2)); S(X) consists of
the curves with h_alpha(X)>h_0. For an orbit X_j=sigma^j(X_0), put
D=d_T(X_0,X_1). The collar and length-distortion estimates used here
are the visually checked ones in HSS.pdf, physical p. 37, Corollary
A.2(b), and SY-Canonical.pdf, physical p. 6.

Define the nonnegative unexplained height

 E_j(alpha) = [ h_alpha(X_{j+1})
                - sum_{beta in S(X_j)} M_{alpha,beta} h_beta(X_j) ]_+.
                                                               (W1)

The coefficient M_{alpha,beta} is the sum of reciprocal degrees of
essential closed lifts in class alpha. Rows are source classes and
columns target classes. Thus (W1) subtracts the CLOSED-LIFT prediction
from the output height; its sign is important.

Assume f has no obstruction. Choose m=m(R) so that every restricted
multicurve matrix M of size at most R satisfies ||M^m||_infinity<=1/2,
as proved in levy_reduction.md, including for nonstable multicurves.
Put K=sum_{s=0}^{m-1} R^s, which includes the identity term s=0.

Claim. If H_j is unbounded, there are arbitrarily large indices j and
essential classes alpha such that

 E_j(alpha) >= H_j/(4*K),                              (W2)
 h_alpha(X_{j+1}) >= H_j/(4*K),
 h_alpha(X_j) >= exp(-D)*H_j/(4*K).                    (W3)

Moreover these witnesses can be chosen in fixed-length windows of m
steps in which all height maxima are comparable and the relevant
curve classes form one common multicurve.

Proof. For arbitrarily large C, take the first n with H_n>C. Then
n>=m, H_j<=C for j<n, H_n<=exp(D)C, and
H_j>=exp(-mD)C for n-m<=j<=n. Set

 Gamma={alpha:h_alpha(X_n)>sqrt(H_n)}.

For large C this is a nonempty multicurve, of cardinality at most R,
and all its curves are in S(X_j) throughout the window. Every curve
outside Gamma has height at most exp(mD)*sqrt(exp(D)*C) there.
Let z_j=(h_alpha(X_j))_{alpha in Gamma}, M=M_Gamma, and

 A_C=R*exp(mD)*sqrt(exp(D)*C).

By the DEFINITION of E, rather than by the unproved estimate (U),

 z_{j+1} <= M z_j + ( A_C + max_{alpha in Gamma} E_j(alpha) )*1.
                                                               (W4)

Suppose E_j(alpha)<C/(4K) for every one of these m steps and every
alpha in Gamma. Iterating the same matrix in (W4) gives

 H_n <= C/2 + K*A_C + C/4 < C

once K*A_C<C/4. This contradicts the record. Consequently some
j in [n-m,n-1] and alpha in Gamma have E_j(alpha)>=C/(4K).
Since H_j<=C this gives (W2). Nonnegativity of the subtracted sum
in (W1), followed by length distortion, gives (W3). The chosen j
tends to infinity as the record levels do. This proves the claim.

In the present realization problem a fixed-point-free orbit must
eventually leave every compact moduli set, by the independently proved
compact-target contraction and recurrence argument. In particular H_j
is unbounded, so (W2)-(W3) would hold for any counterexample without
obstructions.

The conclusion is stronger than the bare assertion that a global
additive bound is unavailable: a hypothetical counterexample must
produce a LINEAR surplus along its OWN bounded-displacement orbit.
The fixed-target exponential twist path is not such a witness, because
its displacement diverges. Nor is a slit-annulus model a witness,
because it is not an entire covering. No such dynamical witness has
been constructed here, and no proof excluding it has been obtained.
