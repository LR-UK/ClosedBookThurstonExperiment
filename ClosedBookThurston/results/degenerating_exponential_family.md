This is an independently derived auxiliary example, not a counterexample
to task.md. Every map constructed below is already entire and realized.
It tests a proposed shortcut in the sufficiency argument: a large source
annulus need not come from a closed lift, even at a pullback fixed point.

Let k be a sufficiently large positive integer, put c_k=2*pi*i*k, and
choose w_k satisfying

    w_k (exp(w_k)-1) = c_k.                              (E1)

There is a choice with

    w_k = L_k-log(L_k)+O(log|L_k|/|L_k|),
    L_k=log(c_k)=log(2*pi*k)+pi*i/2.                     (E2)

Here and below the logarithms near L_k use their principal branches.
For completeness, apply the contraction theorem to

    Phi_k(w)=log(c_k+w)-log(w)

on a disk about L_k-log(L_k) of radius
4*|log(L_k)|/|L_k|. For all sufficiently large k this disk avoids zero,
both logarithms are well-defined, its derivative is O(1/|L_k|), and the
displacement of its center is O(|log(L_k)|/|L_k|), with leading constant
one. Thus Phi_k maps the disk into itself and is a contraction.
Exponentiating its fixed-point equation gives (E1). This proves existence
and the stated asymptotic; a numerical root finder is not the existence
argument.

Define

    lambda_k=w_k+c_k,
    a_k=w_k/(w_k+c_k),
    g_k(z)=a_k exp(lambda_k z).                          (E3)

The numbers a_k are neither zero nor one, and lambda_k is nonzero. From
(E1), exp(w_k)=(w_k+c_k)/w_k=1/a_k. Since exp(c_k)=1,

    g_k(0)=a_k,       g_k(a_k)=1,       g_k(1)=1.         (E4)

The unique finite singular value of this universal-cover exponential
map is 0. Therefore the finite postsingular set, with the convention
that includes the singular value itself, is exactly {0,a_k,1}.
Infinity is the fourth sphere marking. The maps have infinite degree
and parabolic source, and the identity markings are realizations.

Moreover |a_k|~log(2*pi*k)/(2*pi*k), so a_k tends to zero. For sufficiently
large k the round annulus

    A_k={2|a_k|<|z|<1/2}

is essential relative to {0,a_k,1,infinity}; its bounded complementary
component contains 0 and a_k, and its other complementary component
contains 1 and infinity. Its modulus is

    mod(A_k)=(1/(2*pi))*log(1/(4|a_k|)) -> infinity.      (E5)

Let gamma_k be its core curve. It has winding number one about 0.
There is no closed component of g_k^{-1}(gamma_k). Indeed, if a closed
lift mapped to gamma_k with positive degree d, then

    integral_lift (g_k'(z)/g_k(z)) dz
      = 2*pi*i*d,

whereas g_k'/g_k=lambda_k is constant and its integral around a closed
curve is zero. Thus the restricted one-curve Thurston matrix is [0].
It is also stable, since it has no essential closed lifts at all.

Consequently no bound of the form

    source annulus modulus <= closed-lift contribution + C(N,D)

can hold uniformly over all maps in task.md, even if N is the number of
finite markings and D bounds d_T(tau,sigma(tau)). Here N=3 and D=0,
the contribution is zero, and (E5) diverges. This does not rule out a
bound depending on a fixed topological map. The maps g_k vary, so these
fixed points do not constitute an escaping orbit for one pullback map.

This example also shows why derivative information could still repair
the argument. Use the moduli coordinate t for the third finite marking
in the normalization {0,t,1,infinity}. Choose the local branch L(t) of
log(1/t) with L(a_k)=w_k. A local representative of the pullback at its
fixed point is

    F_k(t)=L(t)/(L(t)+c_k).                              (E6)

To verify the direction, the normalized entire map in a pullback step
is t*exp((L(t)+c_k)*z). It sends source markings 0, F_k(t), 1 to target
markings t, 1, 1, respectively, and at t=a_k it equals g_k. The branch
is selected by the original covering and continued locally, as in the
pullback construction. Thus F_k(a_k)=a_k, and

    F_k'(t)=-c_k/[t*(L(t)+c_k)^2],
    F_k'(a_k)=-c_k/[w_k*(w_k+c_k)]
               =-(1-a_k)/w_k -> 0.                     (E7)

At a fixed point the source and target Teichmuller norm densities in
this one-dimensional local coordinate coincide. The derivative norm
is therefore |F_k'(a_k)|, which tends to zero. The increasingly large
annulus in this example is accompanied by strong local contraction.
It is not an example of an efficient quadratic-differential sequence.

The construction and equations (E1)-(E7) are independent derivations.
The general exponential covering and pullback conventions agree with
HSS.pdf, physical p. 4, Definitions 2.1-2.3 and diagram (1), and MPR.pdf,
physical pp. 15-16, Propositions 2.21 and 2.24. Those source pages were
visually checked earlier. The usual round-annulus modulus convention
is consistent with MinskyExt.pdf, physical p. 6, equation (2.1) and the
following paragraph. All moduli and derivative norms here are
dimensionless; the annulus requires 0<2|a_k|<1/2.

The accompanying local script uses Newton iteration only to check the
formulas numerically. It records normalized residuals, the portrait,
the annulus moduli, and the local derivatives. For large k it uses the
exact identity exp(2*pi*i*k)=1 rather than trusting floating-point
argument reduction of an enormous imaginary input. These finite tests
do not verify the missing realization implication.

There is also a useful degeneration for ONE fixed topological map in
this family. Keep k fixed and analytically continue (E6) along the
covering parameter L, with t=exp(-L), from L=w_k to large positive real
L=R. The parameter plane excludes 2*pi*i*Z so that t avoids 1; it also
excludes L=0 and L=-c_k, which are already in that set. A path avoiding
these points determines a lift to Teichmuller space. The normalized
holomorphic maps in the pullback diagram are

    G_L(z)=exp(-L)*exp((L+c_k)*z),
    source marking u_L=L/(L+c_k).

They satisfy G_L(0)=exp(-L), G_L(u_L)=1, and G_L(1)=1. At L=w_k this
is the original diagram. Continuing this nonsingular family verifies
that it represents the same pullback branch, not a new topological map.

As R tends to infinity, the input markings 0,t collide, while the output
markings u_R,1 collide. For R large enough, the respective round annuli
have moduli

    M_in(R)=(R-log(4))/(2*pi),
    epsilon_R=|c_k|/|R+c_k|,
    M_out(R)=log(1/(4*epsilon_R))/(2*pi).                (E8)

Both moduli tend to infinity, but M_out(R)/M_in(R) tends to zero.
The input core encloses the omitted value 0 and has NO closed lifts.
Thus the output node is not the isotopy class of a closed lift of the
input node. This explicitly rules out extending the finite-degree
boundary-stratum rule "pinch exactly the essential closed lifts" to
all entire maps without modification. It also rules out a fixed
additive bound on newly created source annuli along arbitrary rays.
Sel.pdf, physical p. 13, Proposition 6.1, gives that rule in its
finite-degree setting. The proposition and diagrams (6.1)-(6.2) on that
page were checked visually. The explicit calculation (E8) itself is
independent of that reference.

This is not a bounded-displacement ray. On the four-punctured sphere
the classes enclosing {0,t} and {t,1} intersect. If the displacement
were bounded, the hyperbolic length distortion bound would make both
classes short on the same surface for large R, contradicting the
collar lemma. Thus (E8) neither constructs an escaping pullback orbit
nor disproves a prospective estimate restricted to bounded displacement.
Its sublinear source growth remains compatible with the sought theorem.

A fixed target configuration with unbounded marking twists.

There is a stronger qualification for estimates asserted on ALL of
Teichmuller space. Keep this same k fixed, put L0=log(2), and continue
(E6) along

    L(s)=L0-2*pi*i*s,  t(s)=exp(-L(s)),  s>=0.

This path stays in Re L>0 and encounters none of the excluded values.
At integer n the target configuration is always {0,1/2,1,infinity};
its marking has made n positive turns around the omitted value 0.
The source configuration is {0,u_n,1,infinity}, where

    u_n=(L0-2*pi*i*n)/(L0+c_k-2*pi*i*n),
    |1-u_n|=|c_k|/|L0+c_k-2*pi*i*n| -> 0.             (E9)

For all sufficiently large n the source annulus centered at 1, with
inner radius 2|1-u_n| and outer radius 1/2, is valid. Its modulus is

    M_out(n)=log(1/(4|1-u_n|))/(2*pi)
            =log(n)/(2*pi)+O(1) -> infinity.          (E10)

Let V(X) be the largest embedded essential annular modulus on a marked
surface, with the supremum over ALL curve classes. V of the target is
one fixed finite number, since its unmarked configuration is constant.
V of the source tends to infinity by (E10). Thus even for ONE fixed
topological map, no bound V(sigma_f(X))<=F(V(X)) with finite F can
hold for all Teichmuller markings. In particular a global version of
the height-only estimate (U), with no orbit or displacement restriction,
is false. Unbounded twists cannot simply be discarded by projecting
the target to moduli space.

This path again has unbounded displacement. A K-quasiconformal map
distorts V by at most K, so in the adopted metric d_T=inf log K,

    d_T(X_n,sigma_f(X_n))
          >= log(V(sigma_f(X_n))/V(X_n)) -> infinity.

It is not an escaping pullback orbit and does NOT refute the
bounded-displacement, single-orbit estimate used in
sublinear_modulus_reduction.md. This is another original calculation;
no additional source theorem or diagram is invoked.
