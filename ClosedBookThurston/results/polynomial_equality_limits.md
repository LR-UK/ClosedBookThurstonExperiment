This auxiliary lemma concerns possible finite-degree limits in a
degenerating quadratic-differential argument. It is derived independently;
it is not an assumption about the limiting maps in the unresolved problem.
In particular, obtaining such a limit for each relevant piece still
requires proof.

Let G be a polynomial of degree d>=1, let q be a nonzero integrable
meromorphic quadratic differential on the sphere, and set p=G_*q. Suppose

    ||p||_1=||q||_1.                                    (P1)

The pushforward convention is the complex coefficient sum q(z)/G'(z)^2,
as in HSS.pdf, physical p. 9, equation (3), checked visually. Then

    q=(1/d) G^*p.                                       (P2)

To prove this, equality in the integral triangle inequality implies that
almost everywhere the summands q(z)/G'(z)^2 have the phase of p(G(z)).
Thus the meromorphic function q/(G^*p) takes nonnegative real values
almost everywhere off its zeros and poles. The open mapping theorem
makes it a positive constant c. The area formula gives
||q||_1=c*d*||p||_1, so c=1/d. Conversely (P2) gives (P1) immediately.

Write m(q) and m(p) for the numbers of FINITE simple poles, counting each
point once. Integrability allows only simple poles on the sphere.
A nonzero such differential has at least four poles in total, so
m(p)>=3, whether or not infinity itself is a pole. The following bound
holds:

    m(q)-2 >= d*(m(p)-2).                               (P3)

Indeed, over a finite simple pole b of p, a point of local degree e has
pullback order e-2. It is therefore a simple pole of q precisely when
e=1. If R_b=sum_{G(z)=b}(e_z-1), and t_b counts these unramified
preimages, then

    d=t_b+sum_{e_z>=2} e_z <= t_b+2*R_b.

All finite poles of q arise this way. Summing gives

    m(q) >= d*m(p)-2*sum_b R_b
           >= d*m(p)-2*(d-1),

because the polynomial derivative has d-1 finite critical points counted
with multiplicity. This proves (P3). The sign in the subtraction and the
use of FINITE poles are essential. Counting infinity as an ordinary
finite pole would give the wrong bound.

Consequently, if a sequence of polynomials G_1,...,G_s pushes
q_0,q_1,...,q_s forward with equality of norms at every step and
m(q_0)<=N, then

    product_{j=1}^s deg(G_j)
      <= (m(q_0)-2)/(m(q_s)-2) <= N-2.                  (P4)

There can be at most floor(log_2(N-2)) steps of degree at least two.
This could be useful for a chain of integrable limiting pieces, once
such a chain is justified. It does not bound the number of affine
steps, nor does it apply to a cylinder differential of infinite mass.

The bound is sharp. Let T_d be the degree-d Chebyshev polynomial and
choose b not equal to -1 or 1. Put

    p=dw^2/[(w^2-1)*(w-b)],
    q=d*dz^2/[(z^2-1)*(T_d(z)-b)].                      (P5)

The identity

    (z^2-1)*(T_d'(z))^2=d^2*(T_d(z)^2-1)               (P6)

gives q=(1/d)T_d^*p. The target has three finite poles. The source has
d+2 finite simple poles: the endpoints -1,1, together with the d
distinct preimages of b. Thus equality holds in (P3). At infinity the
source differential has order d-2, compatible with integrability even
when d=1. The target has a simple pole at infinity.

The annular limitation is real. If b tends to infinity, multiplying the
coefficients in (P5) by -b gives, on compact sets away from the poles,

    p -> dw^2/(w^2-1),       q -> d*dz^2/(z^2-1).

These limiting differentials have double poles at infinity and infinite
total mass. They have only two finite poles. With m=2, (P3) is vacuous;
the degree can no longer be controlled in this way. This is consistent
with the mass-preserving annular power models in pushforward_models.md.
It does not establish a recurrent annular degeneration for any map in
task.md.

The companion tests check (P6) as an exact integer polynomial identity
and exhaust the local ramification partitions needed in (P3). The
ramification enumeration includes abstract patterns that may not be
realizable by a polynomial, so it tests the inequality's stated
combinatorial premise, not the existence of branched covers.
