These independent calculations check the analytic formulas and a limitation
of a possible proof. They are not counterexamples to the task's theorem.

For g_n(z)=sin(n*pi*z), n a positive integer, the finite singular values are
-1 and 1. Both map to 0, which is fixed, so the finite postsingular set is
{-1,0,1}. Put q(z)=dz^2/[z(z^2-1)]. The space of integrable quadratic
differentials with poles in {-1,0,1,infinity} is one-dimensional, so
(g_n)_*q=C_n q. At the three finite poles, the residues of q's coefficient
are -1 at 0 and 1/2 at each of -1 and 1. A regular image of a simple pole
has pushforward residue Res(q)/g_n'(pole). Since

    g_n'(0)=n*pi,
    g_n'(-1)=g_n'(1)=n*pi*(-1)^n,

the residue of (g_n)_*q at 0 is ((-1)^n-1)/(n*pi). The residue of q at 0
is -1; therefore

    C_n=(1-(-1)^n)/(n*pi).                              (P1)

In particular C_n=0 for even n, and C_n=2/(n*pi) for odd n. The norm
ratio is |C_n| and tends to zero. Thus shrinking inverse branches can
occur in compact marked configurations, but in this explicit family they
produce strong cancellation rather than almost preservation of norm.

An independent direct check uses all inverse branches, indexed by k in Z:

    z_k = ((-1)^k asin(w)+k*pi)/(n*pi),
    ((g_n)_*q)(w) = [sum_k 1/(z_k(z_k^2-1))]
                    /[(n*pi)^2(1-w^2)] dw^2.           (P2)

The denominator here contains 1-w^2, not its absolute value; it is the
complex squared derivative. The series is absolutely convergent away
from the marked values. If K>=max(4n,2|asin(w)|/pi), the absolute error
after retaining -K<=k<=K is at most

    32n/[3*pi^2*|1-w^2|*K^2].                          (P3)

Indeed |z_k|>=|k|/(2n)>=2 in the tail, so
|1/(z_k(z_k^2-1))| <= (32/3)n^3/|k|^3, and the two tails are bounded
by the integral of x^-3. The local test evaluates (P2) for six n's and
three nonreal w's and compares it to (P1), with (P3) as a certified
truncation bound plus a small floating-point allowance.

For the thin case take 0<r<R<infinity and the measurable differential
q_a=a dz^2/z^2 supported on r<|z|<R, zero elsewhere. For z -> z^d,

    (z^d)_*q_a=(a/d) dw^2/w^2
                    on r^d<|w|<R^d,
    ||q_a||_1=2*pi*|a|*log(R/r),
    ||(z^d)_*q_a||_1=||q_a||_1.                        (P4)

The target annulus has d times the source modulus. Thus equality of
norms for a thin model does not imply d=1. In the direction of Thurston
pullback, the source modulus is the target modulus divided by d. Any
argument from almost preserved norm directly to a Levy cycle must account
for this integer d and for the direction of the orbit. The differential
in (P4), extended by zero, is a model used for this calculation; it is not
being presented as a globally meromorphic cotangent differential.

Finally, near a puncture, a model differential zeta^k d zeta^2 is
integrable exactly when k>-2. For its integer orders this is k>=-1. On
the logarithmic cover zeta=exp(t), a square-root primitive is

    exp((k+2)t/2)/((k+2)/2),                            (P5)

which has period 4*pi*i. For the excluded double-pole case k=-2, the
primitive instead is t, with nonzero additive period 4*pi*i. This is the
precise boundary between the end argument in analytic_derivation.md and
the unresolved thin case. All these expressions are dimensionless.

The pushforward convention matches HSS.pdf, physical p. 9, equation (3),
inspected visually. The formulas (P1)-(P5) are derived here, rather than
quoted from a reference. Run python results/test_pushforward_models.py
to reproduce the finite checks and their truncation bounds.
